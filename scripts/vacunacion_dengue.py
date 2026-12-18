"""Vacunación contra el dengue en los distritos priorizados de Piura (ronda 15): captura manual semanal.

El Minsa publica las dosis solo en un tablero (REUNIS, «Vacunación contra el Dengue», autor OGEI), sin descarga de datos.
Cada semana se copian a mano las filas de Piura en docs/data/vacunacion_dengue.csv, con la fecha de corte que muestra el
tablero y la cobertura que muestra (cob_1, cob_2). Este script revisa la copia (la cobertura debe cuadrar con dosis / meta:
así se detecta un número mal copiado) y guarda docs/data/vacunacion_dengue.json para la página.
Uso: python3 scripts/vacunacion_dengue.py   (instrucciones en mantenimiento/actualizacion_local.md)
"""
import csv
import sys

from comun import DATOS, guardar

URL = "https://www.minsa.gob.pe/reunis/?op=2&niv=9&tbl=6"
FUENTE = "Minsa, REUNIS: Vacunación contra el Dengue (OGEI, sistema HIS); captura manual del tablero"
TOLERANCIA = 0.15  # puntos: el tablero redondea la cobertura a un decimal


def leer(texto):
    filas = list(csv.DictReader(texto.splitlines()))
    errores = []
    if not filas:
        errores.append("el CSV no tiene filas")
    cortes = {f["fecha_corte"] for f in filas}
    if len(cortes) > 1:
        errores.append(f"hay más de una fecha de corte: {sorted(cortes)} (el CSV guarda solo la última captura)")
    distritos = []
    for k, f in enumerate(filas, start=2):
        try:
            meta, d1, d2 = int(f["meta"]), int(f["dosis_1"]), int(f["dosis_2"])
            c1, c2 = float(f["cob_1"]), float(f["cob_2"])
        except (KeyError, ValueError) as e:
            errores.append(f"línea {k}: número no válido ({e})")
            continue
        for dosis, cob, n in ((d1, c1, "1.ª"), (d2, c2, "2.ª")):
            # el tablero topa la cobertura en 100 % cuando las dosis pasan la meta (Piura y Bellavista, corte 16/12/2026)
            calc = min(100, 100 * dosis / meta) if meta else 0
            if abs(calc - cob) > TOLERANCIA:
                errores.append(f"línea {k} ({f['distrito']}): {n} dosis {dosis} / meta {meta} = {calc:.1f} %, pero se copió {cob} %")
        if d2 > d1:
            errores.append(f"línea {k} ({f['distrito']}): más segundas dosis que primeras")
        distritos.append({"provincia": f["provincia"], "distrito": f["distrito"], "meta": meta, "dosis_1": d1, "dosis_2": d2})
    if errores:
        raise SystemExit("Revisar docs/data/vacunacion_dengue.csv:\n  " + "\n  ".join(errores))
    meta = sum(d["meta"] for d in distritos)
    return {"fuente": FUENTE, "url": URL, "fecha_corte": filas[0]["fecha_corte"], "fecha_captura": filas[0]["fecha_captura"],
            "nota": "Distritos priorizados por el Minsa (población de 10 a 20 años); dosis contadas según el lugar de vacunación. "
                    "La meta de la 2.ª dosis es la misma de la 1.ª.",
            "totales": {"meta": meta, "dosis_1": sum(d["dosis_1"] for d in distritos), "dosis_2": sum(d["dosis_2"] for d in distritos)},
            "distritos": distritos}


if __name__ == "__main__":
    # prueba mínima: una cobertura mal copiada se detecta; una bien copiada pasa
    base = "fecha_corte,fecha_captura,provincia,distrito,meta,dosis_1,cob_1,dosis_2,cob_2\n"
    assert leer(base + "2026-12-10,2026-12-11,PIURA,PIURA,1000,500,50.0,100,10.0")["totales"]["dosis_1"] == 500
    assert leer(base + "2026-12-10,2026-12-11,PIURA,PIURA,1000,1050,100.0,100,10.0")["totales"]["dosis_1"] == 1050  # tope de 100 %
    try:
        leer(base + "2026-12-10,2026-12-11,PIURA,PIURA,1000,500,55.0,100,10.0")
        sys.exit("la prueba debía detectar la cobertura mal copiada")
    except SystemExit as e:
        assert "se copió 55.0" in str(e), e
    d = leer((DATOS / "vacunacion_dengue.csv").read_text(encoding="utf-8"))
    guardar("vacunacion_dengue.json", d)
    t = d["totales"]
    print(f"Vacunación: {len(d['distritos'])} distritos, corte {d['fecha_corte']}; 1.ª dosis {t['dosis_1']} de {t['meta']}")
