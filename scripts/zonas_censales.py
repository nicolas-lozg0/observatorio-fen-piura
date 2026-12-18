"""
Zonas censales del INEI (UBIGEO + ZONA) de la Ciudad de Piura, con nombre de lugar, para el gráfico de puntos y el mapa de la
pestaña Vulnerabilidad (Tarea 26). Reemplaza a los hexágonos como unidad principal.

Entradas (no versionadas): tabulados y cartografía de manzanas del Censo 2025 (las mismas de censo_inei.py), lugares de
OpenStreetMap ya descargados (data/raw/osm/overpass_metro.json), lluvia por manzana (data/procesado/lluvia_manzana.csv) y terreno
por manzana (data/procesado/terreno_manzana.csv).
Qué hace:
  1. Suma numeradores y denominadores de los 23 indicadores por zona, con las manzanas dispersas (código 9999) de cada zona.
  2. Polígono: unión de las manzanas de la zona (sin las «extensas», como el aeropuerto o un campus) con un cierre de 10 m para
     tapar las calles, simplificado a 3 m.
  3. Nombre: el lugar de OpenStreetMap con más población dentro de la zona (cada manzana va al polígono residencial que la
     contiene o al barrio más cercano a menos de 500 m): «[lugar] y alrededores»; si se repite, «[1.º] y [2.º]»; si aún se repite,
     con el número de zona. Sin ningún lugar: «Zona [número] de [distrito]».
  4. Lluvia: promedio de sus manzanas ponderado por población (las 9999 no tienen ubicación). Terreno: igual, si las manzanas con
     dato reúnen al menos el 80 % de la población con ubicación.
Salidas: docs/data/zonas_censales.json y privado/zonas_nombres.csv (para revisar los nombres a mano).
Uso: python3 scripts/zonas_censales.py (entorno con requirements-local.txt; ver mantenimiento/scripts.md)
"""
import json
import re
import subprocess

import geopandas as gpd
import numpy as np
import pandas as pd
import pyogrio
import shapely
from scipy.spatial import cKDTree

import censo_inei as ci
from comun import DATOS, RAIZ, guardar

METRO = {"200101": "Piura", "200104": "Castilla", "200115": "Veintiséis de Octubre"}
CIERRE, SIMPLIFICA, RADIO_PUNTO, MIN_TERRENO, BAJA = 10, 5, 250, 0.8, 0.5
NO_BARRIO = r"^(Depósito|Entel|Granja|Fundo |Zona \d|[A-Z]{1,2}\d*$|Manzana )"  # lugares con nombre que no son un barrio
HUECO_MIN, PIEZA_MIN = 2500, 300  # m²: huecos interiores más chicos se rellenan (calles anchas, patios); piezas más chicas se quitan
ANIOS = [1983, 1998, 2017, 2023]
OSM = RAIZ / "data" / "raw" / "osm"
OVERRIDE = RAIZ / "data" / "nombres_zonas_override.csv"
# urbanizaciones grandes y conocidas: si caen en una zona, entran en su nombre aunque haya un lugar con más población
CONOCIDAS = [r"Quinta Ana Mar[ií]a", r"Cocos del Chipe", r"Santa Isabel", r"^(Urbanización )?Miraflores( Country Club)?$", r"La Ri[bv]era$", r"^El Chipe$"]
ERRATAS = [(r"Urbinizaci[oó]n|Urbanizaci[oò]n", "Urbanización"), (r"\bSanta Maria\b", "Santa María"), (r"^Asociacion\b", "Asociación"),
           (r"\bLucia\b", "Lucía"), (r"^Upis\b", "UPIS"), (r"Huamno", "Humano"), (r"^\d+ - ", ""), (r"\bEl Trebol\b", "El Trébol"),
           (r"\bFatima\b", "Fátima"), (r" De ", " de "), (r"\bJose\b", "José")]


def corregir(n):
    """Erratas y tildes frecuentes de OpenStreetMap."""
    for a, b in ERRATAS:
        n = re.sub(a, b, n)
    return n


