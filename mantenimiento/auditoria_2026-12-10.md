# Auditoría del Observatorio FEN Piura (10/12/2026)

Solo lectura: no se cambió ningún archivo. Parte A: los 8 revisores EGM (texto de la página, documentación y pipeline de datos). Parte B: la página frente a Modern Web Guidance.

## Estado de las correcciones (10/12/2026)

**Corregidos:** 1-11, 16-31, 33-36 y 38 de la parte A; B2-B11 de la parte B. Resumen:
- Obras: la vigencia se mide por el último mes con avance, así que el aviso «Dato no actualizado» ya aparece; el pie de la portada dice «sin registros nuevos desde marzo de 2026».
- Cabecera y barra superior: dicen qué se actualiza solo y qué a mano; la barra muestra «N de M fuentes al día · última: …».
- Pipeline: `guardar()` no reescribe archivos iguales y escribe de forma atómica; `concurrency` en los 3 workflows; un solo `guardar_y_subir.sh` con `rebase --abort`; cada fuente es un paso opcional; el guardado corre siempre; ENFEN ya no pone la ejecución en rojo; Senamhi sale de la CI y pasa a `actualizar_senamhi.sh` (diario, con plantilla de launchd); `revisar_plazos.py` y `test_contrato.py` en la CI; `test_inversiones.py`; reintentos y control de cordura en inversiones; ríos con fecha de la última lectura y alerta conservada; IPC falla si no puede leer el informe más reciente; cron de dengue fuera de la hora en punto.
- Documentación: `README.md` con la tabla de scripts; inventario versionado en `mantenimiento/inventario.md`; guía local reescrita; notas internas fuera de `docs/` (ya no se publican); entorno y versiones en `requirements-local.txt`.
- Página: textos de método sin rutas internas ni historial (nueva lista «Cambios de método»), detalle técnico de Vulnerabilidad en un desplegable, «Cómo se calcula» en todas las pestañas, tabla de fuentes al día (Senamhi local, SISAP ya publicado), escala del ENFEN, «sin aviso = sin alerta oficial», 0068 y advertencia de diciembre en la tarjeta del gasto, la página carga aunque falle el gasto, puntos del ENFEN rotulados como selección a mano, términos y erratas.
- Web: CSP en `<meta>` (probada en todas las pestañas), `referrerpolicy` en el CDN, `caption` y `scope` en todas las tablas, `esc()` en los nombres que faltaban, sin manejadores en línea, `width`/`height` en el radar, `font-size-adjust`, área táctil de 24 px en los puntos del mapa.

**Pendientes, para decidir con Germán:** 12 (canasta estimada en la portada; por ahora el pie de la página la declara como única estimación propia), 13 y 14 (recorte de alcance y pestaña Vulnerabilidad aparte), 15 (scripts de tesis) y 32 (IMERG y fuentes del mar duplicadas).

**Pendientes, con motivo:**
- B1 (carga inicial): los 4 archivos más pesados (gasto, Infobras, dengue histórico e inversiones; unos 345 KB de los 400 KB comprimidos) los usa el Resumen, así que cargarlos por pestaña no acelera la portada. Requeriría un resumen precalculado.
- 25 (referencia histórica de 1997-98 y 2017 en la tarjeta de El Niño): falta una fuente verificada para las cifras.
- 27 (parcial): las entradas largas del glosario (temperatura y lluvia) siguen igual.
- 29 (parcial): Clima no tiene bloque de método propio y el orden de «Cómo se generan las frases» no cambió.
- 30: titular y vencimiento del token de Earthdata, colaboradores y quién recibe los correos quedan marcados «Pendiente» en la guía.
- 37 (parcial): `PERU` y `abrir` ya se comparten; unir los dos scripts de camas y el doble historial del SISAP no se hizo.
- 38 (parcial): «Ciudad» frente a «ciudad de Piura» no se unificó.

## Parte A. Revisión EGM


**Objetivo:** `observatorio-fen-piura`. Revisé el texto visible de `docs/index.html`, la documentación y el pipeline de datos (`scripts/`, `.github/workflows/`, `scripts/actualizar_local.sh`).
**Fecha:** 2026-12-10. Es una auditoría de solo lectura: no se modificó ningún archivo del proyecto.

## Estado de los revisores

El plugin EGM 0.2.0 trae 8 revisores. No hay un noveno, porque `bootstrap-orchestrator` y `synthesizer` no revisan.

| Revisor | Estado |
| --- | --- |
| structural | completado |
| style | completado |
| comprehension | completado |
| design | completado |
| codebase-details | completado |
| implementation-readiness | completado |
| inventive-catalyst | completado |
| zoom-out | completado |

**Archivos del alcance que no existen:**
- `README.md` no existe.
- `docs/inventario.md` tampoco existe. El inventario está en `notas/inventario.md`, que `.gitignore:11` deja fuera del repositorio, y los revisores leyeron esa copia.

Verifiqué a mano estos hallazgos:
- `actualizacion_local.md:28` (ruta absoluta);
- `.gitignore:11,16`;
- `index.html:868-869`;
- `infobras.py:93,133`;
- `dengue.yml:8`;
- `actualizar_local.sh:12,50`.

**Severidades:** 12 altas, 18 medias y 8 bajas (38 hallazgos en total). Entre corchetes van los revisores que coincidieron en cada uno.

---

## Severidad alta

