"""
Terreno del núcleo Piura–Castilla desde las curvas de nivel (piloto, Tarea 22): altitud, pendiente y altura relativa por
manzana y por sector de 350 m (pestaña Vulnerabilidad, gráfico de puntos).

Entrada (no versionada): data/raw/topografia/CurvasPIU.gpkg, capa CurvasPIU (líneas, campo ELEV de 1 a 71 m, una curva por
metro, EPSG:32717); manzanas de la Ciudad de Piura de docs/data/censo_manzanas.json y su marca de «extensa» y población de
data/procesado/lluvia_manzana.csv.
Pasos:
  1. Excluye las geometrías repetidas con ELEV distinto (misma línea con varios rótulos: es imposible en un terreno real).
     Hoy son 44: una línea de 8,7 km rotulada de 1 a 26 m y un fragmento de 5,5 m rotulado de 35 a 52 m
     (privado/terreno/anomalia_curvas.md). No se corrige ningún valor.
  2. Superficie TIN (triangulación lineal de Delaunay sobre los vértices de las curvas, simplificadas a 1 m) en una grilla
     de 10 m. Hay dato solo dentro de la triangulación y a no más de DMAX de una curva: no se extrapola.
  3. Por manzana: altitud en el centroide; pendiente media (%) de las celdas dentro del polígono; altura relativa = altitud
     menos la mediana de las celdas con dato a menos de R (300 y 500 m), si al menos la mitad del círculo tiene dato.
  4. Por sector (hexágono H3 de resolución 9, el mismo de censo_inei.py: centroide de la manzana, sin las extensas): promedio
     ponderado por población, solo si las manzanas con dato reúnen al menos el 80 % de la población del sector.
Salidas: docs/data/terreno_sectores.json (liviana: sectores de 350 m, hexágonos de resolución 10 y pendiente por manzana)
y data/procesado/terreno_manzana.csv (no se publica).
Uso: python3 scripts/terreno_curvas.py [--solo-capas | --solo-contorno] (entorno con requirements-local.txt; ver mantenimiento/scripts.md)
"""
import json
import time

import geopandas as gpd
import h3
import numpy as np
import pandas as pd
import shapely
import shapely.geometry
import shapely.ops
from matplotlib.path import Path as Ruta
from pyproj import Transformer
from scipy.interpolate import LinearNDInterpolator
from scipy.spatial import Delaunay, cKDTree

from comun import DATOS, RAIZ, guardar

CURVAS = RAIZ / "data" / "raw" / "topografia" / "CurvasPIU.gpkg"
PASO = 10          # m, celda de la grilla
DMAX = 250         # m, distancia máxima de una celda a la curva más cercana para tener dato
RADIOS = (300, 500)
MIN_COBERTURA = 0.8
A_UTM = Transformer.from_crs(4326, 32717, always_xy=True)
A_GEO = Transformer.from_crs(32717, 4326, always_xy=True)


def repetidas(g):
    """Índices de las curvas repetidas (misma geometría, a menos de 0,5 m, con ELEV distinto)."""
    nv, caja, fuera = shapely.get_num_coordinates(g.geometry.values), g.bounds.values, set()
    for n in np.unique(nv):
        idx = np.where(nv == n)[0]
        if len(idx) < 2:
            continue
        # misma forma con un vértice más o menos también cuenta: se compara con los grupos de n y n + 1 vértices
        for a, b in cKDTree(caja[idx]).query_pairs(r=1.0, p=np.inf):
            i, j = idx[a], idx[b]
            if g.ELEV.iat[i] != g.ELEV.iat[j] and g.geometry.iat[i].hausdorff_distance(g.geometry.iat[j]) < 0.5:
                fuera.update((i, j))
    # las copias de un mismo grupo que difieren en un vértice: misma caja y Hausdorff < 0,5 con alguna ya marcada
    marcadas = list(fuera)
    if marcadas:
        arbol = cKDTree(caja)
        for i in marcadas:
            for j in arbol.query_ball_point(caja[i], r=1.0, p=np.inf):
                if j not in fuera and g.ELEV.iat[j] != g.ELEV.iat[i] and g.geometry.iat[j].hausdorff_distance(g.geometry.iat[i]) < 0.5:
                    fuera.add(j)
    return sorted(fuera)


