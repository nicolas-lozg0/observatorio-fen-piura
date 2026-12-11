"""Prueba de dengue_cdc.py con una página mínima armada a mano (sin red): tablas, filtro de Piura, totales y fecha."""
import json

import dengue_cdc as c


def widget(data):
    return f'<script type="application/json" data-for="htmlwidget-x">{json.dumps({"x": {"tag": {"attribs": {"data": data, "columns": []}}}})}</script>'


dist = {"Departamento": ["PIURA", "PIURA", "TUMBES"], "Provincia": ["PIURA", "SULLANA", "TUMBES"], "Distrito": ["CASTILLA", "SULLANA", "TUMBES"],
        "Casos*": [30, 12, 99], "Incidencia* x100mil": [15.2, 6.1, 40.0], "Fallecidos*": [1, None, 0]}
forma = {"Departamento": ["PIURA", "PIURA"], "Provincia": ["PIURA", "SULLANA"], "Distrito": ["CASTILLA", "SULLANA"],
         "Grave": [2, None], "Con signos de alarma": [5, 1], "Sin signos de alarma": [23, 11]}
dep = {"Departamento": ["PIURA", "TUMBES"], "Confirmados": [25, 50], "Probables": [17, 49]}
html = "<p>Acumulado al 10-12-2026 Hora de corte: 08:00</p>" + "".join(widget(t) for t in (dist, forma, dep))

# con 2 distritos no pasa el mínimo de 20: se prueba la validación y luego el cálculo bajando el mínimo
try:
    c.procesar(html)
    raise AssertionError("debía rechazar menos de 20 distritos")
except SystemExit as e:
    assert "Solo 2 distritos" in str(e), e
tabs = c.tablas(html)
assert len(tabs) == 3
f = c.filas(tabs, ["Departamento", "Provincia", "Distrito", "Casos*", "Incidencia* x100mil", "Fallecidos*"])
assert [r["Distrito"] for r in f] == ["CASTILLA", "SULLANA"]  # sin Tumbes
assert c.corte(html) == "2026-12-10"
# con 20 copias de Castilla los totales cuadran y se calcula todo
dist20 = {k: [v[0]] * 20 for k, v in dist.items()}
forma20 = {k: [v[0]] * 20 for k, v in forma.items()}
html20 = "Acumulado al 01-12-2026" + "".join(widget(t) for t in (dist20, forma20, {"Departamento": ["PIURA"], "Confirmados": [400], "Probables": [200]}))
d = c.procesar(html20)
assert d["totales"] == {"casos": 600, "grave": 40, "con_alarma": 100, "sin_alarma": 460} and d["fecha_corte"] == "2026-12-01", d["totales"]
# si los distritos no suman el total del departamento, se detiene
try:
    c.procesar(html20.replace('"Probables": [200]', '"Probables": [201]'))
    raise AssertionError("debía rechazar totales que no cuadran")
except SystemExit as e:
    assert "suman 600" in str(e), e
print("OK")
