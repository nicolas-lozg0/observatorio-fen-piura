# Ronda 16: datos al día, transferencia y Mapa de Pobreza 2018 (17/12/2026)

Rama `ronda-16` en un worktree (`.claude/worktrees/ronda-16`), con 9 commits locales. **No hice push.** La rama sale del
`main` actual y `origin/main` no tiene commits nuevos, así que se puede integrar sin conflictos.

## Resumen por punto

| Punto | Estado | Qué quedó |
| --- | --- | --- |
| 0. Evitar trabajo duplicado | Hecho | Solo existía `main` (igual a `origin/main`), sin PR, sin cambios sin guardar ni otra sesión de Claude. No había trabajo previo de los puntos 1 a 4 ni archivos `00_LEEME_transicion*` |
| 1a. Actualizar datos | Hecho, salvo el SISAP | CDC, vacunación, ENFEN, Infobras y temperatura actualizados. Lo demás ya estaba al día o la fuente no tiene datos nuevos (tabla abajo). El SISAP respondió «500» todo el día |
| 1b. Workflows | 2 de 3 arreglados | `dengue.yml`: la sala del CDC pasó a Shiny y `dengue_cdc.py` la lee con Playwright. `actualizar.yml`: «Revisar plazos» falla solo por el SISAP. `imerg.yml`: falla con «401» porque venció el token (te toca renovarlo) |
| 1c. Tabla por fuente | Hecho | Abajo |
| 1d. Pruebas, consistencia y capturas | Hecho | Todas las pruebas pasan. Las 7 cifras del Resumen están en su pestaña. Capturas en `privado/capturas_tarea16/` |
| 2a. Transferencia | Hecho | `mantenimiento/TRANSFERENCIA.md` (ver «Dónde quedó cada cosa») |
| 2b. `CLAUDE.md` | Hecho | Reescrito y versionado (ya no lo ignora git): reglas de ronda, `/grill-me`, rama propia, sin push sin revisión, capturas e informe |
| 2c. README corto | Hecho | Qué es, enlace, transferencia y créditos. La tabla de scripts pasó a `mantenimiento/scripts.md` |
| 2d. Seguridad | Hecho | Sin claves, tokens ni datos personales en el repositorio ni en su historial (abajo) |
| 2e. Accesos | Recomendación escrita | No cambié permisos (abajo y §8 de `TRANSFERENCIA.md`) |
| 3a-3b. Mapa de Pobreza 2018 | Hecho | (i) panel en Vulnerabilidad; (ii) cruce con las carencias de 2025; (iii) solo evaluado por escrito. `mantenimiento/analisis_mapa_pobreza_2018.md` |
| 4. Transferencia general | Hecho, con huecos | `FEC2026-RA/TRANSFERENCIA_GENERAL.md`, fuera del repositorio y sin mover nada. La tabla de solicitudes no tiene fechas ni expedientes: Gmail personal no tiene esos correos |

## 1c. Fuentes: fecha del dato antes y después

