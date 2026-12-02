"""
Sectores de 350 m (hexágonos H3 de resolución 9) de las 26 localidades, con sus conteos del censo y su lluvia de enero a abril,
en un solo archivo liviano para el gráfico de puntos de la pestaña Vulnerabilidad (pedido de Germán Vega, 02/12/2026).

No lee datos crudos: junta lo ya publicado en docs/data/:
  - censo_piura.json (Ciudad de Piura) y censo_loc_*.json (las demás localidades): numerador y denominador de cada indicador
    por sector, población, viviendas y nombre de OpenStreetMap («Sector cerca de …»);
  - lluvia_sectores.json: lluvia de cada sector (promedio de la celda CHIRPS de sus manzanas, ponderado por viviendas).
Salida: docs/data/sectores_puntos.json, sin polígonos (solo el centro del sector).
Uso: python3 scripts/sectores_puntos.py (correr después de censo_inei.py o lluvia_manzanas.py)
"""
import json

from comun import DATOS, guardar


def main():
    censo = json.loads((DATOS / "censo_piura.json").read_text(encoding="utf-8"))
    lluvia = json.loads((DATOS / "lluvia_sectores.json").read_text(encoding="utf-8"))
    claves = [i["k"] for i in censo["indicadores"]]
    sectores, sin_lluvia = [], 0
    for loc in censo["localidades"]:
        hex_ = censo["hexagonos"] if loc["id"] == "metro" else \
            json.loads((DATOS / loc["archivo"]).read_text(encoding="utf-8"))["hexagonos"]
        ll = lluvia["localidades"].get(loc["id"], {}).get("h9", {})
        for f in hex_["features"]:
            q = f["properties"]
            if f["id"] not in ll:
                sin_lluvia += 1
            sectores.append({"id": f["id"], "loc": loc["id"], "n": q["n"], "u": q["u"], "c": f["centro"], "p": q["p"], "v": q["v"],
                             "ll": ll.get(f["id"]), **{k: q[k] for k in claves}})
    # un hexágono del borde puede estar en dos localidades vecinas, cada una con sus propias manzanas: la clave es localidad + código
    assert len({(s["loc"], s["id"]) for s in sectores}) == len(sectores), "sector repetido en una misma localidad"
    assert sin_lluvia == 0, f"{sin_lluvia} sectores sin lluvia en lluvia_sectores.json"
    guardar("sectores_puntos.json", {
        "fuente": "INEI, Censo 2025 por manzana (sumado en hexágonos H3 de unos 350 m); CHIRPS v3; nombres © colaboradores de OpenStreetMap (ODbL)",
        "anios": lluvia["anios"], "minimo": censo["hexagonos"]["minimo"],
        "dispersas": {loc["id"]: loc.get("dispersas") for loc in censo["localidades"]},
        "sectores": sectores})
    print(f"{len(sectores)} sectores en {len(censo['localidades'])} localidades")


if __name__ == "__main__":
    main()