### 1. La fecha de Obras parece de hoy, pero los datos están congelados desde marzo de 2026
- **Dónde:** `scripts/infobras.py:93,133,144`; `docs/index.html:1580` (`PLAZOS.obras: 35`), `:4765` (pie de la portada con `piePais()`).
- **Qué está mal:**
  - `fecha_corte` toma la «Fecha de consulta» de Infobras, que cambia cada día. Por eso el aviso «Dato no actualizado» no aparece nunca.
  - La propia página reconoce, en `:1349` y `:1493`, que no hay avances desde marzo.
  - La tarjeta de la portada no menciona que los datos están congelados.
- **Por qué importa:** rompe la regla central («cada número indica su fecha»). Un periodista citaría las obras paralizadas como si fueran de hoy.
- **Sugerencia:**
  - Que `fecha_corte` sea el mes de avance más reciente de las filas de Piura, y guardar aparte `fecha_consulta`. El aviso que ya existe hará el resto.
  - Mostrar «sin registros nuevos desde marzo de 2026» también en la portada.
  - Sacar Infobras de la rutina mensual hasta que la Contraloría vuelva a publicar.
- [inventive, comprehension]

### 2. La cabecera dice «los datos se recogen solos», pero varias fuentes se cargan a mano
- **Dónde:** `docs/index.html:868-869`, también `:1559-1560`.
- **Qué está mal:**
  - Muchas fuentes dependen de una persona:
    - Infobras, SUSALUD y Senamhi se actualizan con un script local;
    - SISAP (exportación a mano), el JSON del ENFEN, agro y obras revisadas se cargan a mano.
  - El subtítulo nombra 5 temas, pero hay 10 pestañas: faltan Clima, Vulnerabilidad y Agro.
- **Por qué importa:** es lo primero que lee la prensa o el comité, y es falso.
- **Sugerencia:** «Clima, dengue, gasto público, obras, vivienda, salud, precios y agro en Piura frente al Fenómeno El Niño. Los datos vienen de fuentes públicas: la mayoría se actualiza sola y algunas a mano (ver Fuentes y método). Cada cifra indica su fuente y su fecha.»
- [style, structural, inventive]

### 3. «Actualizado al» muestra la fecha de la fuente más reciente, no la de todas
- **Dónde:** `docs/index.html:5431-5432` (`Math.max(...fechas)`), explicado en `:1522-1523`.
- **Qué está mal:** basta con que IMERG corra hoy para que la barra diga «hoy», aunque camas, SISAP, ENFEN u Obras tengan semanas o meses.
- **Por qué importa:** un lector toma esa fecha como la vigencia de toda la página.
- **Sugerencia:**
  - Cambiar a «Última fuente actualizada: …».
  - Mejor aún, a «13 de 15 fuentes al día · 2 con dato antiguo», calculado con `PLAZOS` y la función de aviso que ya existen.
  - Ajustar `test_pagina.py`.
- [inventive, comprehension]

### 4. Los niveles de los ríos dependen de que una persona corra cada día un script pesado
- **Dónde:** `docs/actualizacion_local.md:19`; `scripts/actualizar_local.sh:30-44`.
- **Qué está mal:**
  - Senamhi solo publica las últimas 24 h, así que la lectura que no se hace en el día se pierde. Ya se perdió del 17 al 29/11/2026.
  - El script mezcla lo diario y liviano (Senamhi, segundos) con lo mensual y pesado (Infobras 57 MB, serie SUSALUD 30 MB, RENIPRESS 20 MB), así que nadie lo correrá a diario.
  - No hay una tarea programada ni un segundo operador.
- **Por qué importa:** es la temporada de lluvias, y esa pérdida es irreversible.
- **Sugerencia:**
  - Separar un script diario (solo `lluvia_senamhi.py` y `rios_senamhi.py`) y programarlo con `launchd` en la misma Mac, con commit y push.
  - Dejar el resto como corrida mensual.
  - Darle a `actualizacion_local.md:149` (runner propio) un responsable y una fecha.
- [readiness, inventive, comprehension, design, zoom-out]

### 5. No hay alerta fuera del navegador cuando una fuente se desactualiza
- **Dónde:** `.github/workflows/actualizar.yml:113-114,121`; `docs/index.html:1580` (`PLAZOS`).
- **Qué está mal:**
  - El único control de frescura corre en el navegador del lector.
  - Las fuentes locales (Infobras, SUSALUD, SISAP, Senamhi) no tienen ninguna alarma.
  - Las fallas de lluvia y ríos están marcadas como «esperadas».
- **Por qué importa:** la página puede mostrar «Dato no actualizado» durante semanas sin que nadie del equipo se entere.
- **Sugerencia:**
  - Pasar `PLAZOS` a `docs/data/plazos.json`, que lean la página y un paso nuevo del workflow.
  - Ese paso compara `fecha_corte` con la fecha de hoy y falla con un resumen, para que GitHub mande el correo.
- [design, readiness, inventive]

### 6. En el workflow diario, una falla en gasto o inversiones bloquea todas las demás fuentes
- **Dónde:** `.github/workflows/actualizar.yml:28-36,73`.
- **Qué está mal:**
  - Los tests de censo y clima, `gasto_mef.py` e `inversiones_mef.py` no tienen `continue-on-error`.
  - El paso «Guardar datos nuevos» no tiene `if: always()`.
