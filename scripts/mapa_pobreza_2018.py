"""Pobreza monetaria 2018 por distrito de Piura, desde los microdatos del Mapa de Pobreza 2018 del INEI (ronda 16).

Fuente: INEI, encuesta «MAPA DE POBREZA» 2018 (código 676 del portal de microdatos), módulo 1489 «Resultados de la
simulación», archivo sim_20.dta (Piura). Trae, por cada hogar del Censo 2017 (491 942 hogares), 300 valores simulados
del gasto per cápita (_YHAT1 a _YHAT300) del modelo del INEI (estimación en áreas pequeñas, ELL), el número de personas
del hogar (_WEIGHT), la línea de pobreza (linea0), idhogar y _ID = 1 000 000 + ubigeo. El área (urbana o rural) no está en
las simulaciones: sale de la variable «area» del censo (módulo 1487, cpv_20.dta: 1 urbana, 0 rural), unida por idhogar.

Cálculo (el mismo del método ELL): en cada simulación, pobreza = personas en hogares con gasto simulado menor que la línea
÷ personas. La estimación es el promedio de las 300 simulaciones; el error estándar, su desviación estándar; el intervalo
de 95 %, ± 1,96 errores estándar. Se calcula por distrito, por distrito y área, y para el departamento.

No se publica nada por hogar ni por conglomerado: el conglomerado del marco 2017 no tiene cartografía pública para unirlo
a las zonas del Censo 2025. El .rar (500 MB) se lee por partes desde bsdtar, sin descomprimirlo en el disco.
Entrada (no versionada): data/raw/mapa_pobreza_2018/676-Modulo1489/Resultados de la simulacion/sim_20.rar y
676-Modulo1487/cpv_20.rar (1,9 GB descomprimido; también se lee por partes)
Control: data/pobreza_2018_inei.csv trae los grupos de distritos y los intervalos que publicó el INEI (Anexo N.° 2 del libro
«Mapa de pobreza monetaria provincial y distrital 2018», págs. 141 a 143); el script se detiene si alguno no coincide.
Salida: docs/data/pobreza_2018.json
Uso: python3 scripts/mapa_pobreza_2018.py [--prueba]
"""
import csv
import io
import subprocess
import sys

import numpy as np
import pandas as pd

from comun import RAIZ, guardar

CARPETA = RAIZ / "data/raw/mapa_pobreza_2018"
RAR = CARPETA / "676-Modulo1489/Resultados de la simulacion/sim_20.rar"
CENSO = CARPETA / "676-Modulo1487/cpv_20.rar"
N_SIM = 300
TIPOS = {"b": "i1", "h": "<i2", "l": "<i4", "f": "<f4", "d": "<f8"}


def flujo(rar=RAR):
    return subprocess.Popen(["bsdtar", "-xOf", str(rar)], stdout=subprocess.PIPE, bufsize=1 << 20)


def estructura(cabecera, nvar=N_SIM + 5):
    """(dtype de una fila, posición donde empiezan los datos) a partir de los primeros bytes del .dta (formato 117)."""
    r = pd.io.stata.StataReader(io.BytesIO(cabecera))
    r._ensure_open()
    try:
        r._read_header()
    except ValueError:
        pass  # el lector falla más adelante (lo que sigue a la lista de variables); nombres y tipos ya están leídos
    assert r._format_version == 117 and r._nvar == nvar, (r._format_version, r._nvar)
    dt = np.dtype([(n, TIPOS[t] if t in TIPOS else f"S{t}") for n, t in zip(r._varlist, r._typlist)])
    return dt, cabecera.find(b"<data>") + len(b"<data>"), r._nobs


