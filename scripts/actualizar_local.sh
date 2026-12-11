#!/usr/bin/env bash
# Corrida MENSUAL desde esta computadora, para las fuentes que no responden a los servidores de GitHub o se exportan a mano:
# Infobras (obras), SUSALUD (camas del último mes, serie de 24 meses y ubicación RENIPRESS) y los precios del SISAP
# (exportados a mano en data/raw/sisap/). Lluvia y ríos (Senamhi) van aparte, a diario: scripts/actualizar_senamhi.sh.
# Uso:  scripts/actualizar_local.sh            (actualiza, hace commit y push)
#       scripts/actualizar_local.sh --sin-push (actualiza y hace commit, sin push; para probar)
# Python: usa $PYTHON si está definido (por ejemplo PYTHON=.venv/bin/python); si no, python3.
# Instrucciones: mantenimiento/actualizacion_local.md
set -u

cd "$(dirname "$0")/.." || exit 1
PY="${PYTHON:-python3}"
ARCHIVOS="docs/data/dengue_cdc.json docs/data/infobras_piura.json docs/data/infobras_departamentos.json docs/data/camas_piura.json docs/data/camas_serie.json docs/data/ipress_piura.json docs/data/precios_sisap.json docs/data/precios_mensual.json docs/data/canasta_estimada.json docs/data/sisap_historial.json data/sisap_piura.json"
PUSH=1
[ "${1:-}" = "--sin-push" ] && PUSH=0

# Antes de empezar: rama main y sin cambios pendientes en esos archivos (para no mezclar otra cosa en el commit)
if [ "$(git branch --show-current)" != "main" ]; then
  echo "Estás en la rama $(git branch --show-current); cámbiate a main (git checkout main) y vuelve a correrlo."
  exit 1
fi
if ! git diff --quiet -- $ARCHIVOS || ! git diff --cached --quiet; then
  echo "Hay cambios sin guardar en los datos o en el área de preparación (git status). Resuélvelos antes."
  exit 1
fi

echo "== Trayendo la última versión del repositorio"
git pull --rebase --autostash --quiet || { echo "No se pudo hacer git pull; revisa la conexión o los conflictos."; exit 1; }

fallos=""
echo "== CDC, sala diaria de dengue (respaldo de GitHub Actions: casos por distrito; unos 19 MB)"
"$PY" scripts/test_dengue_cdc.py && "$PY" scripts/dengue_cdc.py || fallos="$fallos dengue_cdc.py"
echo "== Infobras (descarga un Excel de ~57 MB; tarda unos 5 minutos)"
"$PY" scripts/infobras.py || fallos="$fallos infobras.py"
echo "== SUSALUD, camas (último mes publicado)"
# primero la prueba del cálculo: si SUSALUD cambió algo y la prueba falla, no se actualizan las camas
"$PY" scripts/test_camas.py && "$PY" scripts/camas_susalud.py || fallos="$fallos camas_susalud.py"
echo "== SUSALUD, serie de 24 meses (unos 30 MB; SUSALUD revisa meses pasados, por eso se recalculan todos)"
"$PY" scripts/test_camas.py >/dev/null && "$PY" scripts/camas_serie.py || fallos="$fallos camas_serie.py"
echo "== RENIPRESS, ubicación de los establecimientos (unos 20 MB)"
"$PY" scripts/renipress.py || fallos="$fallos renipress.py"
echo "== SISAP, precios de alimentos (lee los Excel exportados a mano en data/raw/sisap/; rehace precios mensuales y canasta)"
"$PY" scripts/test_precios_sisap.py >/dev/null && "$PY" scripts/precios_sisap.py || fallos="$fallos precios_sisap.py"

if [ "$PUSH" = 1 ]; then
  scripts/guardar_y_subir.sh "Actualiza datos locales $(date +%F)" $ARCHIVOS || fallos="$fallos push"
else
  git add $ARCHIVOS
  git diff --cached --quiet || { git commit --quiet -m "Actualiza datos locales $(date +%F)" -- $ARCHIVOS; echo "== Commit creado (sin push): $(git log --oneline -1)"; }
fi

if [ -n "$fallos" ]; then
  echo "ATENCIÓN: fallaron:$fallos. Sus datos anteriores se conservan; revisa los mensajes de arriba."
  exit 1
fi
echo "== Listo."
