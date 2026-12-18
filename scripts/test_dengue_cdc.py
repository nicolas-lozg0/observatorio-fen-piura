"""Prueba de dengue_cdc.py con un Excel armado a mano (sin red): columnas, filtro de Piura, marcas, totales y fecha."""
import io

import pandas as pd

import dengue_cdc as c


def xlsx(filas):
    b = io.BytesIO()
    pd.DataFrame(filas, columns=["Departamento", "Provincia", "Distrito", "Sin signos de alarma", "Con signos de alarma", "Grave",
                                 "Casos**", "Incidencia** x100mil", "Fallecidos***", "Letalidad*** (%)"]).to_excel(b, index=False)
    return b.getvalue()


castilla = ["PIURA", "PIURA", "CASTILLA", 23, 5, 2, 30, 15.2, 1, 3.3]
texto = lambda total: f"{total}\nCASOS TOTALES\nConfirmados\n... Corte diario: 10-12-2026\n"
assert c.corte(texto(1)) == "2026-12-10" and c.total_departamento("176 564\nCASOS TOTALES") == 176564

# con 2 distritos no pasa el mínimo de 20
try:
    c.procesar(xlsx([castilla, ["PIURA", "SULLANA", "SULLANA****", 11, 1, 0, 12, 6.1, 0, 0], ["TUMBES", "TUMBES", "TUMBES", 1, 1, 1, 3, 1, 0, 0]]), texto(42))
    raise AssertionError("debía rechazar menos de 20 distritos")
except SystemExit as e:
    assert "Solo 2 distritos" in str(e), e
# con 20 copias de Castilla (y Tumbes, que se descarta) los totales cuadran y se calcula todo
filas = [castilla] * 19 + [castilla[:2] + ["SULLANA****"] + castilla[3:], ["TUMBES", "TUMBES", "TUMBES", 1, 1, 1, 3, 1, 0, 0]]
d = c.procesar(xlsx(filas), texto(600))
assert d["totales"] == {"casos": 600, "grave": 40, "con_alarma": 100, "sin_alarma": 460} and d["fecha_corte"] == "2026-12-10", d["totales"]
assert d["distritos"][-1]["distrito"] == "SULLANA" and d["distritos"][-1]["marca"] == "****"
# si los distritos no suman el total del departamento, se detiene
try:
    c.procesar(xlsx(filas), texto(601))
    raise AssertionError("debía rechazar totales que no cuadran")
except SystemExit as e:
    assert "suman 600" in str(e), e
print("OK")
