"""
Meses de CHIRPS v3.0 que faltan para la lluvia total de cada evento El Niño (Tarea 12), recortados a la misma grilla de
los rásters que entregó la UDEP (data/raw/chirps/CHIRPS_Piura_1983_1998_2017_2023/, 43 × 47 celdas de 0,05°).

Fuente: Climate Hazards Center (UC Santa Barbara), CHIRPS v3.0 mensual global, en GeoTIFF optimizado para la nube (COG):
https://data.chc.ucsb.edu/products/CHIRPS/v3.0/monthly/global/cogs/chirps-v3.0.AAAA.MM.cog (unos 29 MB cada uno).
Los rásters de la UDEP vienen del recorte «latam» de la misma versión; el servidor hoy solo publica el global. Por eso el
script también baja un mes que ya tenemos (--control) y compara celda por celda.

Qué hace, mes por mes (uno a la vez, para no ocupar disco): baja el COG global a una carpeta temporal, lee su grilla,
recorta la ventana de Piura, comprueba que coincida con la grilla de la UDEP, guarda PIURA_AAAA_MM.tif en
data/raw/chirps/v3_global/ (no va al repositorio) con las mismas etiquetas geográficas y borra el global.

Uso: python3 scripts/chirps_meses.py [--control 1998-03] [AAAA-MM ...]
     sin meses, baja los de la ventana de noviembre a junio que faltan para 1982-83, 1997-98, 2016-17 y 2022-23.
"""
import sys
import tempfile
from pathlib import Path

import numpy as np
import tifffile

from comun import RAIZ, abrir, verificar_espacio

URL = "https://data.chc.ucsb.edu/products/CHIRPS/v3.0/monthly/global/cogs/chirps-v3.0.{}.{:02d}.cog"
UDEP = RAIZ / "data" / "raw" / "chirps" / "CHIRPS_Piura_1983_1998_2017_2023"
SALIDA = RAIZ / "data" / "raw" / "chirps" / "v3_global"
REFERENCIA = UDEP / "PIURA_1998_MARZO.tif"
EVENTOS = (1983, 1998, 2017, 2023)  # año de enero del evento: 1983 = noviembre de 1982 a junio de 1983
MESES_EVENTO = [(-1, 11), (-1, 12), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)]
NOMBRES = {1: "ENERO", 2: "FEBRERO", 3: "MARZO", 4: "ABRIL"}  # los que ya entregó la UDEP


def grilla(ruta):
    """(oeste, norte, paso_x, paso_y, tipo de ráster) desde las etiquetas GeoTIFF."""
    with tifffile.TiffFile(ruta) as t:
        tags = t.pages[0].tags
        dx, dy = tags[33550].value[:2]
        i, j, _, x, y, _ = tags[33922].value[:6]
        claves = tags[34735].value
        geokeys = {claves[k]: claves[k + 3] for k in range(4, len(claves), 4)}
    return x - i * dx, y + j * dy, dx, dy, geokeys.get(1025, 1)


def recortar(ruta_global, ref):
    """Ventana de la grilla de referencia dentro del global (mismo paso y esquinas que caen en el borde de una celda)."""
    o, n, dx, dy, tipo = grilla(ruta_global)
    ro, rn, rdx, rdy, rtipo = ref["grilla"]
    if tipo != rtipo or abs(dx - rdx) > 1e-6 or abs(dy - rdy) > 1e-6:
        raise SystemExit(f"Grilla distinta: global {dx}, {dy}, tipo {tipo}; UDEP {rdx}, {rdy}, tipo {rtipo}")
    c0, f0 = (ro - o) / dx, (n - rn) / dy
    if abs(c0 - round(c0)) > 1e-3 or abs(f0 - round(f0)) > 1e-3:
        raise SystemExit(f"La grilla de la UDEP no cae en las celdas del global (desfase {c0:.4f}, {f0:.4f})")
    c0, f0 = round(c0), round(f0)
    a = tifffile.imread(ruta_global)
    h, w = ref["forma"]
    return a[f0:f0 + h, c0:c0 + w].astype("float32")


def bajar(anio, mes, ref, tmp):
    verificar_espacio()
    archivo = Path(tmp) / "global.cog"
    with abrir(URL.format(anio, mes)) as r, open(archivo, "wb") as f:
        while bloque := r.read(1 << 20):
            f.write(bloque)
    try:
        return recortar(archivo, ref)
    finally:
        archivo.unlink()


def guardar_tif(a, destino, ref):
    """GeoTIFF con las mismas etiquetas geográficas que el de la UDEP (escala, punto de amarre, GeoKeys, sin dato) y sus
    mismas celdas con dato: el global trae también celdas fuera de Piura, que la UDEP dejó sin dato."""
    a = np.where(np.isfinite(a) & (a >= 0) & ref["mascara"], a, -9999).astype("float32")
    tifffile.imwrite(destino, a, extratags=ref["etiquetas"])


def referencia():
    with tifffile.TiffFile(REFERENCIA) as t:
        tags, forma = t.pages[0].tags, t.pages[0].shape
        etiquetas = []
        for codigo, tipo in ((33550, 12), (33922, 12), (34735, 3), (34736, 12), (34737, 2), (42113, 2)):
            v = tags[codigo].value
            etiquetas.append((codigo, tipo, 0 if tipo == 2 else len(v), v, False))
    return {"grilla": grilla(REFERENCIA), "forma": forma, "etiquetas": etiquetas, "mascara": tifffile.imread(REFERENCIA) > -9999}


def pendientes():
    meses = []
    for e in EVENTOS:
        for da, m in MESES_EVENTO:
            a = e + da
            if (m in NOMBRES and da == 0) or (SALIDA / f"PIURA_{a}_{m:02d}.tif").exists():
                continue  # enero a abril: ya están en la entrega de la UDEP
            meses.append((a, m))
    return meses


assert len([1 for e in EVENTOS for da, m in MESES_EVENTO if not (m in NOMBRES and da == 0)]) == 16


def main():
    args = sys.argv[1:]
    control = None
    if "--control" in args:
        k = args.index("--control")
        control = tuple(map(int, args[k + 1].split("-")))
        del args[k:k + 2]
    meses = [tuple(map(int, x.split("-"))) for x in args] or pendientes()
    ref = referencia()
    SALIDA.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        if control:
            a, m = control
            nuevo = bajar(a, m, ref, tmp)
            viejo = tifffile.imread(UDEP / f"PIURA_{a}_{NOMBRES[m]}.tif")
            ok = (viejo > -9999) & (nuevo > -9999)
            d = nuevo[ok] - viejo[ok]
            print(f"Control {a}-{m:02d}: {ok.sum()} celdas; diferencia global − UDEP: media {d.mean():.2f} mm, "
                  f"máxima absoluta {np.abs(d).max():.2f} mm; celdas con dato solo en una: {((viejo > -9999) != (nuevo > -9999)).sum()}")
            # sin «PIURA_» en el nombre: lluvia_manzanas.py no debe leerlo como un mes más
            guardar_tif(nuevo, SALIDA / f"control_{a}_{m:02d}.tif", ref)
        for a, m in meses:
            r = bajar(a, m, ref, tmp)
            guardar_tif(r, SALIDA / f"PIURA_{a}_{m:02d}.tif", ref)
            print(f"  {a}-{m:02d}: media {r[r > -9999].mean():.1f} mm, máxima {r.max():.1f} mm")


if __name__ == "__main__":
    main()
