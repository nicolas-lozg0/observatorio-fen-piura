"""Dengue por distrito de Piura desde la sala situacional diaria del CDC-Minsa (ronda 15).

La página pública https://app7.dge.gob.pe/maps2/sala_diaria_dengue.html trae los datos dentro del mismo HTML, en tablas
(htmlwidgets «reactable»): no se usa ningún servicio interno. Se leen la tabla por distrito (casos, incidencia,
fallecidos), la de forma clínica por distrito (grave, con y sin signos de alarma) y la fecha de corte («Acumulado al …»).
Casos = confirmados + probables, la misma definición de la DIRESA. Los fallecidos del CDC no son comparables con los
de la DIRESA (el CDC suma «relacionados» e «en investigación»): la página los muestra solo de la DIRESA.
Guarda docs/data/dengue_cdc.json (solo el último corte; unos 6 KB).
"""
import json
import re

from comun import abrir, guardar, verificar_espacio

URL = "https://app7.dge.gob.pe/maps2/sala_diaria_dengue.html"
FUENTE = "CDC-Minsa, Sala situacional diaria de dengue"


def tablas(html):
    """Datos (columna → lista) de cada tabla reactable incrustada en la página."""
    def buscar(o):
        if isinstance(o, dict):
            if isinstance(o.get("data"), dict) and "columns" in o:
                return o["data"]
            o = list(o.values())
        if isinstance(o, list):
            for v in o:
                if (r := buscar(v)) is not None:
                    return r
        return None
    out = []
    for js in re.findall(r'<script type="application/json" data-for="[^"]+">(.*?)</script>', html, re.S):
        try:
            if (d := buscar(json.loads(js))) is not None:
                out.append(d)
        except ValueError:
            continue
    return out


def filas(tabs, columnas):
    """Filas (dict) de la primera tabla que tiene todas las columnas pedidas, solo del departamento de Piura."""
    t = next((t for t in tabs if all(c in t for c in columnas)), None)
    if t is None:
        raise SystemExit(f"La sala del CDC ya no trae una tabla con {columnas}: revisar la página.")
    return [r for r in (dict(zip(t, v)) for v in zip(*t.values())) if str(r["Departamento"]).strip().upper() == "PIURA"]


def corte(html):
    """Fecha de corte (aaaa-mm-dd) del texto «Acumulado al dd-mm-aaaa»."""
    m = re.search(r"Acumulado al (\d{2})-(\d{2})-(\d{4})", html)
    if not m:
        raise SystemExit("No se encontró la fecha de corte («Acumulado al …») en la sala del CDC.")
    return f"{m[3]}-{m[2]}-{m[1]}"


def procesar(html):
    tabs = tablas(html)
    dist = filas(tabs, ["Departamento", "Provincia", "Distrito", "Casos*", "Incidencia* x100mil", "Fallecidos*"])
    forma = {(r["Provincia"], r["Distrito"]): r for r in filas(tabs, ["Departamento", "Distrito", "Grave", "Con signos de alarma"])}
    dep = filas(tabs, ["Departamento", "Confirmados", "Probables"])
    n = lambda v: int(v or 0)
    distritos = []
    for r in sorted(dist, key=lambda r: -n(r["Casos*"])):
        f = forma.get((r["Provincia"], r["Distrito"]), {})
        # la sala marca algunos distritos con «**» (llamada a una nota de la página); se quita del nombre y se guarda aparte
        nombre = str(r["Distrito"]).strip()
        marca = re.search(r"\s*(\*+)$", nombre)
        distritos.append({"provincia": r["Provincia"].strip(), "distrito": nombre[:marca.start()] if marca else nombre, "casos": n(r["Casos*"]),
                          **({"marca": marca[1]} if marca else {}),
                          "incidencia": r["Incidencia* x100mil"], "grave": n(f.get("Grave")),
                          "con_alarma": n(f.get("Con signos de alarma")), "sin_alarma": n(f.get("Sin signos de alarma"))})
    total = n(dep[0]["Confirmados"]) + n(dep[0]["Probables"]) if dep else None
    suma = sum(d["casos"] for d in distritos)
    # validación: los distritos suman el total del departamento (si no, la tabla cambió o viene incompleta)
    if total is not None and suma != total:
        raise SystemExit(f"Los distritos suman {suma} y el total de Piura es {total}: revisar la sala del CDC.")
    if len(distritos) < 20:
        raise SystemExit(f"Solo {len(distritos)} distritos de Piura en la sala del CDC: revisar la página.")
    return {"fuente": FUENTE, "url": URL, "fecha_corte": corte(html),
            "nota": "Casos confirmados y probables, acumulados del año, por distrito; los distritos que no figuran no tienen casos. "
                    "Incidencia por 100 mil habitantes, calculada por el CDC. Las cifras se depuran en cortes posteriores.",
            "totales": {"casos": suma, "grave": sum(d["grave"] for d in distritos),
                        "con_alarma": sum(d["con_alarma"] for d in distritos), "sin_alarma": sum(d["sin_alarma"] for d in distritos)},
            "distritos": distritos}


def main():
    verificar_espacio()
    with abrir(URL, timeout=300) as r:  # unos 19 MB; se lee en memoria y no se guarda
        html = r.read().decode("utf-8")
    d = procesar(html)
    guardar("dengue_cdc.json", d)
    print(f"Dengue CDC: {d['totales']['casos']} casos en {len(d['distritos'])} distritos de Piura, corte {d['fecha_corte']}")


if __name__ == "__main__":
    main()
