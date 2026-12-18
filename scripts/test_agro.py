"""Pruebas de agro_midagri.py: limpieza, totales de control, pico de lluvias y golpe de 2023 a precios constantes.
Uso: python3 scripts/test_agro.py (entorno con requirements-local.txt; ver mantenimiento/scripts.md)"""
import pandas as pd

from agro_midagri import ESQUEMA, TRANSITORIOS, calcular, leer_bcrp, limpiar

# 1. dos productos con el mismo cultivo se suman; una copia exacta cuenta una vez; vacíos y negativos → 0
f = dict(campana="2024-2025", anio=2024, mes=9, provincia="P", distrito="D", ubigeo="200101", categoria="PERMANENTE", cultivo="LIMON",
         en_vbp="SI", siembras_ha=1.0, cosechas_ha=None, perdidas_ha=0.0, sup_verde_ha=10.0, produccion_t=5.0, valor_prod_miles_soles=2.0)
t = pd.DataFrame([f, {**f, "sup_verde_ha": 4.0}, {**f, "cultivo": "PLATANO"}, {**f, "cultivo": "PLATANO"}, {**f, "cultivo": "MANGO", "sup_verde_ha": -2.0}])[ESQUEMA]
r = limpiar(t).set_index("cultivo")
assert r.at["LIMON", "sup_verde_ha"] == 14 and r.at["PLATANO", "sup_verde_ha"] == 10 and r.at["MANGO", "sup_verde_ha"] == 0
assert r.at["LIMON", "cosechas_ha"] == 0

# 2. totales de control (mil ha de siembras de transitorios, agosto a mayo)
d = leer_bcrp()
x = limpiar(d.copy())
tr = x[x.categoria.isin(TRANSITORIOS) & x.mes.isin([8, 9, 10, 11, 12, 1, 2, 3, 4, 5])].groupby("campana").siembras_ha.sum() / 1000
for c, v in {"2018-2019": 111.7, "2022-2023": 129.6, "2024-2025": 127.1, "2025-2026": 118.5}.items():
    assert abs(tr[c] - v) < 0.06, (c, round(tr[c], 2), v)

# 3. pico de lluvias (abril, unas 235 mil ha) y golpe de 2023 (negativo y parecido con las dos bases de precios)
c, dist = calcular(d)
assert c["campo"]["pico_mes"] == 4 and 230_000 < c["campo"]["pico_ha"] < 240_000, c["campo"]["pico_ha"]
g = c["nino"]["valor_constante"]
assert g["golpe_millones"] < 0 and abs(g["golpe_millones"] - g["golpe_base_2019_2022"]) < 30, g
assert c["nino"]["marca_verificar"] == "2024-10"
print("test_agro: todo bien")