- **Por qué importa:**
  - Si falla `inversiones_mef.py`, se pierden el gasto ya calculado y todas las fuentes siguientes.
  - Un test de clima roto impide actualizar el gasto del MEF, que no tiene nada que ver.
- **Sugerencia:**
  - Poner cada test delante solo de su script (`python scripts/test_clima.py && python scripts/tsm_paita.py`).
  - Volver opcionales gasto e inversiones e incluirlos en el resumen.
  - Agregar `if: always()` al guardado.
  - Sacar `test_censo_inei.py` de la corrida diaria, porque el censo es un archivo fijo.
- [design, structural]

### 7. Hay carreras de commits: tres workflows y el script local escriben en `main`, sin `concurrency`
- **Dónde:** `actualizar.yml:73-84`, `dengue.yml:26-37`, `imerg.yml:30-40`; `actualizar_local.sh:12,54`.
- **Qué está mal:**
  - GitHub atrasa los cron entre 4 y 9 horas (lo dice `actualizar.yml:8`), así que las corridas se solapan.
  - `procesado` cambia en cada corrida, lo que hace que `pull --rebase` choque en JSON de una sola línea.
  - El bucle de reintentos nunca hace `git rebase --abort`: los intentos 2 y 3 fallan con «rebase in progress».
  - `lluvia_piura.json` y `rios_piura.json` tienen dos escritores (CI y el script local).
  - El bloque de push está copiado 3 veces.
- **Sugerencia:**
  - Agregar `concurrency: {group: datos-main, cancel-in-progress: false}` a los 3 workflows.
  - Si el rebase falla: `git rebase --abort`, `git reset --hard origin/main`, regenerar y volver a hacer commit.
  - Pasar el bloque a un solo `scripts/guardar_y_subir.sh`.
  - Dejar un solo dueño para lluvia y ríos.
- [design, structural, zoom-out]

### 8. No hay README y el contexto del traspaso no está en el repositorio
- **Dónde:** falta `README.md` (lo pide `CLAUDE.md:77`); `.gitignore:11` (`notas/`) y `:16` (`CLAUDE.md`).
- **Qué está mal:**
  - Las reglas del proyecto y el inventario solo existen en una computadora.
  - Hay unos 30 scripts en una carpeta plana. Algunos corren en CI, otros en local, otros a mano una sola vez y otros son tests, y nada lo explica.
- **Por qué importa:** quien clone el repositorio no sabe qué script produce cada archivo de `docs/data/`, ni cómo ni cuándo se actualiza.
- **Sugerencia:**
  - Escribir un README corto en español con una tabla: script → archivo de salida → cómo corre (workflow, local o a mano) → frecuencia → plazo del aviso → test. Se puede partir de los textos de `frecuencia` de `index.html:5276-5313`.
  - Agregar los secretos, el responsable y enlaces a la guía local.
- [los 8 revisores]

### 9. El inventario está en otro lugar, es privado y está desactualizado
- **Dónde:** `notas/inventario.md:3,11,14,16,106,142,154,174,180,182-187`; `CLAUDE.md:43`.
- **Qué está mal:**
  - La verificación es del 30/10/2026.
  - Dice que Infobras y SUSALUD se pueden automatizar, pero hoy corren en local.
  - Dice que SISAP está «Pendiente», pero ya se publica.
  - Dice que Infobras es «diario», pero está congelado.
  - Faltan Senamhi, NOAA, IMERG, Open-Meteo, IPC, Osinergmin, ENFEN, CHIRPS, Censo 2025, agro y líneas de pobreza.
  - Las «Decisiones que necesito de Germán» siguen abiertas aunque la página ya las aplica.
- **Por qué importa:** fue el primer entregable a Germán y hoy contradice la página. Además, sin una lista canónica de indicadores no hay con qué decir «no» a nuevos (ver hallazgo 13).
- **Sugerencia:**
  - Moverlo a `docs/inventario.md` o versionar una copia sin datos privados.
  - Agregar las columnas «Cómo se actualiza hoy» y «Fecha de verificación».
  - Agregar las fuentes que faltan.
  - Convertir 182-187 en «Decisiones tomadas», con la fecha de cada una.
- [readiness, structural, codebase, zoom-out, inventive]

### 10. `actualizacion_local.md` describe una versión anterior del script
- **Dónde:** `docs/actualizacion_local.md:1,3,11,19,50,51,60,75,149` frente a `scripts/actualizar_local.sh:12,30-44,50`.

| Punto | La guía dice | El script hace o la página tiene |
| --- | --- | --- |
| Fuentes | «Dos fuentes» | 7 scripts: + `camas_serie`, `renipress`, `precios_sisap`, `lluvia_senamhi`, `rios_senamhi` |
| Archivos | «sus 5 archivos» | 9 archivos en `ARCHIVOS` |
| Mensaje de commit | «Actualiza Infobras y camas (local)» | «Actualiza Infobras y SUSALUD (local)», aunque el commit también incluye SISAP y Senamhi |
| Descarte (`:60`) | nombra 2 archivos | el script revisa los 9 y cualquier cambio preparado (staged) |
| Plazo de lluvia (`:19`) | 3 días | `PLAZOS.lluvia` es 2; ríos (2) no aparece |
| Pestañas (`:75`) | 7 | 10 |
| `:11` «El resto sigue automático» | MEF, IPC y dengue | omite diésel, precios, TSM, Niño 1+2, temperatura, ENFEN e IMERG |