def superficie():
    g = gpd.read_file(CURVAS, layer="CurvasPIU").reset_index(drop=True)
    fuera = repetidas(g)
    print(f"Curvas: {len(g)}; repetidas excluidas: {len(fuera)} (ELEV {sorted(set(g.ELEV.iloc[fuera].astype(int)))})")
    g = g.drop(index=fuera)
    xyz = []
    for geom, z in zip(g.geometry.simplify(1.0), g.ELEV):
        for parte in getattr(geom, "geoms", [geom]):
            c = np.asarray(parte.coords)[:, :2]
            xyz.append(np.column_stack([c, np.full(len(c), z)]))
    xyz = np.unique(np.round(np.vstack(xyz), 1), axis=0)
    print(f"Vértices para el TIN: {len(xyz):,}")
    t = time.time()
    tri = Delaunay(xyz[:, :2])
    tin = LinearNDInterpolator(tri, xyz[:, 2])
    x0, y0 = np.floor(xyz[:, :2].min(0) / PASO) * PASO
    x1, y1 = np.ceil(xyz[:, :2].max(0) / PASO) * PASO
    xs, ys = np.arange(x0 + PASO / 2, x1, PASO), np.arange(y0 + PASO / 2, y1, PASO)
    X, Y = np.meshgrid(xs, ys)
    Z = tin(X, Y)
    d, _ = cKDTree(xyz[:, :2]).query(np.column_stack([X.ravel(), Y.ravel()]), distance_upper_bound=DMAX + 1)
    Z[(d > DMAX).reshape(Z.shape)] = np.nan
    print(f"Grilla de {Z.shape[1]} × {Z.shape[0]} celdas de {PASO} m en {time.time() - t:.0f} s; con dato: {np.isfinite(Z).mean():.0%}")
    return xs, ys, Z, xyz


def pendiente(Z):
    gy, gx = np.gradient(Z, PASO)
    return 100 * np.hypot(gx, gy)  # %, metros de subida por cada 100 m