def lugares_osm():
    """Lugares con nombre de OpenStreetMap: puntos (barrios, caseríos) y polígonos (place=neighbourhood/suburb/quarter o
    landuse=residential con nombre), en UTM 17S. Se excluyen los nombres de los propios distritos (Piura, Castilla...)."""
    el = json.loads((OSM / "overpass_metro.json").read_text(encoding="utf-8"))["elements"]
    limpio = lambda n: corregir(ci.limpiar_nombre(corregir(n)))
    pts = [(limpio(e["tags"]["name"]), shapely.Point(e["lon"], e["lat"])) for e in el
           if e["type"] == "node" and "name" in e.get("tags", {})]
    polis = []
    for e in json.loads((OSM / "overpass_poligonos_metro.json").read_text(encoding="utf-8"))["elements"]:
        if e["tags"].get("place") == "city_block":  # manzanas con letra («A1», «Manzana B»): no nombran un barrio
            continue
        if e["type"] == "way":
            lineas = [shapely.LineString([(q["lon"], q["lat"]) for q in e.get("geometry", [])])]
        else:  # relación: se arma el polígono con los tramos de sus miembros
            lineas = [shapely.LineString([(q["lon"], q["lat"]) for q in m["geometry"]]) for m in e.get("members", []) if len(m.get("geometry", [])) > 1]
        g = shapely.unary_union(list(shapely.polygonize([l for l in lineas if len(l.coords) > 1]).geoms)) if lineas else None
        if g is not None and not g.is_empty and g.area > 0:
            polis.append((limpio(e["tags"]["name"]), g))
    fuera = set(METRO.values())
    a = lambda xs: gpd.GeoDataFrame({"n": [n for n, _ in xs]}, geometry=[g for _, g in xs], crs=4326).to_crs(32717)
    ok = lambda n: n not in fuera and not re.search(NO_BARRIO, n)
    return a([x for x in pts if ok(x[0])]), a([x for x in polis if ok(x[0])])


def candidatos(mz, geo32, pts, polis):
    """Lugares de cada zona con su área y su población, solo si caen DENTRO de la zona (a 50 m de su polígono) y del mismo distrito
    (la manzana más cercana al lugar es del distrito de la zona). Cada manzana va al polígono que contiene su centro; si no hay, al
    punto más cercano de la zona. Polígonos primero, luego puntos; cada grupo, por área."""
    cen = mz.geometry.representative_point()
    arbol = cKDTree(np.column_stack([cen.x, cen.y]))
    dist_de = lambda g: mz["UBIGEO"].values[arbol.query([g.x, g.y])[1]]
    pts = pts.assign(u=[dist_de(g) for g in pts.geometry])
    polis = polis.assign(u=[dist_de(g.representative_point()) for g in polis.geometry])
    # cada punto pertenece a UNA zona: la más cercana de su distrito, si está a ≤ RADIO_PUNTO m (el punto de un barrio suele caer en
    # una calle o un terreno vacío, fuera del polígono de manzanas)
    zg = gpd.GeoDataFrame({"zid": geo32.index, "u": geo32.index.str[:6]}, geometry=geo32.values, crs=32717)
    pts["zid"] = None
    for u in METRO:
        sel = pts.u == u
        if sel.any():
            j = gpd.sjoin_nearest(pts[sel][["geometry"]], zg[zg.u == u], max_distance=RADIO_PUNTO, distance_col="d")
            j = j[~j.index.duplicated()]
            pts.loc[j.index, "zid"] = j.zid
    salida = {}
    for z, zona in geo32.items():
        u = z[:6]
        m = mz[(mz.zid == z) & ~mz.extensa]
        if m.empty:
            continue
        c = cen[m.index]
        pz = polis[(polis.u == u) & polis.intersects(zona)]
        pz = pz[pz.intersection(zona).area >= 0.2 * pz.area]  # que la mayor parte del polígono (o al menos un 20 %) esté en la zona
        qz = pts[pts.zid == z]
        asign = pd.Series(None, index=m.index, dtype=object)
        tipo = {}
        for _, r in pz.assign(a=pz.intersection(zona).area).sort_values("a").iterrows():  # el más chico gana si se superponen
            dentro = c.within(r.geometry) & asign.isna()
            asign[dentro[dentro].index] = r.n; tipo[r.n] = "polígono"
        resto = asign.isna()
        if len(qz) and resto.any():
            _, k = cKDTree(np.column_stack([qz.geometry.x, qz.geometry.y])).query(np.column_stack([c[resto].x, c[resto].y]))
            asign[resto[resto].index] = qz.n.values[k]
            tipo.update({n: tipo.get(n, "punto") for n in qz.n})
        t = pd.DataFrame({"n": asign, "a": m.area, "p": m.p}).dropna().groupby("n")[["a", "p"]].sum()
        t["tipo"] = [tipo[n] for n in t.index]
        t["pol"] = t.tipo == "polígono"
        salida[z] = t.sort_values(["pol", "a"], ascending=False)
    return salida