- **Por qué importa:** es la única guía para un reemplazo, y si falla da instrucciones para los archivos equivocados.
- **Sugerencia:**
  - Reescribir los pasos 3 y 4 a partir de `ARCHIVOS` y de las líneas `echo "=="`.
  - Usar un solo mensaje («Actualiza datos locales AAAA-MM-DD») en la guía y en el script.
  - Para descartar: `git restore docs/data data/sisap_piura.json`.
  - Escribir «todas las pestañas».
  - Listar los 3 workflows con su horario.
- [los 8 revisores]

### 11. Las notas internas y una ruta personal se publican en el sitio
- **Dónde:** `docs/actualizacion_local.md:28` (`cd "<ruta personal>"`); `actualizar.yml:1-3` (Pages publica `docs/`).
- **Qué está mal:**
  - Todo `.md` dentro de `docs/` se sirve públicamente. Eso incluye la guía, con el nombre de usuario y la ruta local, y los `avance_*.md`.
  - El `noindex` de `index.html:8` no cubre los `.md`.
- **Por qué importa:** viola «no subas datos personales» y expone detalles internos en cuanto Pages o el repositorio sean públicos.
- **Sugerencia:**
  - Dejar en `docs/` solo los archivos del sitio y mover las notas para mantenedores a una carpeta versionada fuera de `docs/`.
  - Reemplazar la línea 28 por «desde la carpeta del proyecto: `cd observatorio-fen-piura`».
  - Antes de hacer público el repositorio, revisar qué sirve Pages.
- [structural, inventive]

### 12. La portada muestra una estimación propia como titular de precios
- **Dónde:** `docs/index.html:4782-4784`; `scripts/precios_mensual.py:1-17`.
- **Qué está mal:** la canasta «estimada» del Observatorio combina ponderadores del INEI, precios del SISAP, IPC nacional y diésel.
- **Por qué importa:** contradice `CLAUDE.md:9` («No se generan datos nuevos») y el pie de la página. La etiqueta «no es una cifra oficial» no basta para un titular.
- **Sugerencia:**
  - Mostrar en la portada el IPC oficial (ya está en `ipc_piura.json`).
  - Llevar la canasta estimada a la pestaña Precios como análisis secundario, o retirarla.
  - Confirmar con Germán.
- [zoom-out]

## Severidad media

### 13. El alcance se desvió mucho de los 10 a 20 indicadores
- **Dónde:** `docs/index.html:880-889` (10 pestañas); unos 80 JSON en `docs/data`; 39 scripts (unas 7.100 líneas).
- **Qué está mal:** hay más de 50 indicadores, más 23 indicadores censales. Cerca del 38 % del código es el bloque censo, lluvia y terreno, que es estático.
- **Por qué importa:** la complejidad no es proporcional al objetivo, y explica casi todos los problemas de mantenimiento.
- **Sugerencia:** versión mínima con Resumen, Dengue, Gasto, Obras, Salud, Clima reducido (ENFEN, una temperatura del mar, ríos y radar) y Fuentes. Lo demás se enlaza desde otra página. Hay que decidirlo con Germán, porque varias pestañas las pidió él.
- [zoom-out]

### 14. La pestaña Vulnerabilidad es una aplicación de investigación dentro del observatorio
- **Dónde:** `docs/index.html:1064-1210`. Scripts: `censo_inei.py`, `lluvia_manzanas.py`, `zonas_censales.py`, `terreno_curvas.py`, `sectores_puntos.py`. Datos: 25 `censo_loc_*.json` y otros.
- **Qué está mal:**
  - Tiene 3 mapas, hexágonos H3, ejes configurables y geolocalización, y nada de eso se actualiza.
  - `CLAUDE.md:84-87` lo marca como «no es tarea ahora».
- **Por qué importa:** es lo que más pesa en código, en página y en pruebas (`test_pagina.py`, 786 líneas), y a 375 px hace la página muy larga.
- **Sugerencia:** moverla a `docs/vulnerabilidad.html` (ya hay un precedente: la infografía aparte) y dejar una tarjeta con enlace.
- [zoom-out, inventive]

### 15. Hay scripts de tesis mezclados con el pipeline del observatorio
- **Dónde:** `scripts/hand_manzanas.py:14-23,35`; `scripts/lluvia_manzanas.py:15`.
- **Qué está mal:**
  - Escriben en `data/procesado/` («análisis econométrico, no se publica») y en `privado/`.
  - HAND está «en pausa».
- **Sugerencia:** moverlos al repositorio de la tesis y borrar `hand_manzanas.py` de este.
- [zoom-out]

### 16. Los scripts manuales y sus dependencias no están documentados
- **Dónde:**
  - Sin workflow ni script local: `censo_inei`, `zonas_censales`, `terreno_curvas`, `lluvia_manzanas`, `hand_manzanas`, `sectores_puntos`, `mapa_distritos`, `lineas_pobreza`, `agro_midagri` y `dengue_historico`.
  - Los recurrentes: líneas de pobreza anual (`index.html:5287`) y agro mensual (`:5293`).
- **Qué está mal:**
  - `requirements.txt` solo trae pandas, openpyxl, pypdf y pdfplumber.
  - Faltan geopandas, pyogrio, shapely, h3, pyproj, tifffile, scipy, scikit-image, matplotlib y playwright.
  - `agro_midagri.py:11`, `terreno_curvas.py:19` y `zonas_censales.py:18` tienen fija la ruta `/opt/anaconda3/bin/python3`.