| Fuente | Antes | Después | ¿Se actualizó? | Motivo |
| --- | --- | --- | --- | --- |
| Gasto e inversiones (MEF) | 17/12 | 17/12 | Ya al día | Actions |
| Emergencia FEN (MEF) | 16/12 | 16/12 | Sin cambios | El MEF no publicó nada nuevo |
| Dengue, sala del CDC | 10/12 | **17/12** | **Sí** | La sala pasó a una aplicación Shiny el 13/12; script reescrito. 26 946 casos en 59 distritos |
| Dengue, sala de la DIRESA | 07/12 (SE 48) | 07/12 | No | No hay sala más nueva. La de la semana 48 no trae la tabla por provincias; la página ya lo tolera |
| Vacunación (REUNIS) | 10/12 | **16/12** | **Sí** | Copiada a mano del tablero y verificada; captura de respaldo en `privado/vacunacion/` |
| ENFEN | 30/11 | **14/12 (N.° 22-2026)** | **Sí** | Alerta de El Niño costero, magnitud extraordinaria hasta marzo de 2027. Falta leer el Informe Técnico N.° 22 (Cloudflare) para el dato de Paita |
| Infobras | 31/03 | 31/03 | Archivo nuevo, sin avances nuevos | El archivo del 17/12 sigue sin avances posteriores a marzo |
| Camas (SUSALUD) | 17/11 (octubre) | 17/11 | No | Octubre es el último mes publicado |
| IPC (INEI) | 01/12 (noviembre) | 01/12 | No | El de diciembre sale a inicios de enero |
| Diésel y canasta | — | — | Sin cambios | Sin datos nuevos |
| Temperatura del mar | 16/12 | 16/12 | Ya al día | — |
| Niño 1+2 | 09/12 | 09/12 | Ya al día | Semanal |
| Temperatura del aire | 16/12 | 16/12 | Sí (archivo) | — |
| Lluvia y ríos (Senamhi) | 17/12 | 17/12 | Ya al día | launchd |
| IMERG (NASA) | 15/12 | 15/12 | **No** | Error 401: venció `EARTHDATA_TOKEN` |
| SISAP | 23/11 | 23/11 | **No; vencido** | El portal respondió «500 Internal Server Error» al reintentar |
| Agro, líneas de pobreza, dengue histórico, censo y lluvia por manzana | — | — | No corresponde | Fuentes anuales o fijas |
| **Nuevo:** pobreza 2018 | — | 2018 | Nuevo | Mapa de Pobreza del INEI, punto 3 |

## 1d. Pruebas y revisión

- **Pruebas que pasan:**
  - `test_pagina.py` completo: 9 pestañas a 1280 y 375 px, y las 598 combinaciones de Vulnerabilidad. Le agregué la
    comprobación del panel de pobreza 2018.
  - `test_contrato.py`: 31 archivos.
  - Las pruebas de cada script: `test_dengue`, `test_dengue_cdc` (nueva), `test_camas`, `test_precios_sisap`, `test_gasto_mef`,
    `test_inversiones`, `test_clima`, `test_agro`, `test_censo_inei`, `vacunacion_dengue` y `mapa_pobreza_2018 --prueba`.
- **Error que encontré y corregí** (venía de `main`, no de esta ronda): la sala de la DIRESA de la semana 48 llegó sin la tabla
  por provincias (`totales: null`). Eso causaba tres fallas:
  - la portada perdía la tarjeta del dengue;
  - la pestaña Dengue mostraba «No hay datos validados» y ocultaba el respaldo del CDC;
  - la consola daba error en «Fuentes y método».

  Ahora el total de respaldo sale de la tabla por distritos. El Resumen usa el mismo acumulado que la pestaña (CDC, 26 946 al
  17/12); antes habría mostrado otra cifra.
- **Resumen frente a las pestañas:** las 7 cifras de la portada aparecen iguales en su pestaña. Son dengue 26.946, camas
  59,2 %, desagüe 39.607, gasto 87,5 %, obras 55, canasta +3,1 % y agro 235.606 ha.
- **Capturas** (`privado/capturas_tarea16/`): Resumen, Dengue, Clima y el panel de pobreza 2018, a 1280 y 375 px. Ninguna
  tuvo errores de consola.

## 2d. Seguridad

- **Historial revisado:** 235 commits, en busca de claves, tokens, correos, teléfonos y DNI.
  - Sin claves ni tokens.
  - Los únicos correos son el autor de los commits (`rodrig@Rodrigos-MacBook-Air.local`), direcciones `noreply` y ejemplos de
    skills de terceros que estuvieron en `.claude/skills` y se quitaron (commits `b129a01` y `c40c782`).
- **Lo que se versiona por primera vez** (`CLAUDE.md`, `TRANSFERENCIA.md`, `design-system.md`) no trae correos ni teléfonos.
  Solo nombra a Rodrigo Lozano y al Prof. Germán Vega (crédito del portal); no nombra a quienes continúan, porque **el repositorio es
  público**.
