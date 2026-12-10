#!/usr/bin/env bash
# Corrida DIARIA desde esta computadora: lluvia y nivel de los ríos (Senamhi). Senamhi no responde a GitHub desde el
# 17/11/2026, y los ríos solo publican las últimas 24 horas: lo que no se lee en el día se pierde. Tarda menos de un minuto.
# Se puede programar con launchd (mantenimiento/pe.udep.observatorio.senamhi.plist; ver mantenimiento/actualizacion_local.md).
# Uso: scripts/actualizar_senamhi.sh [--sin-push]
set -u
cd "$(dirname "$0")/.." || exit 1
PY="${PYTHON:-python3}"
ARCHIVOS="docs/data/lluvia_piura.json docs/data/rios_piura.json"
echo "== $(date '+%F %T') Senamhi: lluvia y ríos"
git pull --rebase --autostash --quiet || { echo "No se pudo hacer git pull."; exit 1; }
fallos=""
"$PY" scripts/lluvia_senamhi.py || fallos="$fallos lluvia_senamhi.py"
"$PY" scripts/rios_senamhi.py || fallos="$fallos rios_senamhi.py"
if [ "${1:-}" = "--sin-push" ]; then
  git add $ARCHIVOS; git diff --cached --quiet || git commit --quiet -m "Actualiza lluvia y ríos (local) $(date +%F)" -- $ARCHIVOS
else
  scripts/guardar_y_subir.sh "Actualiza lluvia y ríos (local) $(date +%F)" $ARCHIVOS || fallos="$fallos push"
fi
[ -n "$fallos" ] && { echo "ATENCIÓN: fallaron:$fallos"; exit 1; }
echo "== Listo."