- **Por qué importa:** nadie más puede regenerar Vulnerabilidad, Agro ni el dengue histórico.
- **Sugerencia:**
  - Agregar una sección «Scripts a mano» con, por script: archivo de entrada, salida, frecuencia y entorno.
  - Crear un `requirements-geo.txt` con versiones fijadas.
- [comprehension, codebase, readiness]

### 17. El entorno local no se puede reproducir
- **Dónde:** `docs/actualizacion_local.md:28-29,85`; `scripts/actualizar_local.sh:31-44` (usa `python3`); `requirements-local.txt`.
- **Qué está mal:**
  - Usa el `pip3` y el `python3` del sistema, sin entorno virtual y sin versión.
  - En esta Mac, `python3` es `/usr/bin` y el entorno real es Anaconda con numpy 1.26.4.
  - La CI usa 3.12.
- **Por qué importa:** en otra Mac, o con otro `python3` en el PATH, los scripts fallan o dan resultados con otras versiones de las librerías.
- **Sugerencia:**
  - Documentar `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt -r requirements-local.txt`.
  - Que `actualizar_local.sh` use `${PYTHON:-python3}`.
  - Fijar las versiones.
- [readiness, más una nota del entorno del usuario]

### 18. Los plazos de «Dato no actualizado» están escritos en 3 lugares y ya no coinciden
- **Dónde:** `docs/index.html:1358-1360` (lista de 5 fuentes) frente a `PLAZOS` en `:1580` (15 claves); `actualizacion_local.md:15-19,92,105,126`.
- **Qué está mal:**
  - Faltan lluvia (2), ríos (2), TSM (4), IMERG (2), Niño 1+2 (14), temperatura (12), ENFEN (20) y SISAP (14).
  - La guía usa «a los N días», mientras que el código avisa cuando pasan más de N días.
- **Sugerencia:**
  - Borrar la lista escrita a mano y remitir a la tabla de Fuentes, que ya sale de `PLAZOS` (`:5299`).
  - En la guía, decir «la página avisa si pasan más de N días».
- [los 8 revisores]

### 19. La tabla de Fuentes dice que Senamhi se actualiza a diario sola, y SISAP sigue como «pendiente»
- **Dónde:** `docs/index.html:5307,5310` («Diaria») y `:5317-5319` («Precios: SISAP… en preparación»).
- **Qué está mal:**
  - Senamhi solo llega con el script local.
  - SISAP ya tiene pestaña, plazo y canasta.
- **Sugerencia:**
  - Para Senamhi: «Diaria, desde una computadora (Senamhi no responde a GitHub)».
  - Agregar SISAP a la tabla de fuentes («Semanal; se exporta a mano») y dejar como pendiente solo la vacunación.
- [codebase, readiness]

### 20. Hay escrituras que no son idempotentes y que generan ruido
- **Dónde:** `scripts/comun.py:58` (`guardar()` siempre pone `procesado`); comparación local en `ipc_inei.py:172-175`.
- **Qué está mal:** cada corrida reescribe archivos aunque los datos no cambien.
- **Por qué importa:** genera commits vacíos de contenido y reconstrucciones de Pages, y hace más probables los conflictos del hallazgo 7.
- **Sugerencia:** mover a `guardar()` la comparación «sin `procesado`; si es igual, no escribir» y borrar la copia de `ipc_inei.py`.
- [design]

### 21. `inversiones_mef.py` no tiene reintento, ni salto si nada cambió, ni control de cordura
- **Dónde:** `scripts/inversiones_mef.py:26-47`.
- **Qué está mal:**
  - Baja `DETALLE_INVERSIONES.csv` completo dos veces al día.
  - No reintenta si la descarga se corta (el propio comentario lo admite).
  - Guarda resultados vacíos o con `encontrados == 0`.
  - Depende en silencio de `infobras_piura.json`, que solo genera el script local.
- **Sugerencia:**
  - Saltar la corrida si `fecha_corte` no cambió.
  - Mover a `comun.py` el bucle de lectura con reintento de `gasto_mef.py:109-118`.
  - Abortar sin guardar si las filas caen más del 50 %.
- [design]

### 22. Hay datos viejos que se muestran como frescos y cambios de formato que pasan en silencio
- **Dónde:** `rios_senamhi.py:89-93,108-117,126`; `ipc_inei.py:144-151`; `gasto_mef.py:105`; `docs/index.html:1702-1705`.
- **Qué está mal:**
  - Ríos: `fecha_corte` es la de hoy aunque una estación haya dejado de enviar datos. Además, si falla la página de alertas, `alerta` pasa a `None` y la alerta desaparece.
  - IPC: un PDF sin «Cuadro 2» solo se imprime en pantalla y el paso sale «correcto».
  - Gasto: si el MEF deja de enviar `Last-Modified`, se compara `None == None` y no se vuelve a leer nunca.
  - Página: `aviso()` no avisa si `fecha_corte` es nulo.
- **Sugerencia:**
  - Guardar una fecha por estación.
  - Conservar la alerta anterior si falla la descarga.
  - Que el IPC salga con error si un informe nuevo no se pudo leer.
  - Saltar la lectura del gasto solo si `fecha` existe.
  - En `aviso()`, tratar la fecha faltante como desactualizada.
- [design]