- **Secretos de Actions:** solo `EARTHDATA_TOKEN` (creado el 17/11/2026, ya vencido). Quien continúe necesita su propio token
  de NASA Earthdata; no hay otros secretos.
- **Datos personales en `privado/` y `notas/`** (fuera del repositorio): la búsqueda automática no encontró correos, teléfonos
  ni DNI.

## 2e. Accesos (lo haces tú)

Recomiendo **agregar ya como colaboradoras a las asistentes de investigación que continúan el proyecto**, en Settings → Collaborators. Es inmediato y no cambia
nada. Después, **transferir el repositorio a una organización de GitHub de la UDEP antes de incrustarlo en udep.edu.pe/fen**:
la dirección de la página cambia al transferir y GitHub no redirige la página. Detalle en el §8 de `TRANSFERENCIA.md`.

## Dónde quedó cada cosa

- **Ubicación de los documentos.** Pediste `docs/TRANSFERENCIA.md`, `docs/analisis_mapa_pobreza_2018.md` y
  `docs/avance_tarea16.md`. Los dejé en `mantenimiento/` porque todo lo que está en `docs/` se publica como parte de la
  página, y la regla del repositorio es que las notas del equipo van en `mantenimiento/`. Si prefieres `docs/`, es un
  `git mv`.
- **Sistema de diseño.** `notas/design-system.md` no estaba en git. Dejé una copia versionada en
  `mantenimiento/design-system.md`.
- **Transferencia general.** `TRANSFERENCIA_GENERAL.md` quedó en la raíz de FEC2026-RA, como pediste. Es el único archivo que
  escribí fuera del repositorio; no moví, copié ni borré nada.

## Antes de hacer push, revisa

1. **`CLAUDE.md` en la copia principal.** Ahí sigue como archivo sin versionar. Al integrar esta rama, `git pull` o `git merge`
   fallará con «untracked working tree files would be overwritten». Eso también rompería el `pull` de
   `actualizar_senamhi.sh`. Antes de integrar, renómbralo (`mv CLAUDE.md CLAUDE.md.viejo`) o bórralo: la versión nueva lo
   reemplaza.
2. **Los textos nuevos:**
   - `TRANSFERENCIA.md`: sobre todo el §7 (pendientes) y el §8 (accesos);
   - `CLAUDE.md`;
   - el README;
   - `analisis_mapa_pobreza_2018.md`.
3. **El panel «Pobreza monetaria 2018»** en Vulnerabilidad (capturas `r16_vulnerabilidad_pobreza2018_*`). Revisa que el
   rótulo de dato viejo y la tabla de 26 localidades te parezcan bien para publicar.
4. **El comunicado ENFEN N.° 22:** los 3 puntos y el horizonte que redacté.
5. **`TRANSFERENCIA_GENERAL.md`:**
   - completar para qué es la base «LSSE 2027»;
   - completar fechas y expedientes de las solicitudes;
   - decidir sobre los archivos sensibles (§6).
6. **Después del push:**
   - renovar `EARTHDATA_TOKEN`;
   - exportar el SISAP cuando el portal responda;
   - agregar colaboradoras;
   - instalar el script del Senamhi en una computadora del equipo.

## Skills

- **Usadas:**
  - `grilling` (grill-me), para la ronda de preguntas inicial;
  - pruebas con Playwright, como en `webapp-testing`.
- **No usadas en esta ronda:** `modern-web-guidance`, `frontend-design` y `dataviz`. El panel nuevo reutiliza los
  componentes y la escala `--v1` a `--v5`, que ya se habían validado con dataviz.
- **No disponibles:**
  - «EGM» no existe como skill, solo como agentes `egm:*` (no los usé);
  - el servidor MCP `claude-artifacts` no conectó.