def manzanas(xs, ys, Z, P):
    """Altitud, pendiente y altura relativa de cada manzana de la Ciudad de Piura."""
    fc = json.loads((DATOS / "censo_manzanas.json").read_text(encoding="utf-8"))
    base = pd.read_csv(RAIZ / "data" / "procesado" / "lluvia_manzana.csv", usecols=["codigo", "flag_extensa", "poblacion"],
                       dtype={"codigo": str}).set_index("codigo")
    filas = []
    x0, y0 = xs[0] - PASO / 2, ys[0] - PASO / 2
    for f in fc["features"]:
        geo = shapely.geometry.shape(f["geometry"])
        cen = geo.centroid  # en grados, como censo_inei.hexagonos: así cae en el mismo hexágono
        utm = shapely.ops.transform(lambda x, y: A_UTM.transform(x, y), geo)
        cx, cy = A_UTM.transform(cen.x, cen.y)
        i, j = int((cy - y0) // PASO), int((cx - x0) // PASO)
        dentro = 0 <= i < Z.shape[0] and 0 <= j < Z.shape[1]
        alt = Z[i, j] if dentro else np.nan
        fila = {"codigo": f["id"], "hex": h3.latlng_to_cell(cen.y, cen.x, 9), "hex10": h3.latlng_to_cell(cen.y, cen.x, 10),
                "p": f["properties"]["p"], "alt": alt,
                "pend": np.nan, **{f"rel{r}": np.nan for r in RADIOS}}
        if np.isfinite(alt):
            # pendiente media: celdas cuyo centro cae dentro del polígono (o la del centroide, si la manzana es muy chica)
            bx0, by0, bx1, by1 = utm.bounds
            j0, j1 = max(0, int((bx0 - x0) // PASO)), min(Z.shape[1], int((bx1 - x0) // PASO) + 1)
            i0, i1 = max(0, int((by0 - y0) // PASO)), min(Z.shape[0], int((by1 - y0) // PASO) + 1)
            gx, gy = np.meshgrid(xs[j0:j1], ys[i0:i1])
            anillo = utm.exterior if utm.geom_type == "Polygon" else max(utm.geoms, key=lambda q: q.area).exterior
            m = Ruta(np.asarray(anillo.coords)).contains_points(np.column_stack([gx.ravel(), gy.ravel()])).reshape(gx.shape)
            sub = P[i0:i1, j0:j1][m]
            sub = sub[np.isfinite(sub)]
            fila["pend"] = float(sub.mean()) if len(sub) else float(P[i, j])
            for r in RADIOS:
                k = r // PASO
                ventana = Z[max(0, i - k):i + k + 1, max(0, j - k):j + k + 1]
                vy, vx = np.ogrid[max(0, i - k) - i:min(Z.shape[0], i + k + 1) - i, max(0, j - k) - j:min(Z.shape[1], j + k + 1) - j]
                circulo = (vx ** 2 + vy ** 2) <= k ** 2
                vals = ventana[circulo]
                ok = vals[np.isfinite(vals)]
                if len(ok) >= 0.5 * circulo.sum():
                    fila[f"rel{r}"] = float(alt - np.median(ok))
        if f["id"] in base.index and base.at[f["id"], "flag_extensa"] == 1:
            fila["extensa"] = True
        filas.append(fila)
    df = pd.DataFrame(filas)
    df["extensa"] = df.get("extensa", False).fillna(False).astype(bool)
    return df


def sectores(df, col="hex"):
    """Promedio por sector (col: hexágono de resolución 9, «hex», o 10, «hex10») ponderado por población, si las manzanas
    con dato suman al menos el 80 % de su población."""
    out = {}
    for hx, s in df[~df.extensa].groupby(col):
        w = s.p.clip(lower=1)  # una manzana sin población registrada pesa 1 para no desaparecer
        con = s.alt.notna()
        cob = float(w[con].sum() / w.sum())
        if cob < MIN_COBERTURA:
            out[hx] = {"cob": round(cob, 2)}
            continue
        prom = lambda col: (round(float(np.average(s.loc[con & s[col].notna(), col], weights=w[con & s[col].notna()])), 2)
                            if (con & s[col].notna()).any() else None)
        out[hx] = {"cob": round(cob, 2), "alt": prom("alt"), "pend": prom("pend"), **{f"rel{r}": prom(f"rel{r}") for r in RADIOS}}
    return out


def contorno(xs, ys, Z):
    """Borde de la zona con dato (casco cóncavo de las celdas con dato, cada 50 m), simplificado, en lon/lat."""
    iy, ix = np.where(np.isfinite(Z[::5, ::5]))
    zona = shapely.concave_hull(shapely.MultiPoint(np.column_stack([xs[::5][ix], ys[::5][iy]])), ratio=0.03).buffer(25).simplify(40)
    geo = shapely.ops.transform(lambda x, y: A_GEO.transform(x, y), zona)
    return json.loads(shapely.to_geojson(shapely.set_precision(geo, 1e-5)))


def capas_mapa(df):
    """Pendiente (%) para el mapa por manzana de Vulnerabilidad (Tarea 12): por manzana y por hexágono de resolución 10
    (solo los que tienen dato; sin dato = falta en el diccionario)
    (los de resolución 9 ya están en «sectores»)."""
    df = df.assign(extensa=df.extensa.fillna(False).astype(bool))
    return {"manzanas": {c: round(float(v), 2) for c, v in zip(df.codigo, df.pend) if np.isfinite(v)},
            "sectores10": {h: round(v["pend"], 2) for h, v in sectores(df, "hex10").items() if v.get("pend") is not None}}


GRILLA = RAIZ / "data" / "procesado" / "terreno_grilla.npz"


def main():
    import sys
    if "--solo-capas" in sys.argv:  # rehace solo las capas del mapa por manzana con terreno_manzana.csv (sin el TIN)
        df = pd.read_csv(RAIZ / "data" / "procesado" / "terreno_manzana.csv", dtype={"codigo": str})
        if "hex10" not in df:
            fc = json.loads((DATOS / "censo_manzanas.json").read_text(encoding="utf-8"))
            cen = {f["id"]: shapely.geometry.shape(f["geometry"]).centroid for f in fc["features"]}  # igual que manzanas()
            df["hex10"] = [h3.latlng_to_cell(cen[c].y, cen[c].x, 10) for c in df.codigo]
            df.to_csv(RAIZ / "data" / "procesado" / "terreno_manzana.csv", index=False)
        d = json.loads((DATOS / "terreno_sectores.json").read_text(encoding="utf-8"))
        guardar("terreno_sectores.json", {**d, **capas_mapa(df)})
        return
    if "--solo-contorno" in sys.argv:  # rehace solo el contorno con la grilla guardada (el TIN tarda unos 9 minutos)
        z = np.load(GRILLA)
        d = json.loads((DATOS / "terreno_sectores.json").read_text(encoding="utf-8"))
        guardar("terreno_sectores.json", {**d, "contorno": contorno(z["xs"], z["ys"], z["Z"])})
        return
    xs, ys, Z, xyz = superficie()
    np.savez_compressed(GRILLA, xs=xs, ys=ys, Z=Z)
    P = pendiente(Z)
    df = manzanas(xs, ys, Z, P)
    df.to_csv(RAIZ / "data" / "procesado" / "terreno_manzana.csv", index=False)
    s = sectores(df)
    con = sum(1 for v in s.values() if "alt" in v)
    print(f"Manzanas con dato de terreno: {df.alt.notna().sum()} de {len(df)}; sectores con dato: {con} de {len(s)} con alguna manzana en la zona")
    validar(xs, ys, Z)
    guardar("terreno_sectores.json", {
        "fuente": "Curvas de nivel del núcleo Piura–Castilla (CurvasPIU, una curva por metro, EPSG:32717), entregadas por la UDEP",
        "metodo": {"tin": f"triangulación lineal de Delaunay sobre los vértices de las curvas, grilla de {PASO} m",
                   "dmax_m": DMAX, "radios_m": list(RADIOS), "cobertura_minima": MIN_COBERTURA, "excluidas": 44},
        "contorno": contorno(xs, ys, Z), "sectores": s, **capas_mapa(df)})


PUNTOS = {"UDEP (campus)": (-5.1716, -80.6380), "Ejidos de Huan": (-5.1290, -80.6430),
          "Río Piura, cauce frente a Los Ejidos": (-5.1500, -80.6235), "Los Ejidos del Norte": (-5.1600, -80.6300)}


def validar(xs, ys, Z):
    x0, y0 = xs[0] - PASO / 2, ys[0] - PASO / 2
    for n, (lat, lon) in PUNTOS.items():
        x, y = A_UTM.transform(lon, lat)
        i, j = int((y - y0) // PASO), int((x - x0) // PASO)
        print(f"  {n}: {Z[i, j]:.1f} m" if 0 <= i < Z.shape[0] and 0 <= j < Z.shape[1] and np.isfinite(Z[i, j]) else f"  {n}: sin dato")



# autocomprobación: dos líneas iguales con ELEV distinto se excluyen (también si una tiene un vértice más); otra distinta, no
_l = shapely.LineString([(0, 0), (100, 0), (200, 50)])
_g = gpd.GeoDataFrame({"ELEV": [1.0, 2.0, 3.0, 4.0]}, geometry=[_l, _l, shapely.LineString([(0, 0), (100, 0), (150, 25), (200, 50)]),
                                                                  shapely.LineString([(0, 500), (100, 500)])])
assert repetidas(_g) == [0, 1, 2], repetidas(_g)

if __name__ == "__main__":
    main()