### 23. Falta cobertura de tests en la lógica de mayor riesgo
- **Dónde:** `scripts/test_*.py`; `actualizar.yml`.
- **Qué está mal:**
  - Ningún test cubre `inversiones_mef.py`, que alimenta la alerta «más pagado que construido» y el cruce por CUI, ni `fen_mef.py`, `diesel_osinergmin.py` (PDF), `renipress.py` o `infobras.py` (solo 2 asserts en línea).
  - `test_agro.py` no corre en ninguna parte.
  - `test_pagina.py` solo corre en local.
- **Sugerencia:**
  - Escribir un `test_inversiones.py` pequeño: avance mayor a 100 %, CUI sin pareja, financiero frente a físico.
  - Agregar a la CI un test de contrato solo con la biblioteca estándar: cada JSON que carga la página (`index.html:5404-5407`) existe, se puede leer y tiene `fuente`, `url`, `fecha_corte` y las columnas que lee la página.
- [design, structural]

### 24. El titular del gasto en la portada engaña en diciembre y no trata de El Niño
- **Dónde:** `docs/index.html:4756-4757`; advertencia escondida en `:1489-1491`.
- **Qué está mal:**
  - «El gasto va más lento que el calendario» usa una referencia lineal, y a fin de año casi todo sale lento.
  - La cifra es todo el presupuesto de Piura, no el gasto ligado a El Niño. El 0068 y la emergencia FEN solo aparecen en el detalle (`:999`).
- **Sugerencia:**
  - Comparar con la misma fecha del año anterior, o mostrar la advertencia en la tarjeta.
  - Llevar el programa 0068 o la emergencia FEN a la portada.
- [comprehension]

### 25. Las cifras de El Niño no tienen escala para interpretarlas
- **Dónde:** `docs/index.html:4693-4718`.
- **Qué está mal:**
  - «+X °C sobre lo normal» y «Magnitud prevista: extraordinaria» no traen una referencia (1997-98, 2017) ni la escala del ENFEN.
  - Los ríos no tienen umbrales.
- **Sugerencia:**
  - Agregar una línea de referencia histórica de la misma fuente.
  - Agregar una ayuda con la escala débil, moderada, fuerte y extraordinaria.
  - Escribir «sin aviso del Senamhi = sin alerta oficial».
- [comprehension]

### 26. Notas internas de desarrollo en el texto público
- **Dónde:** `docs/index.html:1397,1400,1417,1468,1473,1497,1500,1512`.
- **Qué está mal:**
  - Hay rutas como `scripts/censo_inei.py` y `data/nombres_zonas_override.csv` (con «override» en inglés).
  - Aparecen planes de trabajo, como «solo necesitará un adaptador».
- **Sugerencia:**
  - Quitar las rutas o decir «(ver el código en el repositorio)».
  - En `:1417`: «una tabla de correcciones revisadas a mano, que siempre gana».
- [style]

### 27. El método es ilegible para un lector general
- **Dónde:** `docs/index.html:1363-1397` (una sola viñeta de unas 35 líneas), `:1405-1473`; glosario `temp` (`:1609`) y `lluvia` (`:1620`), de unas 250 palabras cada uno.
- **Qué está mal:** usa «H3, resolución 9», «TIN», «UTM 17 S», «centroide», «⌈n/3⌉» y «zoom 16» sin explicarlos.
- **Sugerencia:**
  - En cada punto, 1 o 2 frases en lenguaje llano y el detalle técnico en un desplegable «Detalle técnico».
  - Explicar cada término la primera vez que aparece (por ejemplo, «el punto central de la manzana»).
- [style, comprehension, zoom-out]

### 28. El historial de cambios está mezclado con el método vigente
- **Dónde:** `docs/index.html:1378,1380-1381,1408`; fechas entre paréntesis en `:1398,1405,1411,1422,1433`.
- **Qué está mal:** el lector no conoce la versión anterior, y las fechas parecen ser la fecha del dato.
- **Sugerencia:** describir solo la regla vigente y mover las fechas a una lista final, «Cambios de método».
- [style]

### 29. El método no está en el mismo lugar en todas las pestañas, y la pestaña Fuentes está desordenada
- **Dónde:** `docs/index.html:953,1001,1052,1236` («Notas de método») frente a `:1271,1298` («Cómo se calcula»); Clima (`:903-908`) no tiene método; Fuentes en `:1308-1320,1475-1552`.
- **Qué está mal:**
  - La primera tabla de fuentes no tiene título.
  - «Cómo se generan las frases» no sigue el orden de las pestañas y omite Vulnerabilidad y Agro.
  - «Cómo se valida» omite Clima, SISAP, Agro, Censo e Inversiones.
- **Sugerencia:**
  - Usar el mismo título final («Cómo se calcula») en todas las pestañas.
  - Ordenar las listas según la navegación.
  - Escribir «sin validación automática» donde corresponda.
- [structural]

### 30. Secretos, accesos y avisos de falla sin instrucciones
- **Dónde:** `imerg.yml:2-4,28`; `actualizacion_local.md:44`; `actualizar.yml:38`.
- **Qué está mal:**
  - No dice de quién es la cuenta Earthdata, cuándo vence el token ni cómo se renueva.
  - El permiso de push está «ya configurado en esta computadora».
  - El correo de falla de GitHub suele llegarle solo a quien editó el cron por última vez (hay que confirmarlo).
  - `dengue.yml` e `imerg.yml` no escriben un resumen de la causa.
