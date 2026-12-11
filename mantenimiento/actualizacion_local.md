# Actualización desde una computadora: Senamhi (diaria) y Infobras, SUSALUD y SISAP (mensual)

Algunas fuentes no se pueden actualizar desde GitHub y hay que hacerlo desde una computadora en Perú. Hay dos scripts:

| Script | Fuentes | Cada cuánto | Tarda |
| --- | --- | --- | --- |
| `scripts/actualizar_senamhi.sh` | Lluvia y nivel de los ríos (Senamhi) | **Todos los días** (programado con launchd, ver abajo) | menos de 1 minuto |
| `scripts/actualizar_local.sh` | Infobras, SUSALUD (camas del mes, serie de 24 meses, RENIPRESS) y precios del SISAP | **Una vez al mes**, y cada semana después de exportar el SISAP | unos 10 minutos |

## Por qué no van en la actualización automática

- **Infobras, SUSALUD y Senamhi no responden a los servidores de GitHub.** Infobras y SUSALUD fallaron con tiempo agotado en todas las ejecuciones desde el 30/10/2026; Senamhi, desde el 17/11/2026 (error 110). Desde una computadora en Perú responden en segundos.
- **Probable causa:** que bloqueen conexiones desde el extranjero o desde centros de datos. No está confirmado con las instituciones.
- **SISAP** no tiene descarga automática: se exporta a mano (ver abajo).
- **Lo demás es automático**, con tres workflows de GitHub Actions:

| Workflow | Horario (hora de Perú) | Fuentes |
| --- | --- | --- |
| `actualizar.yml` | 9:17 y 13:07 | gasto, inversiones y emergencia FEN (MEF), IPC (INEI), diésel (Osinergmin) y canasta estimada, temperatura del mar (NOAA), Niño 1+2, temperatura del aire (Open-Meteo), aviso de comunicado del ENFEN; revisa los archivos y los plazos |
| `dengue.yml` | 11:23 | sala situacional de dengue (DIRESA Piura) |
| `imerg.yml` | 12:30 | lluvia por satélite (NASA IMERG) |

Los tres corren de a uno (grupo `datos-main`) y suben con `scripts/guardar_y_subir.sh`.

## Plazos y avisos

La página muestra «Dato no actualizado» cuando pasan **más de N días** desde la fecha del dato. Los plazos están en un solo lugar, `PLAZOS` en `docs/index.html`, y la tabla de la pestaña Fuentes los muestra. El paso «Revisar plazos» del workflow diario (`scripts/revisar_plazos.py`) usa los mismos y falla si alguna fuente se venció, también las que se actualizan a mano: así GitHub manda un correo.

- **Ríos:** el Senamhi publica solo las **últimas 24 horas**. Lo que no se lee en el día se pierde (se perdió del 17 al 29/11/2026). Por eso el script diario.
- **Infobras:** el archivo de datos abiertos no trae avances desde marzo de 2026. La página mide su vigencia por el último mes con avance, así que muestra el aviso; `revisar_plazos.py` lo informa como «sin avances nuevos en la fuente» sin hacer fallar la ejecución.

## Preparar la computadora (una sola vez)

Desde la carpeta del proyecto (`cd observatorio-fen-piura`), crea un entorno con Python 3.12, la misma versión que GitHub Actions:

```
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt -r requirements-local.txt
```

Los scripts usan `$PYTHON` si está definido: `PYTHON=.venv/bin/python scripts/actualizar_local.sh`. Sin él, usan el `python3` del PATH. En la computadora actual el entorno que funciona es Anaconda (`PYTHON=/opt/anaconda3/bin/python3`).

Necesitas permiso para hacer `git push` al repositorio (acceso de colaborador en GitHub y credenciales guardadas en la computadora).

## Uso

```
scripts/actualizar_senamhi.sh              # diario
scripts/actualizar_local.sh                # mensual
scripts/actualizar_local.sh --sin-push     # para probar: hace el commit pero no lo sube
```

### Programar el script diario con launchd (macOS)

`mantenimiento/pe.udep.observatorio.senamhi.plist` corre `actualizar_senamhi.sh` a las 8:00 y a las 20:00 (dos lecturas de una ventana de 24 h dejan menos huecos). Para instalarlo:

```
sed "s#RUTA_DEL_PROYECTO#$PWD#g" mantenimiento/pe.udep.observatorio.senamhi.plist > ~/Library/LaunchAgents/pe.udep.observatorio.senamhi.plist
launchctl load ~/Library/LaunchAgents/pe.udep.observatorio.senamhi.plist
```

Corre solo si la computadora está encendida y con sesión abierta; si estaba dormida, launchd lo corre al despertar. El registro queda en `/tmp/observatorio-senamhi.log`. Para quitarlo: `launchctl unload` con la misma ruta y borrar el archivo.

## Qué hace `actualizar_local.sh`, paso a paso

1. Comprueba que estés en `main` y que no haya cambios a medias en sus archivos de datos.
2. Trae la última versión (`git pull --rebase`); tus cambios en otros archivos se guardan y se reponen solos.
3. Corre, en orden: `infobras.py`; `test_camas.py` y `camas_susalud.py`; `camas_serie.py`; `renipress.py`; `test_precios_sisap.py` y `precios_sisap.py` (que rehace también precios mensuales y canasta). Si uno falla, los demás igual corren y se conservan sus datos anteriores.
4. Hace un commit **solo** con sus archivos (lista `ARCHIVOS` del script: Infobras, camas, RENIPRESS, SISAP, precios mensuales, canasta e historial), con el mensaje «Actualiza datos locales AAAA-MM-DD». Si los datos no cambiaron, no hay commit (los scripts no reescriben un archivo igual).
5. Sube con `scripts/guardar_y_subir.sh` (trae lo nuevo, hasta 3 intentos). GitHub Pages publica en 1 o 2 minutos.
6. Termina con «Listo.» o con «ATENCIÓN: fallaron: …».

## Si algo falla

| Mensaje | Qué hacer |
| --- | --- |
| `Estás en la rama …` | `git checkout main` y volver a correrlo. |
| `Hay cambios sin guardar en los datos…` | Revisar con `git status`. Si son datos de una prueba que no quieres: `git restore docs/data data/sisap_piura.json`. |
| `No se pudo hacer git pull` | Revisar la conexión o el conflicto con `git status`. |
| Tiempo agotado en Infobras, SUSALUD o Senamhi | El sitio está caído o lento; probar más tarde. Los datos anteriores se mantienen. |
| `La página de SUSALUD respondió, pero no tiene enlaces a CSV` | SUSALUD cambió su página: revisar `scripts/camas_susalud.py`. |
| `No se pudo subir tras 3 intentos` | El commit quedó en la computadora: `git pull --rebase && git push`. |

## Secretos, accesos y avisos

