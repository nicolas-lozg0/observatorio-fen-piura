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
Uso: /opt/anaconda3/bin/python3 scripts/zonas_censales.py
"""
import json

import geopandas as gpd
import numpy as np
import pandas as pd
import pyogrio
import shapely
from scipy.spatial import cKDTree

import censo_inei as ci
from comun import RAIZ, guardar

METRO = {"200101": "Piura", "200104": "Castilla", "200115": "Veintiséis de Octubre"}
CIERRE, SIMPLIFICA, RADIO_LUGAR, MIN_TERRENO = 10, 5, 500, 0.8
HUECO_MIN, PIEZA_MIN = 2500, 300  # m²: huecos interiores más chicos se rellenan (calles anchas, patios); piezas más chicas se quitan
ANIOS = [1983, 1998, 2017, 2023]


def nombres(cen, p, zid):
    """Lugar de OpenStreetMap de cada manzana (polígono residencial que la contiene o barrio más cercano a ≤ RADIO_LUGAR m) y los
    3 lugares con más población de cada zona."""
    el = json.loads((RAIZ / "data" / "raw" / "osm" / "overpass_metro.json").read_text(encoding="utf-8"))["elements"]
    polis = [(shapely.Polygon([(q["lon"], q["lat"]) for q in e["geometry"]]), e["tags"]["name"]) for e in el
             if e["type"] == "way" and e["tags"].get("landuse") == "residential" and len(e.get("geometry", [])) >= 4]
    polis = [(g, n) for g, n in polis if g.is_valid]
    nodos = [(e["lon"], e["lat"], e["tags"]["name"]) for e in el if e["type"] == "node" and "name" in e.get("tags", {})]
    k = np.cos(np.radians(-5.18)) * 111_320
    arbol = cKDTree([(x * k, y * 111_320) for x, y, _ in nodos])
    d, i = arbol.query(np.column_stack([cen.x * k, cen.y * 111_320]))
    lugar = [next((n for g, n in polis if g.contains(c)), None) or (ci.limpiar_nombre(nodos[j][2]) if dd <= RADIO_LUGAR else None)
             for c, dd, j in zip(cen, d, i)]
    t = pd.DataFrame({"zid": zid, "lugar": lugar, "p": p}).dropna(subset=["lugar"])
    return t.groupby(["zid", "lugar"]).p.sum().reset_index().sort_values(["zid", "p"], ascending=[True, False]).groupby("zid").head(3)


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

    # nombres
    cen = gpd.GeoSeries(mz.geometry.representative_point(), crs=32717).to_crs(4326)
    top = nombres(cen, mz["p"].values, mz["zid"].values)
    lug = {z: list(zip(g.lugar, g.p)) for z, g in top.groupby("zid")}
    nombre = {}
    for z in zonas.index:
        l = lug.get(z, [])
        nombre[z] = f"{l[0][0]} y alrededores" if l else f"Zona {z[6:]} de {METRO[z[:6]]}"
    for _ in range(2):  # repetidos: primero con el 2.º lugar; si sigue, con el número de zona
        rep = pd.Series(nombre).duplicated(keep=False)
        for z in rep[rep].index:
            l = lug.get(z, [])
            nombre[z] = f"{l[0][0]} y {l[1][0]}" if _ == 0 and len(l) > 1 else f"{nombre[z]} (zona {z[6:]})"
    assert not pd.Series(nombre).duplicated().any()

    # lluvia y terreno (promedio ponderado por población de las manzanas con ubicación)
    ll = pd.read_csv(RAIZ / "data" / "procesado" / "lluvia_manzana.csv", dtype={"codigo": str},
                     usecols=["codigo", "poblacion"] + [f"lluvia_efma_{a}" for a in ANIOS])
    ll["zid"] = ll.codigo.str[:11]
    ll = ll[ll.zid.isin(zonas.index)]
    w = ll.poblacion.clip(lower=1)
    lluvia = {z: [int(round(np.average(g[f"lluvia_efma_{a}"], weights=w[g.index]))) for a in ANIOS] for z, g in ll.groupby("zid")}
    te = pd.read_csv(RAIZ / "data" / "procesado" / "terreno_manzana.csv", dtype={"codigo": str})
    te["zid"] = te.codigo.str[:11]
    terreno = {}
    for z, g in te[te.zid.isin(zonas.index)].groupby("zid"):
        wt, con = g.p.clip(lower=1), g.alt.notna()
        if wt[con].sum() / wt.sum() >= MIN_TERRENO:
            terreno[z] = {c: round(float(np.average(g.loc[con & g[c].notna(), c], weights=wt[con & g[c].notna()])), 2) for c in ("alt", "pend", "rel500")}

    # todos los barrios de OpenStreetMap que caen dentro de cada zona (a 50 m de su polígono): el buscador los encuentra aunque no le
    # den el nombre (p. ej. «Los Rosales de Miraflores» cae en «La Primavera 3ª Etapa y alrededores»)
    el = json.loads((RAIZ / "data" / "raw" / "osm" / "overpass_metro.json").read_text(encoding="utf-8"))["elements"]
    nodos = gpd.GeoDataFrame({"n": [ci.limpiar_nombre(e["tags"]["name"]) for e in el if e["type"] == "node" and "name" in e.get("tags", {})]},
                             geometry=gpd.points_from_xy([e["lon"] for e in el if e["type"] == "node" and "name" in e.get("tags", {})],
                                                         [e["lat"] for e in el if e["type"] == "node" and "name" in e.get("tags", {})]), crs=4326).to_crs(32717)
    zg = gpd.GeoDataFrame({"zona_id": geo.index}, geometry=geo.to_crs(32717).buffer(50).values, crs=32717)
    dentro = gpd.sjoin(nodos, zg, predicate="within").groupby("zona_id").n.apply(lambda x: sorted(set(x)))
    feats = []
    for z, r in zonas.iterrows():
        g = geo.get(z)
        # el terreno va en «terr» y no en «t»: «t» es la clave del indicador «Sin refrigeradora»
        props = {"id": z, "u": z[:6], "zona": z[6:], "n": nombre[z], "p": int(r.p), "v": int(r.v), "ho": int(r.ho),
                 "ll": lluvia.get(z), "terr": terreno.get(z), "lugares": [x for x in dentro.get(z, []) if x not in nombre[z]],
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
    p = zonas.p
    print(f"Población total {int(p.sum()):,} (= Excel del INEI); por zona: mín. {int(p.min()):,}, mediana {int(p.median()):,}, máx. {int(p.max()):,}")
    print(f"Recuperada (9999): {int(ind.loc[disp, 'p'].sum()):,} personas; zonas sin lugar: {sum(1 for z in zonas.index if z not in lug)}; "
          f"sin polígono: {sin_geom}; con terreno: {len(terreno)}")
    print(f"Nombres que se repetían con el primer lugar: {sum(1 for z in zonas.index if ' y alrededores' not in nombre[z] and z in lug)}")


if __name__ == "__main__":
    main()