- **Sugerencia:**
  - Agregar una sección «Primer día / Secretos y accesos»: clonar, acceso de colaborador, conexión desde Perú, token Earthdata (titular, vencimiento, renovación) y quién recibe los avisos.
- [readiness, comprehension]

## Severidad baja

### 31. El cron de dengue va en punto, contra lo que dice el propio proyecto
- **Dónde:** `.github/workflows/dengue.yml:8` (`"0 16 * * *"`); `actualizar.yml:8` explica que en punto GitHub se atrasa de 4 a 9 h.
- **Sugerencia:** usar `"23 16 * * *"`.
- [codebase, design]

### 32. Hay fuentes de clima duplicadas
- **Dónde:** `imerg.yml` e `imerg_piura.py` (184 líneas, más un secreto); TSM de Paita (OISST), Niño 1+2 y `paita_costera` del ENFEN.
- **Qué está mal:** IMERG necesita un workflow entero, un secreto y un commit diario, solo para una capa «de fondo» (`index.html:1618`).
- **Sugerencia:**
  - Evaluar si se borra IMERG, porque el radar de la UDEP y las estaciones ya cubren la lluvia.
  - Dejar un solo indicador del mar.
- [zoom-out]

### 33. El paso de monitoreo del workflow está sobreconstruido, y el ENFEN usa una «falla» como recordatorio
- **Dónde:** `actualizar.yml:69-72,85-126`.
- **Qué está mal:** un comunicado nuevo del ENFEN sale con la misma X roja que una caída del MEF.
- **Por qué importa:** cansa la atención y puede tapar fallas reales.
- **Sugerencia:**
  - Mostrar el ENFEN como «Por actualizar» sin que la corrida falle, o pasarlo a un workflow aparte.
  - Sacar los pasos de Senamhi de la CI mientras dure el bloqueo.
- [inventive, zoom-out]

### 34. Los «puntos» del ENFEN se seleccionan a mano, contra lo que promete la página
- **Dónde:** `docs/index.html:1476` («no hay conclusiones escritas a mano») frente a `:1526`; `actualizacion_local.md:138`.
- **Sugerencia:** rotularlos como «puntos citados del comunicado N.° X, seleccionados a mano el [fecha]», o usar citas textuales.
- [inventive]

### 35. Las escrituras no son atómicas
- **Dónde:** `scripts/comun.py:49-52,60`.
- **Qué está mal:** si el proceso se corta a la mitad, queda un JSON truncado en `docs/data`, y el script local lo sube. Si el truncado es `gasto_piura.json`, se cae la carga de toda la página (ver el hallazgo 36).
- **Sugerencia:** escribir en un `.tmp` y terminar con `os.replace()`.
- [design]

### 36. Toda la página depende de que cargue `gasto_piura.json`
- **Dónde:** `docs/index.html:5408-5413`.
- **Qué está mal:**
  - Si ese archivo falla, casi todas las pestañas muestran «No se pudieron cargar los datos».
  - Al lector se le indica correr `python3 -m http.server`.
- **Sugerencia:**
  - Iniciar las demás pestañas sin gasto.
  - Dar un mensaje para lectores en lenguaje llano.
- [design]

### 37. Hay helpers y archivos duplicados
- **Dónde:**
  - `rios_senamhi.py:34` y `temperatura_piura.py:37` redefinen `PERU`, que ya está en `comun.py:15`.
  - `mapa_distritos.py:22` usa `urlopen` sin reintentos en vez de `comun.abrir`.
  - `precios_mensual.py:5` copia `sisap_piura.json` a `docs/data/sisap_historial.json` solo para la infografía.
  - `camas_susalud.py` y `camas_serie.py` leen la misma fuente.
- **Sugerencia:**
  - Importar `PERU` de `comun` y usar `abrir`.
  - Publicar un solo historial del SISAP.
  - Unir los dos scripts de camas.
- [codebase, zoom-out]

### 38. Hay términos inconsistentes y errores de redacción
- **Dónde:**
  - «región» frente a «departamento» (`index.html:1022,1024,1499,1505-1506,1590`).
  - «Midagri» frente a «MIDAGRI».
  - «Ciudad» frente a «ciudad de Piura».
  - Jerga institucional: `:1228` «producción de hospitalización», `:1269` «dominio».
  - Errores: `:1401` «la en curso», `:1519-1520` «). salud», `:1444` «la UDEP sale a 33,8 m», `:1452` «viven en escalas distintas».
  - Dos h2 en el Resumen (`:897`, `:4732`).
- **Sugerencia:**
  - Usar «departamento» en todo el texto y definir una vez «24 departamentos y la Provincia Constitucional del Callao».
  - Usar una sola grafía para cada término.
  - Corregir los errores puntuales.
  - Quitar el h2 oculto.
- [style, structural]

---

## Qué no se revisó

- El CSS y el JS de `docs/index.html`, salvo la lógica de carga, de plazos y de fechas (hay otra auditoría para eso).
- El cuerpo completo de la mayoría de los scripts.
- `docs/infografia/`.
- No se ejecutó nada.

Dos datos se citan de memoria y hay que confirmarlos:
- quién recibe los correos de GitHub;
- cuándo vence el token de Earthdata.

La carrera de commits (hallazgo 7) se dedujo de la configuración, no de los registros de las corridas fallidas.

