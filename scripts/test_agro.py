"""Pruebas de agro_midagri.py: totales de control (transitorios, ventana agosto-mayo) y manejo de filas repetidas.
Uso: /opt/anaconda3/bin/python3 scripts/test_agro.py"""
import pandas as pd

from agro_midagri import ESQUEMA, TRANSITORIOS, leer_bcrp, limpiar

# 1. dos productos con el mismo cultivo se suman; una copia exacta cuenta una vez; vacíos y negativos → 0
f = dict(campana="2024-2025", anio=2024, mes=9, provincia="P", distrito="D", ubigeo="200101", categoria="PERMANENTE", cultivo="LIMON",
         siembras_ha=1.0, cosechas_ha=None, perdidas_ha=0.0, sup_verde_ha=10.0, produccion_t=5.0)
t = pd.DataFrame([f, {**f, "sup_verde_ha": 4.0}, {**f, "cultivo": "PLATANO"}, {**f, "cultivo": "PLATANO"}, {**f, "cultivo": "MANGO", "sup_verde_ha": -2.0}])[ESQUEMA]
r = limpiar(t).set_index("cultivo")
assert r.at["LIMON", "sup_verde_ha"] == 14 and r.at["PLATANO", "sup_verde_ha"] == 10 and r.at["MANGO", "sup_verde_ha"] == 0
assert r.at["LIMON", "cosechas_ha"] == 0

# 2. totales de control (mil ha de siembras de transitorios, agosto a mayo)
d = limpiar(leer_bcrp())
tr = d[d.categoria.isin(TRANSITORIOS) & d.mes.isin([8, 9, 10, 11, 12, 1, 2, 3, 4, 5])].groupby("campana").siembras_ha.sum() / 1000
for c, v in {"2018-2019": 111.7, "2022-2023": 129.6, "2024-2025": 127.1, "2025-2026": 118.5}.items():
    assert abs(tr[c] - v) < 0.06, (c, round(tr[c], 2), v)
print("test_agro: todo bien")