- **Acceso de escritura al repositorio:** colaboradores de GitHub. **Pendiente:** anotar aquí quiénes son y quién es el responsable de respaldo.
- **`EARTHDATA_TOKEN`** (secreto del repositorio, lo usa `imerg.yml`): token de NASA Earthdata (https://urs.earthdata.nasa.gov). Se renueva en «Generate Token» y se pega en Settings → Secrets and variables → Actions. **Pendiente:** anotar titular de la cuenta y fecha de vencimiento del token.
- **Correos de falla:** GitHub avisa de un workflow programado fallido a quien lo editó por última vez. **Pendiente:** confirmar quién los recibe; cualquier colaborador puede ver las fallas en la pestaña Actions.

## Antes de subir cambios a la página

Si cambias `docs/index.html` (por ejemplo, en el rediseño), corre la prueba de la página antes de hacer push:

```
python3 scripts/test_pagina.py
```

- **Qué revisa:**
  - todas las pestañas a 1280 y 375 px, cada una en su dirección `#pestaña`;
  - que la página no se desplace de lado;
  - que ninguna tabla larga se vea sin abrir "Ver detalle";
  - que no haya errores en la consola;
  - que el enlace antiguo `#alertas` lleve a Obras;
  - que el año de la pestaña Dengue sea el de la sala;
  - que los rótulos del gráfico semanal de dengue no se encimen;
  - que las pestañas midan al menos 44 px de alto, y que estén "Actualizado al", el botón de compartir y los enlaces "Siguiente";
  - que el aviso "Dato no actualizado" aparezca con una fecha simulada 60 días después.
- **Resultado:** termina con `OK` o con la lista de lo que falló. Tarda unos 25 segundos.
- **Requisito, una sola vez:** `pip3 install playwright`. No hace falta `playwright install`: en macOS 12 Playwright no trae navegador, y la prueba usa Brave o Chrome si están instalados. Con otro navegador basado en Chromium: `NAVEGADOR=/ruta/al/ejecutable python3 scripts/test_pagina.py`.
- **Dónde corre:** solo en tu computadora; no va en el workflow.

## Precios de alimentos del SISAP (a mano, cada semana)

El SISAP del Midagri no tiene descarga automática documentada, así que la tabla se exporta a mano. En la revisión del 30/11/2026 no se encontró una API pública ni un conjunto en datosabiertos.gob.pe con los precios por ciudad. El portal SIEA del Midagri (siea.midagri.gob.pe/portal/precios) cubre solo Lima. La tabla del SISAP se arma con llamadas internas de la página, que no están documentadas, y por regla del proyecto no se usan.

**Cada cuánto:** una vez por semana, de preferencia el lunes, porque el SISAP de Piura registra 2 o 3 fechas por semana. La página avisa «Dato no actualizado» si pasan más de 14 días. Para el gráfico mensual basta con que cada mes tenga al menos 2 fechas, pero la infografía de la quincena necesita los datos de la semana.

Son unos 3 minutos:

1. Entra a http://sistemas.midagri.gob.pe/sisap/portal2/ciudades/ y elige la región **Piura**.
2. Pestaña **Intervalo de tiempo**: «Desde» el 1 de enero del año en curso, «Hasta» hoy.
3. Marca **todos los productos** de la lista y, en «Variables», **May. Precio Promedio** y **Min. Precio Promedio** (con
   Ctrl o Cmd).
4. **Consultar** y, cuando aparezca la tabla, **Herramientas → Exportar a Excel**.
5. Guarda el archivo en `data/raw/sisap/` (reemplaza el del año en curso, por ejemplo `piura_2026.xls`).
6. Corre `scripts/actualizar_local.sh`, o solo `python3 scripts/precios_sisap.py` para probar.

El script suma los precios nuevos al historial `data/sisap_piura.json`, que sí se sube a GitHub, y recalcula
`docs/data/precios_sisap.json`.

- **Si una consulta larga vuelve vacía:** pasó con todo 2023. El script se detiene con un aviso; exporta por trimestres.
- **Si el SISAP cambia el nombre de un producto:** ese alimento queda «sin dato». Hay que actualizar la lista `PRODUCTOS`
  en `scripts/precios_sisap.py`, y su artículo en `ARTICULO` (el script se detiene si falta).
- **Si el SISAP cambia la unidad de un producto** (por ejemplo, la caja de aceite pasó de «10.8» a «12 kg./lt.» en enero de
  2026 con el mismo precio): el precio por kg salta sin razón. Se corrige en `EQUIVALENCIA` (`scripts/precios_sisap.py`). Para
  revisarlo, busca en el .xls el atributo `rel` del producto: trae la unidad y su equivalencia.
- **Precios atípicos:** el script quita solo los que son más de 3 veces mayores o menores que la mediana de ±15 días.

### Comparar con Lima (cuando haga falta, no cada semana)

Para contrastar un producto de Piura con Lima (por ejemplo, el plátano seda congo, pendiente desde el 30/11/2026):

1. En la misma página del SISAP, elige la región **Lima** y el mercado **Gran Mercado Mayorista de Lima**.
2. «Desde» el 1 de diciembre de 2023, «Hasta» hoy. Si la consulta vuelve vacía, exporta por años.
3. Marca solo el producto (por ejemplo, «Platano seda») y **May. Precio Promedio**. Luego **Consultar → Herramientas → Exportar a Excel**.
4. Guárdalo **fuera** de `data/raw/sisap/` (por ejemplo, `data/raw/sisap_lima/`), porque el script lee todo lo que hay en esa carpeta como si fuera Piura.

## Vacunación contra el dengue (a mano, cada lunes)

El Minsa publica la vacunación por distrito solo en un tablero, sin descarga de datos. La página avisa si pasan más de 10 días
desde la fecha de corte.

1. Abrir https://www.minsa.gob.pe/reunis/?op=2&niv=9&tbl=6 en una pantalla ancha o con el zoom del navegador al 67 %, para que
   se vea entera la «Fecha de corte» de arriba a la derecha.
2. Pulsar «Ver avance regional» y abrir la DIRESA Piura. Copiar los 15 distritos priorizados: meta, vacunados y cobertura de la
   1.ª y de la 2.ª dosis.
3. Reemplazar las filas de `docs/data/vacunacion_dengue.csv`: la misma fecha de corte en todas las filas, la fecha de captura
   (hoy) y las coberturas tal como las muestra el tablero (`cob_1`, `cob_2`, con punto decimal). Si aparece un distrito nuevo,
   agregar su fila.
4. Guardar como respaldo una captura de pantalla y el PDF del botón «Download» del tablero en `privado/vacunacion/`
   (no se suben al repositorio).
5. Correr `python3 scripts/vacunacion_dengue.py`. Si una cobertura no cuadra con dosis / meta, el script dice en qué línea:
   corregir la copia y volver a correrlo.
6. Commit y push de `docs/data/vacunacion_dengue.csv` y `docs/data/vacunacion_dengue.json`.

## Comunicado del ENFEN (a mano, cada 15 días aproximadamente)

La tarjeta del ENFEN en la pestaña Clima sale de `docs/data/enfen_comunicado.json`, que se llena a mano con cada comunicado oficial. Si el ENFEN publica uno nuevo, el resumen del workflow diario lo marca como «por actualizar» (sin poner la ejecución en rojo); la página avisa «Dato no actualizado» si pasan más de 20 días.

1. Abre el comunicado (PDF) desde https://enfen.imarpe.gob.pe/comunicados/ y el Informe Técnico del mismo número.
2. Edita `docs/data/enfen_comunicado.json`:

   | Campo | Qué poner | Ejemplo (N.° 20-2026) |
   | --- | --- | --- |
   | `numero` | Número y año del comunicado | `"20-2026"` |
   | `fecha_corte` | Fecha del comunicado (aaaa-mm-dd) | `"2026-11-13"` |
   | `estado` | Estado del sistema de alerta, tal como lo dice el encabezado | `"Alerta de El Niño costero"` |
   | `magnitud` | Magnitud prevista del evento costero | `"Extraordinaria"` |
   | `horizonte` | Hasta cuándo se espera | `"Hasta febrero de 2027; se debilitaría hasta julio de 2027"` |
   | `puntos` | 2 o 3 puntos clave para Piura, de 20 palabras como máximo cada uno, con palabras del comunicado | lluvias, caudales del río Piura, temperatura del aire |
   | `url_pdf` | Enlace al PDF, sin el parámetro `&refresh=…` | `…/comunicado-oficial-enfen-n-20-2026/?wpdmdl=2218` |
   | `proximo` | Fecha del próximo comunicado, si el texto la dice (al final) | `"2026-11-30"` |
   | `paita_costera` | Anomalía de la TSM en la estación costera de Paita (IMARPE), con su periodo, tomada del Informe Técnico (sección de estaciones costeras) | `8.6`, «del 1 al 9 de noviembre de 2026» |
   | `actualizado_a_mano` | Fecha en que editaste el archivo | `"2026-11-16"` |

3. Corre `python3 scripts/test_clima.py` (revisa que estén todos los campos y que los puntos no pasen de 20 palabras) y `python3 scripts/enfen.py` (debe decir que el JSON tiene el último comunicado).
4. Haz commit y push.

## Otra opción a futuro

Si el profesor prefiere no depender de una computadora, se puede instalar un *self-hosted runner* de GitHub en una máquina en Perú (por ejemplo, un servidor de la UDEP). El workflow correría ahí y estas fuentes volverían a ser automáticas. Requiere una máquina encendida siempre y la autorización de DIRCOM o de TI.
