"""
Contrato entre los datos y la página: cada JSON que docs/index.html carga al arrancar existe, se puede leer y trae
fuente y fecha_corte (los archivos de apoyo, como nombres o mapas, solo deben leerse). Solo biblioteca estándar.
Correr: python3 scripts/test_contrato.py
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
html = (RAIZ / "docs" / "index.html").read_text(encoding="utf-8")
m = re.search(r"/\* ---------- Arranque ---------- \*/(.*?)\]\.map\(", html, re.S)
archivos = re.findall(r'"([a-z0-9_]+\.json)"', m.group(1) if m else "")
assert len(archivos) > 20, f"no se encontró la lista de la carga inicial ({len(archivos)} archivos)"
# archivos de apoyo: no son cifras con fuente propia
APOYO = {"piura_distritos.json", "nombres_cortos_obras.json", "nombres_entidades.json", "obras_revisadas.json",
         "censo_resumen.json", "lineas_pobreza.json"}
errores = []
for a in archivos:
    ruta = RAIZ / "docs" / "data" / a
    try:
        d = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        errores.append(f"{a}: no se puede leer ({e})")
        continue
    if a not in APOYO:
        faltan = [k for k in ("fuente", "fecha_corte") if not d.get(k)]
        if faltan:
            errores.append(f"{a}: le falta {', '.join(faltan)}")
if errores:
    sys.exit("Problemas en los datos:\n  " + "\n  ".join(errores))
print(f"OK: {len(archivos)} archivos")
