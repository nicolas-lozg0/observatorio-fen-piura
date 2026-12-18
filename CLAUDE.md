# Observatorio FEN Piura: contexto para Claude Code

Este archivo da el contexto del proyecto y las reglas de trabajo. Léelo completo antes de empezar y luego lee
`mantenimiento/TRANSFERENCIA.md`, que explica el estado del proyecto, el mapa del repositorio y los pendientes.

## Quién y para qué

- Proyecto del Prof. Germán Vega (Facultad de Ciencias Económicas y Empresariales, Universidad de Piura). Lo desarrolló Rodrigo Lozano como asistente de investigación hasta diciembre de 2026; desde entonces lo continúan las asistentes de investigación del proyecto (UBC).
- La UDEP tiene un comité de comunicación sobre el Fenómeno El Niño (FEN) 2026-2027. A Germán le corresponde la parte económica y social.
- Objetivo: una página web que reúna, en un solo lugar, los indicadores clave para saber "cómo está hoy Piura frente a El Niño", y que se actualice sola. No se generan datos nuevos: solo se recolectan de fuentes públicas.
- Por ahora la página es independiente (GitHub Pages). Más adelante se integrará a la página oficial de la UDEP sobre El Niño (https://www.udep.edu.pe/fen/, hecha en WordPress con Elementor y administrada por DIRCOM). Por eso todo debe poder incrustarse luego como bloque HTML o iframe.

## Decisiones ya tomadas por Germán

- Alojamiento: GitHub Pages, carpeta `docs/`.
- Obras y gasto: todo lo que se gasta en Piura, con prevención (programa 0068) y reconstrucción destacados. Avance financiero y físico, todos los niveles de gobierno, con filtros.
- Dengue: nivel distrito, a la frecuencia más desagregada disponible (semana epidemiológica; la sala diaria del CDC cuando existe). Casos graves, fallecidos, camas y vacunación.
- Precios en mercados (SISAP del MIDAGRI), IPC y diésel.
- Vulnerabilidad: Censo 2025 por manzana (entrega del INEI), sin índices ni ponderaciones.
- Ámbito geográfico: región (departamento) Piura.

## Dónde está cada cosa

- `mantenimiento/scripts.md`: tabla de scripts (qué archivo produce cada uno, cómo y cada cuánto corre, su prueba).
- `mantenimiento/TRANSFERENCIA.md`: estado, fuentes, instalación, automatización, decisiones de método, pendientes y datos fuera del repositorio.
- `mantenimiento/actualizacion_local.md`: lo que se actualiza desde una computadora en Perú o a mano (Senamhi, Infobras, SUSALUD, SISAP, vacunación, ENFEN).
- `mantenimiento/design-system.md`: tokens, componentes y reglas de diseño.
- `mantenimiento/inventario.md`: inventario de fuentes.
- `mantenimiento/avance_*.md`: informe de cada ronda de trabajo.

## Cómo se trabaja una ronda

1. **El pedido empieza con `/grill-me`** (skill `grilling`): antes de tocar nada, Claude junta en una sola ronda las preguntas que de verdad cambian lo que va a hacer, y luego trabaja sin detenerse salvo bloqueos reales.
2. **Rama propia, nunca directo en `main`.** Trabaja en una rama (o un worktree) `ronda-N`. Ojo: `scripts/actualizar_senamhi.sh` corre con launchd en la copia principal y hace pull, commit y push sobre la rama en la que esté; no dejes esa copia en otra rama.
3. **No hagas push a ninguna rama ni cambies la visibilidad del repositorio sin autorización explícita.** Claude deja los commits locales; la persona responsable revisa y sube (o autoriza el push por escrito en el pedido). Nunca `--force`. Tampoco se crean repositorios, se cambian permisos ni se tocan secretos sin pedirlo.
4. **Cierra cada ronda con:**
   - las pruebas corridas: `test_contrato.py`, `revisar_plazos.py`, los `test_*.py` de lo que cambió y `test_pagina.py` si cambió `docs/index.html`;
   - capturas a 375 px y a 1280 px de lo que cambió (en `privado/capturas_tareaN/`, no se suben);
   - un informe `mantenimiento/avance_tareaN.md` con qué se hizo, qué falta y qué revisar antes del push.

## Reglas de trabajo

- Idioma: español, en la página, en los comentarios del código y en la documentación.
- No inventes datos ni columnas. Si algo no se puede verificar, dilo y déjalo marcado como pendiente.
- Cada número de la página debe indicar su fuente y la fecha de actualización.
- No subas al repositorio archivos grandes ni datos personales. `data/raw/`, `data/procesado/`, `privado/` y `notas/` están fuera de git a propósito.
- Código simple y que corra de principio a fin. Antes de dar algo por terminado, córrelo y revisa el resultado.
- Diseño sobrio y legible en celular; nada que dependa de un servidor (GitHub Pages es solo estático).
- Los plazos de «Dato no actualizado» están solo en `PLAZOS` (`docs/index.html`); `revisar_plazos.py` los lee de ahí.
- Si una fuente cambia de formato, el script debe fallar con un mensaje claro y no publicar un dato a medias.
- Todo lo que está en `docs/` se publica: las notas para el equipo van en `mantenimiento/`.

## Entorno

- Python 3.12. `pip install --only-binary=:all: -r requirements.txt` (en macOS 12, sin esa opción falla `cryptography`). Para Vulnerabilidad y `test_pagina.py`, también `requirements-local.txt`.
- `test_pagina.py` y `dengue_cdc.py` usan Brave o Chrome si están instalados; si no, Chromium de Playwright.

## Contexto adicional

- Se pidió al INEI el Censo 2025 por manzana de toda la región Piura. Hoy hay tabulados y cartografía de 26 localidades (entrega del 13/11/2026). Si llega lo demás, se amplía Vulnerabilidad.
- El Mapa de Pobreza 2018 del INEI está integrado por distrito (ver `mantenimiento/analisis_mapa_pobreza_2018.md`); no se estima la pobreza de 2025.
