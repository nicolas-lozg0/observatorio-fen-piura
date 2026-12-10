#!/usr/bin/env bash
# Commit y push de archivos de datos, compartido por los tres workflows (y usable desde la computadora).
# Uso: scripts/guardar_y_subir.sh "Mensaje del commit" ruta1 [ruta2 …]
# - Solo hace commit de las rutas dadas; si no cambiaron, no hace nada.
# - Antes de subir trae lo nuevo con rebase. Si dos corridas tocaron el mismo JSON, gana el que se está subiendo
#   (-X theirs, en un rebase, es el commit propio): son datos generados y el más reciente es el bueno.
# - Hasta 3 intentos, porque GitHub a veces rechaza el push con un error pasajero. Un rebase fallido se aborta
#   antes de reintentar (si no, el intento siguiente falla con «rebase in progress»).
set -u
mensaje="$1"; shift
if [ -n "${GITHUB_ACTIONS:-}" ]; then
  git config user.name "github-actions[bot]"
  git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
fi
git add -- "$@"
if git diff --cached --quiet -- "$@"; then
  echo "Sin cambios en los datos: no hay nada que subir."
  exit 0
fi
git commit --quiet -m "$mensaje" -- "$@"
echo "Commit creado: $(git log --oneline -1)"
for i in 1 2 3; do
  if git pull --quiet --rebase --autostash -X theirs && git push --quiet; then
    echo "Subido a GitHub."
    exit 0
  fi
  git rebase --abort 2>/dev/null
  [ "$i" = 3 ] && { echo "No se pudo subir tras 3 intentos. El commit quedó en esta copia: git pull --rebase && git push"; exit 1; }
  echo "Push falló (intento $i de 3); nuevo intento en $((15 * i)) s"; sleep $((15 * i))
done
