"""Dengue por distrito de Piura desde la sala situacional diaria del CDC-Minsa (ronda 15; reescrito en la ronda 16).

Desde el 13/12/2026 la sala es una aplicación Shiny (https://app7.dge.gob.pe/maps2/shiny_sala_diaria_web/?enf=dengue) y
ya no trae los datos dentro del HTML. Se abre con un navegador sin ventana (Playwright), se elige el departamento de Piura,
se descarga el Excel de la pestaña Indicadores > Por distrito (el mismo botón que usaría una persona) y se lee la fecha de
«Corte diario» y el total de casos del departamento, que sirve para validar. No se usa ningún servicio interno.
Casos = confirmados + probables, la misma definición de la DIRESA. Los fallecidos del CDC no son comparables con los
de la DIRESA (el CDC suma «relacionados» e «en investigación»): la página los muestra solo de la DIRESA.
Navegador: $NAVEGADOR, Brave o Chrome si existen; si no, el Chromium de Playwright (`python -m playwright install chromium`).
Guarda docs/data/dengue_cdc.json (solo el último corte; unos 6 KB).
"""
import io
import os
import re
from pathlib import Path

import pandas as pd

from comun import guardar, verificar_espacio

URL = "https://app7.dge.gob.pe/maps2/shiny_sala_diaria_web/?enf=dengue"
FUENTE = "CDC-Minsa, Sala situacional diaria de dengue"
NAVEGADORES = [os.environ.get("NAVEGADOR"), "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
               "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]


def descargar():
    """(Excel por distrito en bytes, texto de la página) tras elegir Piura en la sala."""
    from playwright.sync_api import sync_playwright
    ruta = next((r for r in NAVEGADORES if r and Path(r).exists()), None)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=ruta, headless=True) if ruta else p.chromium.launch(headless=True)
        try:
            pg = b.new_page(viewport={"width": 1400, "height": 1000}, accept_downloads=True)
            pg.goto(URL, timeout=180_000)
            pg.wait_for_function("!!(window.Shiny && Shiny.shinyapp && Shiny.shinyapp.isConnected())", timeout=120_000)
            pg.wait_for_timeout(8000)  # la app termina de cargar sus listas después de conectarse
            pg.evaluate("Shiny.setInputValue('tab-sel_dep', 'PIURA', {priority: 'event'})")
            pg.wait_for_timeout(4000)
            pg.click("#tab-run")
            pg.wait_for_timeout(15000)
            texto = pg.inner_text("body")
            pg.click("a[data-value='Indicadores']")
            pg.click("a[data-value='Por distrito']")
            pg.wait_for_timeout(10000)
            with pg.expect_download(timeout=120_000) as d:
                pg.click("#tab-dl_tbl_dis")
            return Path(d.value.path()).read_bytes(), texto
        finally:
            b.close()


def corte(texto):
    """Fecha de corte (aaaa-mm-dd) del texto «Corte diario: dd-mm-aaaa»."""
    m = re.search(r"Corte diario:\s*(\d{2})-(\d{2})-(\d{4})", texto)
    if not m:
        raise SystemExit("No se encontró la fecha de corte («Corte diario: …») en la sala del CDC.")
    return f"{m[3]}-{m[2]}-{m[1]}"


def total_departamento(texto):
    """Casos totales que la sala muestra en su tablero, después de elegir Piura (número antes de «CASOS TOTALES»)."""
    m = re.search(r"([\d  ]+)\s*\n\s*CASOS TOTALES", texto)
    return int(re.sub(r"\D", "", m[1])) if m else None


def procesar(xlsx, texto):
    t = pd.read_excel(io.BytesIO(xlsx), dtype=str)
    t.columns = [" ".join(str(c).replace("*", " ").split()) for c in t.columns]  # «Incidencia** x100mil» → «Incidencia x100mil»: las llamadas a notas cambian
    falta = {"Departamento", "Provincia", "Distrito", "Casos", "Incidencia x100mil", "Grave", "Con signos de alarma",
             "Sin signos de alarma"} - set(t.columns)
    if falta:
        raise SystemExit(f"El Excel por distrito del CDC ya no trae las columnas {sorted(falta)}: revisar la sala.")
    t = t[t["Departamento"].str.strip().str.upper() == "PIURA"]
    n = lambda v: int(float(v)) if str(v).strip() not in ("", "nan", "None") else 0
    distritos = []
    for r in sorted(t.to_dict("records"), key=lambda r: -n(r["Casos"])):
        # la sala marca algunos distritos con asteriscos (llamada a una nota de la página); se quita del nombre y se guarda aparte
        nombre = str(r["Distrito"]).strip()
        marca = re.search(r"\s*(\*+)$", nombre)
        distritos.append({"provincia": r["Provincia"].strip(), "distrito": nombre[:marca.start()] if marca else nombre, "casos": n(r["Casos"]),
                          **({"marca": marca[1]} if marca else {}),
                          "incidencia": float(r["Incidencia x100mil"]), "grave": n(r["Grave"]),
                          "con_alarma": n(r["Con signos de alarma"]), "sin_alarma": n(r["Sin signos de alarma"])})
    total = total_departamento(texto)
    suma = sum(d["casos"] for d in distritos)
    # validación: los distritos suman el total del departamento (si no, la tabla cambió o viene incompleta)
    if total is not None and suma != total:
        raise SystemExit(f"Los distritos suman {suma} y el total de Piura es {total}: revisar la sala del CDC.")
    if len(distritos) < 20:
        raise SystemExit(f"Solo {len(distritos)} distritos de Piura en la sala del CDC: revisar la página.")
    return {"fuente": FUENTE, "url": URL, "fecha_corte": corte(texto),
            "nota": "Casos confirmados y probables, acumulados del año, por distrito; los distritos que no figuran no tienen casos. "
                    "Incidencia por 100 mil habitantes, calculada por el CDC. Las cifras se depuran en cortes posteriores.",
            "totales": {"casos": suma, "grave": sum(d["grave"] for d in distritos),
                        "con_alarma": sum(d["con_alarma"] for d in distritos), "sin_alarma": sum(d["sin_alarma"] for d in distritos)},
            "distritos": distritos}


def main():
    verificar_espacio()
    d = procesar(*descargar())
    guardar("dengue_cdc.json", d)
    print(f"Dengue CDC: {d['totales']['casos']} casos en {len(d['distritos'])} distritos de Piura, corte {d['fecha_corte']}")


if __name__ == "__main__":
    main()