Los hallazgos 12-15 y 32 implican recortar contenido que pidió Germán, así que hay que conversarlos con él antes de borrar nada.

## Parte B. Página web (`docs/index.html`) frente a Modern Web Guidance

Guías consultadas: accessibility, html, performance, security, secure-external-subresources, tabs, responsive-table, form-factor-adaptation, visually-stable-font-fallbacks.

**Lo que ya está bien:** `lang="es"`; un solo `<h1>`; landmarks (`header`, `nav` con `aria-label`, `main`, `aside`); `:focus-visible` propio; modo oscuro con `color-scheme`; respeto a `prefers-reduced-motion`; fuentes propias con `font-display: swap` y `preload`; Leaflet desde CDN con versión fija, `integrity` y `crossorigin`; datos pesados del censo cargados solo al abrir su pestaña; función `esc()` usada en 174 interpolaciones; imagen del radar con `alt` descriptivo y `loading="lazy"`; avisos con `role="status"`/`aria-live`.

| # | Sev. | Dónde | Qué pasa | Sugerencia |
| --- | --- | --- | --- | --- |
| B1 | media | `index.html:5403-5410` | La carga inicial pide **29 JSON (2,1 MB sin comprimir)** más el HTML de 486 KB (152 KB comprimido), aunque el lector solo mire «Resumen». Incluye `dengue_historico.json` (489 KB) y otros que solo usan pestañas interiores. En un celular con datos móviles en Piura esto retrasa la primera cifra. | Cargar al arranque solo lo que usa el Resumen y pedir el resto al abrir cada pestaña, con el mismo patrón `x ||= cargar(...)` que ya usan censo, lluvia y sectores. |
| B2 | media | 25 `<table>`, 6 `<caption>`, 2 `scope` | La mayoría de las tablas no tiene `<caption>` ni `scope` en `<th>`. Un lector de pantalla no anuncia de qué es la tabla ni a qué columna pertenece cada cifra (WCAG 1.3.1). | `<caption>` en cada tabla (puede ir visualmente oculta si ya hay título) y `scope="col"`/`scope="row"` en los encabezados que genera el JS. |
| B3 | media | `index.html:2145`, `5058`, otras | Hay interpolaciones en `innerHTML` sin `esc()`: `${s.nombre}`, `${x.titulo}`. Los valores vienen de JSON propios, pero esos JSON se arman con textos de fuentes externas (Senamhi, Infobras, MEF). Si un nombre trae `<` o `&`, se rompe el HTML. En el peor caso, permite inyectar código. | Pasar por `esc()` todo texto que venga de datos. Revisar con `grep` las interpolaciones dentro de `innerHTML` que no lo usan. |
| B4 | media | todo el sitio | No hay `Content-Security-Policy`. GitHub Pages no permite cabeceras, pero sí `<meta http-equiv="Content-Security-Policy">`. Al incrustar la página en la web de la UDEP, conviene que no ejecute scripts de terceros inesperados. | `<meta>` CSP con `script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com` y `img-src` con OSM y el radar UDEP. Probarla primero en local. Hay que quitar los 2 manejadores en línea (`onclick=` en 1079 y `onerror=` en 5126) si después se quiere eliminar `'unsafe-inline'`. |
| B5 | baja | `index.html:5258` | `<select data-j>` («Cambiar estación») va dentro de `<label>`, así que tiene nombre accesible. Sin embargo, al cambiar la estación no se anuncia nada. | Revisar con lector de pantalla. Si el bloque del río cambia sin aviso, añadir `aria-live="polite"` a su contenedor. |
| B6 | baja | estructura de títulos | Un salto de `<h2>` a `<h4>` (el título 74 del documento). Los bloques de ríos usan `<h4>` generados en JS. | Revisar ese punto y usar `<h3>` si no hay un `<h3>` padre. |
| B7 | baja | `index.html:878` | Las pestañas son enlaces `<a>` dentro de `<nav>`, sin `role="tab"`. Está bien así (navegación por anclas). En celular hay que verificar que la barra se desplace horizontalmente y que la pestaña activa quede a la vista (estrategia «scrolling» de la guía *tabs*). | Solo verificar; no cambiar a ARIA tabs. |
| B8 | baja | `index.html:5126` | La `<img>` del radar no tiene `width`/`height`, lo que causa un salto de diseño (CLS) al cargar. | Poner `width` y `height` con la proporción real de la imagen. `height:auto` en CSS ya la vuelve flexible. |
| B9 | baja | fuentes | Con `font-display: swap` y sin `font-size-adjust`, el texto salta de tamaño al cambiar de la fuente del sistema a Montserrat o Nunito Sans. | `font-size-adjust: from-font` (o el valor de cada fuente) en `body`. |
| B10 | baja | CSS | Varias alturas de 10 a 22 px en elementos que podrían ser tocables (puntos del mapa, tramos). La guía pide un área táctil de al menos 24 px (44 px ideal). | Revisar cuáles son interactivos; ampliar el área con `padding` o un pseudo-elemento sin cambiar el dibujo. |
| B11 | baja | `<head>` | Sin `referrerpolicy="no-referrer"` en el CSS y el JS de cdnjs, ni en los mosaicos de OSM. | Añadirlo en `cargarLeaflet()`. Es una línea. |

No revisado: pruebas reales con lector de pantalla, Safari y contraste medido en modo oscuro.