def leer(rar, columnas, nvar, sobre_filas):
    """Lee un .dta dentro de un .rar por partes de 20 000 filas y llama a sobre_filas(arreglo) con cada parte."""
    p = flujo(rar)
    cabecera = p.stdout.read(400_000)
    dt, inicio, n = estructura(cabecera, nvar)
    resto, leidas = cabecera[inicio:], 0
    while leidas < n:
        b = resto + p.stdout.read(dt.itemsize * 20_000)
        k = min(len(b) // dt.itemsize, n - leidas)  # después de las filas vienen las etiquetas de valor: no son datos
        if k == 0:
            break
        sobre_filas(np.frombuffer(b[: k * dt.itemsize], dtype=dt)[columnas] if columnas else np.frombuffer(b[: k * dt.itemsize], dtype=dt))
        resto, leidas = b[k * dt.itemsize:], leidas + k
    p.kill()
    assert leidas == n, f"se leyeron {leidas} de {n} filas de {rar.name}"
    return n


def sumar(a, acum, area):
    """Suma, por distrito y área, las personas y las personas pobres de cada simulación (área: idhogar → 1 urbana, 0 rural)."""
    y = np.stack([a[f"_YHAT{s}"] for s in range(1, N_SIM + 1)], axis=1)
    pobre = (y < a["linea0"][:, None]).astype(np.float64) * a["_WEIGHT"][:, None]
    ar = pd.Series(a["idhogar"]).map(area)
    assert ar.notna().all(), "hay hogares de las simulaciones que no están en el censo"
    ids, inv = np.unique(ar.to_numpy(np.int64) * 1_000_000 + a["_ID"].astype(np.int64) % 1_000_000, return_inverse=True)
    for k, i in enumerate(ids):
        m = inv == k
        p, q = acum.get(i, (0.0, np.zeros(N_SIM)))
        acum[i] = (p + a["_WEIGHT"][m].sum(), q + pobre[m].sum(axis=0))


def resumir(personas, pobres):
    tasa = pobres / personas * 100  # una tasa por simulación
    m, ee = tasa.mean(), tasa.std(ddof=1)
    return {"personas": int(round(personas)), "pobreza": round(m, 1), "ee": round(ee, 2),
            "li": round(m - 1.96 * ee, 1), "ls": round(m + 1.96 * ee, 1)}


def agregar(acum, grupos=None):
    """Departamento, provincias y distritos (con su área urbana y rural), desde las sumas por área y distrito.
    grupos: {ubigeo: código}; el INEI publica juntos los distritos de un mismo código distinto de «000» porque solos no
    tenían precisión suficiente. A esos distritos se les asigna la cifra del grupo, como en la publicación."""
    grupos = grupos or {}
    suma = lambda f: (sum(x[2] for x in f), sum(x[3] for x in f))
    filas = [(int(i) // 1_000_000, f"{int(i) % 1_000_000:06d}", p, q) for i, (p, q) in acum.items()]
    distritos = []
    for ubigeo in sorted({u for _, u, _, _ in filas}):
        de = [f for f in filas if f[1] == ubigeo]
        g = grupos.get(ubigeo, "000")
        miembros = sorted(u for u, c in grupos.items() if c == g) if g != "000" else [ubigeo]
        d = {"ubigeo": ubigeo, **resumir(*suma(de))}
        if g != "000":
            pg = resumir(*suma([f for f in filas if f[1] in miembros]))
            d.update({k: pg[k] for k in ("pobreza", "ee", "li", "ls")}, grupo=miembros)
        for area, nombre in ((1, "urbana"), (0, "rural")):
            f = [x for x in de if x[0] == area]
            if f:
                d[nombre] = resumir(*suma(f))
        distritos.append(d)
    provincias = [{"ubigeo": pr + "00", **resumir(*suma([f for f in filas if f[1][:4] == pr]))}
                  for pr in sorted({u[:4] for _, u, _, _ in filas})]
    return {"departamento": resumir(*suma(filas)),
            "urbana": resumir(*suma([f for f in filas if f[0] == 1])),
            "rural": resumir(*suma([f for f in filas if f[0] == 0])),
            "provincias": provincias, "distritos": distritos}


def controlar(r, publicado):
    """Cada intervalo calculado debe coincidir con el que publicó el INEI (±0,15 puntos por el redondeo)."""
    calc = {"200000": r["departamento"], **{x["ubigeo"]: x for x in r["provincias"] + r["distritos"]}}
    malos = [(u, calc[u]["li"], calc[u]["ls"], li, ls) for u, li, ls in publicado
             if abs(calc[u]["li"] - li) > 0.15 or abs(calc[u]["ls"] - ls) > 0.15]
    assert not malos, f"no coinciden con el INEI (ubigeo, li, ls, li INEI, ls INEI): {malos}"
    return len(publicado)


def prueba():
    """Dos distritos inventados con 300 simulaciones iguales: la tasa sale exacta y el error estándar es 0."""
    dt = np.dtype([("_ID", "<f8"), ("_WEIGHT", "<f8")] + [(f"_YHAT{s}", "<f4") for s in range(1, N_SIM + 1)] + [("idhogar", "<i4"), ("linea0", "<f4")])
    a = np.zeros(4, dtype=dt)
    a["_ID"] = [1200101, 1200101, 1200101, 1200104]
    a["idhogar"] = [11, 12, 13, 14]
    a["_WEIGHT"] = [3, 1, 4, 2]
    a["linea0"] = 300
    for s in range(1, N_SIM + 1):
        a[f"_YHAT{s}"] = [100, 500, 200, 900]  # pobres: hogar 1 (3 personas) y hogar 3 (4 personas, rural)
    acum = {}
    sumar(a, acum, {11: 1, 12: 1, 13: 0, 14: 1})
    r = agregar(acum)
    d = {x["ubigeo"]: x for x in r["distritos"]}
    assert d["200101"]["pobreza"] == 87.5 and d["200101"]["urbana"]["pobreza"] == 75.0 and d["200101"]["rural"]["pobreza"] == 100.0
    assert d["200104"]["pobreza"] == 0.0 and "rural" not in d["200104"] and d["200101"]["ee"] == 0.0
    assert r["departamento"]["pobreza"] == 70.0 and r["departamento"]["personas"] == 10
    g = {x["ubigeo"]: x for x in agregar(acum, {"200101": "149", "200104": "149"})["distritos"]}
    assert g["200104"]["pobreza"] == 70.0 and g["200104"]["grupo"] == ["200101", "200104"]  # cifra del grupo
    assert controlar(r, [("200000", 70.0, 70.0)]) == 1
    print("OK")


def main():
    area = {}
    leer(CENSO, ["idhogar", "area"], 1270, lambda c: area.update(zip(c["idhogar"].tolist(), c["area"].tolist())))
    acum = {}
    n = leer(RAR, None, N_SIM + 5, lambda a: sumar(a, acum, area))
    assert n == len(area), f"{n} hogares en las simulaciones y {len(area)} en el censo"
    inei = list(csv.DictReader(open(RAIZ / "data/pobreza_2018_inei.csv", encoding="utf-8")))
    r = agregar(acum, {f["ubigeo"]: f["grupo"] for f in inei if f["grupo"]})
    n_control = controlar(r, [(f["ubigeo"], float(f["li_inei"]), float(f["ls_inei"])) for f in inei])
    assert len(r["distritos"]) == 65, f"{len(r['distritos'])} distritos (Piura tenía 65 en 2017)"
    guardar("pobreza_2018.json", {
        "fuente": "INEI, Mapa de Pobreza Monetaria Provincial y Distrital 2018 (microdatos, módulo «Resultados de la simulación»)",
        "url": "https://proyectos.inei.gob.pe/microdatos/",
        "fecha_corte": "2018-12-31",
        "nota": "Pobreza monetaria 2018 estimada por el INEI con el Censo 2017 y la ENAHO (estimación en áreas pequeñas). "
                "Porcentaje de personas en hogares con gasto por persona menor que la línea de pobreza. Intervalo de 95 %. "
                "Recalculado por el observatorio con las 300 simulaciones del INEI; coincide con los intervalos publicados. "
                "Los distritos con «grupo» llevan la cifra de su grupo, como en la publicación del INEI. No es un dato actual.",
        "hogares": n, **r})
    print(f"Pobreza 2018 en Piura: {r['departamento']['pobreza']} % ({r['departamento']['li']}–{r['departamento']['ls']}); "
          f"urbana {r['urbana']['pobreza']} %, rural {r['rural']['pobreza']} %; {len(r['distritos'])} distritos; {n} hogares; "
          f"{n_control} intervalos iguales a los publicados por el INEI")


if __name__ == "__main__":
    prueba() if "--prueba" in sys.argv else main()