def es_conocida(n):
    return any(re.search(r, n) for r in CONOCIDAS)


def nombre_auto(t):
    """[más área] y [más población, si es otro]; una urbanización conocida (CONOCIDAS) siempre entra; un solo lugar: «y alrededores»."""
    if t is None or t.empty:
        return None
    con = [n for n in t.index if es_conocida(n)]
    a = con[0] if con else t.index[0]
    otros = [n for n in con[1:]] or [n for n in t.sort_values("p", ascending=False).index if n != a][:1]
    b = otros[0] if otros and (con[1:] or otros[0] == t.p.idxmax()) else None
    corto = lambda n: re.sub(r"^Urbanización ", "", n)  # con dos lugares, sin «Urbanización» para que el nombre no sea tan largo
    return f"{corto(a)} y {corto(b)}" if b else f"{a} y alrededores"


def revision(zonas, cand, auto, nombre, viejo, ov, geo):
    """privado/revision_nombres_zonas.md: una fila por zona para verificar a mano; primero corregidas, luego cambiadas, dudosas y resto."""
    filas = []
    for k, z in enumerate(zonas.index, 1):
        t = cand.get(z)
        top_a = t.sort_values("a", ascending=False).head(3) if t is not None else pd.DataFrame()
        top_p = t.sort_values("p", ascending=False).head(3) if t is not None else pd.DataFrame()
        dudas = []
        if t is None or t.empty:
            dudas.append("sin lugar dentro")
        else:
            if top_a.index[0] != top_p.index[0]:
                dudas.append("más área ≠ más población")
            if not t.pol.any():
                dudas.append("solo puntos")
        if not re.search(r"\S", nombre[z]) or re.search(r"zona \d|Zona \d", nombre[z]):
            dudas.append("con código")
        grupo = 0 if z in ov.index else 1 if viejo.get(z) != nombre[z] else 2 if dudas else 3
        c = geo[z].representative_point() if z in geo.index and geo[z] is not None else None
        filas.append((grupo, METRO[z[:6]], k, z, nombre[z], viejo.get(z, ""), auto[z],
                      "; ".join(f"{n} ({r.a / 1e4:.1f} ha)" for n, r in top_a.iterrows()),
                      "; ".join(f"{n} ({int(r.p):,})" for n, r in top_p.iterrows()),
                      int(zonas.at[z, "p"]), ", ".join(dudas),
                      f"[mapa](https://www.google.com/maps?q={c.y:.5f},{c.x:.5f})" if c is not None else "sin polígono"))
    filas.sort(key=lambda f: (f[0], f[1], f[4]))
    titulos = ["corregida a mano (data/nombres_zonas_override.csv)", "cambió respecto del nombre anterior", "dudosa", "sin cambios"]
    md = ["# Revisión de los nombres de las zonas censales (Ciudad de Piura)", "",
          "Generado por `scripts/zonas_censales.py`. Orden: corregidas a mano, cambiadas, dudosas y el resto; dentro de cada grupo, por distrito.",
          "Área: suma de las manzanas de la zona asignadas a cada lugar (polígono de OpenStreetMap que las contiene o punto más cercano). "
          "Población: Censo 2025 de esas manzanas. El enlace abre el centro de la zona en Google Maps.", ""]
    g0 = None
    for f in filas:
        if f[0] != g0:
            g0 = f[0]
            md += ["", f"## {titulos[g0].capitalize()}", "",
                   "| N.º | Distrito | Nombre propuesto | Antes | Automático | 3 con más área | 3 con más población | Población | Dudas | Ubicación |",
                   "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        md.append("| " + " | ".join(str(x).replace("|", "/") for x in (f[2], f[1], f[4], f[5], f[6], f[7], f[8], f"{f[9]:,}", f[10], f[11])) + " |")
    (RAIZ / "privado" / "revision_nombres_zonas.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def limpiar_geom(g):
    """Rellena los huecos interiores chicos y quita las piezas sueltas diminutas (los parques y el río, grandes, se mantienen)."""
    partes = [shapely.Polygon(p.exterior, [r for r in p.interiors if shapely.Polygon(r).area >= HUECO_MIN])
              for p in getattr(g, "geoms", [g]) if p.area >= PIEZA_MIN]
    return shapely.MultiPolygon(partes) if len(partes) > 1 else partes[0] if partes else g


def main():
    datos, enc, P, V, H = ci.cargar("200")
    ind = ci.indicadores(datos["P"], datos["V"], P, V, datos["H"], H)
    ind = ind[ind["ubigeo"].isin(METRO)].copy()
    ind["zid"] = ind["codigo"].str[:11]
    claves = [k for k, *_ in ci.INDICADORES]
    cols = ["p", "v", "ho"] + [k + s for k in claves for s in ("_n", "_d")] + [k + "_max" for k in ci.CON_RANGO]
    zonas = ind.groupby("zid")[cols].sum()
    disp = ind["codigo"].str.endswith("9999")
    print(f"Zonas: {len(zonas)}; manzanas: {len(ind)} (dispersas 9999: {disp.sum()}, {int(ind.loc[disp, 'p'].sum())} personas)")

    # control: la suma de las zonas igual al total de los tres distritos en el Excel del INEI (hoja POBLACION, sin agregar)
    hoja = datos["P"]
    total_excel = int(hoja.loc[hoja[1].isin(METRO), P["pob"]].sum())
    assert int(zonas.p.sum()) == total_excel, (int(zonas.p.sum()), total_excel)

    # geometría: manzanas de la cartografía (sin las extensas), cierre de 10 m, unión por zona y simplificación
    capa = pyogrio.list_layers(ci.MANZANAS)[0][0]
    mz = pyogrio.read_dataframe(ci.MANZANAS, layer=capa, where=f"UBIGEO IN ({','.join(repr(u) for u in METRO)})",
                                columns=["UBIGEO", "ZONA", "MANZANA"]).to_crs(32717)
    mz["codigo"] = mz["UBIGEO"] + mz["ZONA"] + mz["MANZANA"]
    mz = mz.merge(ind[["codigo", "p", "v"]], on="codigo", how="inner")
    km2 = mz.area / 1e6
    mz["extensa"] = (km2 > ci.EXTENSA_KM2) & (mz["v"] < ci.EXTENSA_DENSIDAD * km2)
    mz["zid"] = mz["codigo"].str[:11]
    base = mz[~mz.extensa]
    geo = base.assign(geometry=base.buffer(CIERRE)).dissolve("zid").buffer(-CIERRE).map(limpiar_geom).simplify(SIMPLIFICA)
    geo = gpd.GeoSeries(geo, crs=32717).to_crs(4326)

    # nombres: regla automática (candidatos) + correcciones manuales (data/nombres_zonas_override.csv), que siempre ganan
    geo32 = geo.to_crs(32717)
    pts, polis = lugares_osm()
    cand = candidatos(mz, geo32, pts, polis)
    auto = {z: nombre_auto(cand.get(z)) or f"Zona {z[6:]} de {METRO[z[:6]]}" for z in zonas.index}
    centro = {z: g.representative_point() for z, g in geo32.items()}
    for paso in range(4):  # repetidos: 2.º lugar por área, 3.º, punto cardinal; entre distritos distintos, «– distrito»
        rep = pd.Series(auto).duplicated(keep=False)
        for nom, grupo in pd.Series(auto)[rep].groupby(lambda z: auto[z]):
            zs = list(grupo.index)
            for z in zs:
                t = cand.get(z)
                base = nom.replace(" y alrededores", "")
                usados = set(base.split(" y "))
                libres = [n for n in (t.index if t is not None else []) if n not in usados]
                if paso == 0 and len({x[:6] for x in zs}) > 1:
                    auto[z] = f"{base} – {METRO[z[:6]]}"
                elif paso in (0, 1) and libres:
                    auto[z] = f"{base} y {libres[0]}"
                elif paso == 2 and z in centro:
                    otros = [centro[o] for o in zs if o != z and o in centro]
                    if otros:
                        dx = centro[z].x - np.mean([o.x for o in otros]); dy = centro[z].y - np.mean([o.y for o in otros])
                        auto[z] = f"{base} {('este' if dx > 0 else 'oeste') if abs(dx) > abs(dy) else ('norte' if dy > 0 else 'sur')}"
    ov = pd.read_csv(OVERRIDE, dtype=str).set_index("zona_id") if OVERRIDE.exists() else pd.DataFrame(columns=["nombre_auto", "nombre_final"])
    # nombres publicados en el último commit, para marcar en la revisión las zonas que cambian
    pub = subprocess.run(["git", "show", "HEAD:docs/data/zonas_censales.json"], cwd=RAIZ, capture_output=True, text=True).stdout
    viejo = {f["id"]: f["properties"]["n"] for f in json.loads(pub)["features"]} if pub else {}
    for z in ov.index:  # aviso: la regla automática cambió desde que se escribió la corrección
        if z in auto and ov.at[z, "nombre_auto"] != auto[z]:
            print(f"  Aviso: {z} nombre automático ahora «{auto[z]}» (en la tabla: «{ov.at[z, 'nombre_auto']}»)")
    nombre = {z: ov.at[z, "nombre_final"] if z in ov.index else auto[z] for z in zonas.index}
    dobles = pd.Series(nombre)[pd.Series(nombre).duplicated(keep=False)]
    assert dobles.empty, dobles.sort_values().to_dict()
    lug = {z: list(zip(t.index, t.p)) for z, t in cand.items()}

    # lluvia y terreno (promedio ponderado por población de las manzanas con ubicación)
    ll = pd.read_csv(RAIZ / "data" / "procesado" / "lluvia_manzana.csv", dtype={"codigo": str},
                     usecols=["codigo", "poblacion"] + [f"lluvia_efma_{a}" for a in ANIOS])
    ll["zid"] = ll.codigo.str[:11]
    ll = ll[ll.zid.isin(zonas.index)]
    w = ll.poblacion.clip(lower=1)
    lluvia = {z: [int(round(np.average(g[f"lluvia_efma_{a}"], weights=w[g.index]))) for a in ANIOS] for z, g in ll.groupby("zid")}
    te = pd.read_csv(RAIZ / "data" / "procesado" / "terreno_manzana.csv", dtype={"codigo": str})
    te["zid"] = te.codigo.str[:11]
    viv = {f["id"]: f["properties"]["v"] for f in json.loads((DATOS / "censo_manzanas.json").read_text(encoding="utf-8"))["features"]}
    te["v"] = te.codigo.map(viv).fillna(0)
    terreno = {}
    for z, g in te[te.zid.isin(zonas.index)].groupby("zid"):
        wt, con = g.p.clip(lower=1), g.alt.notna()
        if wt[con].sum() / wt.sum() >= MIN_TERRENO:
            terreno[z] = {c: round(float(np.average(g.loc[con & g[c].notna(), c], weights=wt[con & g[c].notna()])), 2) for c in ("alt", "pend", "rel500")}
            # ronda 14, 2: «zonas bajas» = % de viviendas en manzanas al menos BAJA m más bajas que el terreno a 500 m (con curvas
            # cada 1 m, medio metro es lo mínimo que se distingue); el promedio de la zona diluía las hondonadas
            r5 = g[g.rel500.notna()]
            terreno[z]["baja"] = round(100 * float(r5.loc[r5.rel500 <= -BAJA, "v"].sum()) / max(1.0, float(r5.v.sum())), 1)

    # todos los barrios de OpenStreetMap que caen dentro de cada zona (a 50 m de su polígono): el buscador los encuentra aunque no le
    # den el nombre (p. ej. «Los Rosales de Miraflores» cae en «La Primavera 3ª Etapa y alrededores»)
    # barrios de cada zona para el buscador: los mismos de la regla de nombres (cada lugar, en una sola zona), aunque no le den el
    # nombre (p. ej. «Los Rosales de Miraflores» cae en la zona de La Primavera)
    sin_urb = lambda n: re.sub(r"^Urbanización ", "", n)
    dentro = {z: sorted(n for n in t.index if sin_urb(n) not in nombre[z]) for z, t in cand.items()}
    feats = []
    for z, r in zonas.iterrows():
        g = geo.get(z)
        # el terreno va en «terr» y no en «t»: «t» es la clave del indicador «Sin refrigeradora»
        props = {"id": z, "u": z[:6], "zona": z[6:], "n": nombre[z], "p": int(r.p), "v": int(r.v), "ho": int(r.ho),
                 "ll": lluvia.get(z), "terr": terreno.get(z), "lugares": dentro.get(z, []),
                 **{k: [int(r[k + "_n"]), int(r[k + "_d"])] + ([int(r[k + "_max"])] if k in ci.CON_RANGO else []) for k in claves}}
        geom = json.loads(shapely.to_geojson(shapely.set_precision(g, 1e-5))) if g is not None and not g.is_empty else None
        feats.append({"type": "Feature", "id": z, "properties": props, "geometry": geom})
    sin_geom = [f["id"] for f in feats if f["geometry"] is None]
    guardar("zonas_censales.json", {"fuente": "INEI, Censo 2025 por manzana (sumado por zona censal); nombres © colaboradores de OpenStreetMap (ODbL)",
                                    "anios": ANIOS, "minimo": 30, "distritos": METRO, "type": "FeatureCollection", "features": feats})
    # tabla para revisar los nombres a mano
    filas = [{"zona": z, "distrito": METRO[z[:6]], "nombre": nombre[z], "poblacion": int(zonas.at[z, "p"]),
              **{f"lugar_{i + 1}": (lug.get(z, []) + [("", 0)] * 3)[i][0] for i in range(3)},
              **{f"pob_lugar_{i + 1}": int((lug.get(z, []) + [("", 0)] * 3)[i][1]) for i in range(3)}} for z in zonas.index]
    pd.DataFrame(filas).to_csv(RAIZ / "privado" / "zonas_nombres.csv", index=False)
    revision(zonas, cand, auto, nombre, viejo, ov, geo)
    p = zonas.p
    print(f"Población total {int(p.sum()):,} (= Excel del INEI); por zona: mín. {int(p.min()):,}, mediana {int(p.median()):,}, máx. {int(p.max()):,}")
    vacias = sum(1 for z in zonas.index if z not in cand or cand[z].empty)
    print(f"Recuperada (9999): {int(ind.loc[disp, 'p'].sum()):,} personas; sin polígono: {len(sin_geom)}; con terreno: {len(terreno)}")
    print(f"Nombres: {len(ov)} corregidos a mano, {sum(1 for z in zonas.index if viejo.get(z) != nombre[z])} distintos del publicado; "
          f"zonas sin ningún lugar de OpenStreetMap: {vacias}; con algún polígono de OpenStreetMap: {sum(1 for t in cand.values() if t.pol.any())}")

if __name__ == "__main__":
    main()
