# Transferencia del Observatorio FEN Piura

Para: el equipo que continúa el proyecto (UBC). Escrito el 17/12/2026, al cierre de la ronda 16.

## 1. Qué es y en qué estado está

- **Qué es.** Una página estática que reúne, en un solo lugar, indicadores públicos para saber cómo está Piura frente al
  Fenómeno El Niño 2026-2027. Cubre clima, dengue y salud, gasto público, obras, precios, vulnerabilidad y agro. No genera
  datos: los recoge de fuentes públicas y cada cifra lleva su fuente y su fecha.
- **Quién lo dirige.** El Prof. Germán Vega (Facultad de Ciencias Económicas y Empresariales, UDEP). Es la parte económica y
  social del comité de comunicación de la UDEP sobre El Niño.
- **Dónde está.**
  - Página: https://nicolas-lozg0.github.io/observatorio-fen-piura/
  - Código: https://github.com/nicolas-lozg0/observatorio-fen-piura (repositorio **público**)
- **Estado al 17/12/2026.**
  - En línea, con 9 pestañas: Resumen, Clima, Dengue y salud, Gasto, Obras, Vulnerabilidad, Precios, Agro, y Fuentes y método.
  - 15 de las 17 fuentes están al día.
    - SISAP está vencido (dato al 23/11/2026): el portal del MIDAGRI responde «500 Internal Server Error». Último
      intento: 18/12/2026, 17:18.
    - Infobras no publica avances nuevos desde marzo de 2026.
  - Lleva el rótulo «Prototipo, no oficial». Más adelante se incrustará como bloque o `iframe` en https://www.udep.edu.pe/fen/
    (WordPress con Elementor; lo administra DIRCOM).

## 2. Mapa del repositorio

```
docs/                 la página: GitHub Pages publica esta carpeta tal cual
  index.html          toda la página (HTML, CSS y JS en un solo archivo, unas 6000 líneas)
  data/               los JSON y CSV livianos que lee la página (31 archivos; test_contrato.py los revisa)
  fuentes/            tipografías Montserrat y Nunito Sans (OFL)
  infografia/         infografía aparte
scripts/              descarga y procesamiento en Python, y pruebas test_*.py
  comun.py            funciones compartidas: descarga con reintentos, fechas, guardar() atómico que no reescribe si no cambió
data/                 tablas de trabajo que sí se versionan (historial del SISAP, nombres, controles del INEI)
  raw/                datos de origen descargados: NO se suben (ver §9)
  procesado/          bases de análisis (lluvia y censo por manzana): NO se suben
mantenimiento/        guías, inventario de fuentes, auditorías e informes de cada ronda (avance_tarea*.md)
.github/workflows/    actualizar.yml, dengue.yml e imerg.yml
notas/, privado/      notas de trabajo y borradores: solo en la computadora, ignorados por git
```

Todo lo que está en `docs/` se publica en la web. Por eso las notas para el equipo, incluida esta, van en `mantenimiento/`.

### De dónde sale cada dato

| Pestaña | Dato | Fuente | Script → `docs/data/` | Cómo se actualiza |
| --- | --- | --- | --- | --- |
| Clima | Estado de El Niño | ENFEN, comunicado oficial | `enfen_comunicado.json` (a mano) | A mano, cada comunicado (unos 15 días; el próximo, 30/12/2026). `enfen.py` avisa si hay uno nuevo |
| Clima | Temperatura del mar frente a Paita | NOAA OISST | `tsm_paita.py` | Actions |
| Clima | Niño 1+2 | NOAA CPC | `nino12_cpc.py` | Actions |
| Clima | Temperatura del aire | Open-Meteo | `temperatura_piura.py` | Actions |
| Clima | Lluvia satelital | NASA IMERG | `imerg_piura.py` | Actions (secreto `EARTHDATA_TOKEN`) |
| Clima | Lluvia de estaciones, nivel de ríos y avisos | Senamhi | `lluvia_senamhi.py`, `rios_senamhi.py` | Computadora en Perú, **a diario** (`actualizar_senamhi.sh` con launchd) |
| Dengue | Sala situacional semanal por distrito | DIRESA Piura (PDF) | `dengue_diresa.py` → `dengue_2026.json` | Actions (`dengue.yml`) |
| Dengue | Sala diaria por distrito | CDC-Minsa (aplicación Shiny desde el 13/12/2026) | `dengue_cdc.py` → `dengue_cdc.json` | Actions, con Playwright |
| Dengue | Histórico 2000-2024 | CDC-Minsa, datos abiertos | `dengue_historico.py` | A mano, una vez (el portal bloquea descargas automáticas) |
| Dengue | Vacunación | Minsa, tablero REUNIS (Tableau) | `vacunacion_dengue.py` lee `vacunacion_dengue.csv` | A mano, cada lunes (se copian 15 filas) |
| Salud | Camas, ocupación, establecimientos | SUSALUD, RENIPRESS | `camas_susalud.py`, `camas_serie.py`, `renipress.py` | Computadora en Perú, mensual (`actualizar_local.sh`) |
| Gasto | PIA, PIM, devengado, programa 0068 y emergencia | MEF, datos abiertos (CSV diario) | `gasto_mef.py`, `inversiones_mef.py`, `fen_mef.py` | Actions, 2 veces al día |
| Obras | Obras y paralizaciones | Contraloría, Infobras | `infobras.py` | Computadora en Perú, mensual |
| Precios | Precios mayoristas y minoristas | MIDAGRI, SISAP | `precios_sisap.py` | Exportación a mano, semanal, y luego el script |
| Precios | IPC, diésel y canasta estimada | INEI, Osinergmin | `ipc_inei.py`, `diesel_osinergmin.py`, `precios_mensual.py` | Actions |
| Vulnerabilidad | Carencias por manzana, sector y localidad | INEI, Censo 2025 (entrega del 13/11/2026) | `censo_inei.py`, `zonas_censales.py`, `sectores_puntos.py` | A mano, cuando cambie la fuente |
| Vulnerabilidad | Lluvia de los Niños 1983, 1998, 2017 y 2023 | CHIRPS (entrega de la UDEP y CHC) | `lluvia_manzanas.py`, `chirps_meses.py` | A mano, una vez |
| Vulnerabilidad | Terreno | Curvas de nivel CurvasPIU (UDEP) | `terreno_curvas.py` | A mano, una vez |
| Vulnerabilidad | Pobreza monetaria 2018 por distrito | INEI, Mapa de pobreza 2018 (microdatos) | `mapa_pobreza_2018.py` | Fijo (ver `analisis_mapa_pobreza_2018.md`) |
| Agro | Campañas agrícolas | MIDAGRI | `agro_midagri.py` | A mano, mensual |

El detalle de cada script (archivo que produce, frecuencia y prueba) está en `mantenimiento/scripts.md`. El inventario de fuentes está en
`mantenimiento/inventario.md`.

## 3. Instalación, paso a paso (probada el 17/12/2026)

Se probó en una copia nueva del repositorio en una Mac Intel con macOS 12 y Python 3.12. Las 7 pruebas de abajo y
`gasto_mef.py` corrieron bien.

```bash
git clone https://github.com/nicolas-lozg0/observatorio-fen-piura.git
cd observatorio-fen-piura
python3.12 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install --only-binary=:all: -r requirements.txt
```

- **Por qué `--only-binary=:all:`:** sin esa opción, en macOS 12 pip intenta compilar `cryptography` (lo pide `pdfplumber`) y
  falla. Con ella instala una versión ya compilada. En Windows o en una Mac más nueva no debería hacer falta.
- **Primera revisión** (no necesita internet):

  ```bash
  .venv/bin/python scripts/test_contrato.py    # «OK: 31 archivos»
  .venv/bin/python scripts/revisar_plazos.py   # qué fuente está vencida
  for t in dengue gasto_mef inversiones clima camas precios_sisap; do .venv/bin/python scripts/test_$t.py; done
  ```

- **Para ver la página en la computadora:** `cd docs && python3 -m http.server 8000`, luego abrir http://localhost:8000.
  Abrir `index.html` con doble clic no funciona, porque el navegador no deja leer los JSON.
- **Para los scripts de Vulnerabilidad y la prueba de la página:**
  - Instalar también `requirements-local.txt` (geopandas, h3, scipy, playwright…; es pesado).
  - `test_pagina.py` usa Brave o Chrome si están instalados. Si no, correr `python -m playwright install chromium`.
  - La prueba tarda unos 3 minutos.
- **Para el script diario del Senamhi y el mensual:** seguir `mantenimiento/actualizacion_local.md`. Ahí está cómo programar
  launchd en una Mac. En Windows, usar el Programador de tareas con los mismos comandos.

## 4. Cómo funciona la automatización

| Qué | Cuándo (hora de Perú) | Qué hace |
| --- | --- | --- |
| `actualizar.yml` | 9:17 y 13:07 | MEF (gasto, inversiones, emergencia), IPC, diésel y canasta, temperatura del mar, Niño 1+2, temperatura del aire, aviso de comunicado ENFEN; luego `test_contrato.py` y `revisar_plazos.py` |
| `dengue.yml` | 11:23 | Sala de la DIRESA y sala diaria del CDC |
| `imerg.yml` | 12:30 | Lluvia satelital IMERG |
| `actualizar_senamhi.sh` (launchd, en la Mac de Rodrigo) | 8:00 y 20:00 | Lluvia, nivel de ríos y avisos del Senamhi |
| `actualizar_local.sh` (a mano) | una vez al mes | Infobras, SUSALUD y RENIPRESS, y el SISAP si hay exportación nueva |

- **Orden y conflictos.** Los tres workflows corren de a uno (grupo `datos-main`) y suben a `main` con
  `scripts/guardar_y_subir.sh`. Si el dato no cambió, no hay commit.
- **Por qué hay una parte local.** Infobras, SUSALUD y Senamhi no responden a los servidores de GitHub, que están fuera del
  Perú. Desde una computadora en Perú responden en segundos.
- **El Senamhi publica solo las últimas 24 horas.** Si el script diario no corre, ese día se pierde. **Hoy corre en la Mac de
  Rodrigo: hay que pasarlo a una computadora del equipo** (ver §7).
- **Plazos («Dato no actualizado»).** Están en un solo lugar: `PLAZOS` en `docs/index.html`. Son días desde la fecha del dato:
  gasto, inversiones y FEN 3; lluvia, ríos e IMERG 2; CDC y TSM 4; vacunación 10; temperatura 12; DIRESA, Niño 1+2 y SISAP 14;
  ENFEN 20; obras 35; camas e IPC 45.
  - Al pasar el plazo, la página muestra el aviso en rojo.
  - El paso «Revisar plazos» hace fallar el workflow diario y GitHub manda un correo a quien editó el workflow por última vez.
  - Infobras es la excepción: se informa sin hacer fallar, porque la fuente no tiene avances nuevos.
- **Umbrales de las frases** (las frases y los títulos se generan con reglas; están en «Fuentes y método» de la página):
  - **Gasto:** «a ritmo» hasta 5 puntos por debajo del año transcurrido; «algo lento», de 5 a 15; «muy lento», más de 15.
  - **Dengue:** sube o baja si las últimas 4 semanas completas cambian más de ±10 % frente a las 4 anteriores. Las 2 últimas
    semanas son preliminares.
  - **Obras:** Piura «más» o «menos» que el país si la diferencia pasa de 1 punto. «Alto costo» si es al menos 1,5 veces el
    porcentaje del país. Alerta si el avance financiero y el físico difieren en 30 puntos o más.
  - **Precios:** «se separa de lo habitual» desde que la diferencia acumulada pasa de 2 puntos y no vuelve.
  - **Ríos:** solo un aviso naranja o rojo del Senamhi vuelve la línea una alerta.
- **Lo que se hace a mano:**
  - vacunación, cada lunes;
  - comunicado del ENFEN, unos cada 15 días;
  - exportación del SISAP, semanal;
  - `actualizar_local.sh`, mensual;
  - los scripts «a mano» de `scripts.md`, cuando la fuente cambie.

  Los pasos de los tres primeros están en `mantenimiento/actualizacion_local.md`.

### Renovar el token de NASA Earthdata

`imerg.yml` lee la lluvia satelital con el secreto `EARTHDATA_TOKEN`. Cuando el token vence, el workflow falla con «401» y
GitHub manda un correo; la página muestra «Dato no actualizado» a los 2 días.

1. **Dónde se genera:** entrar con la cuenta del equipo a https://urs.earthdata.nasa.gov → «Generate Token» (pestaña de
   tokens del perfil) → «Generate Token». La cuenta debe tener autorizada la aplicación de datos de GES DISC (lo pide la
   primera descarga).
2. **Cada cuánto vence:** según Earthdata, cada token dura 60 días. La misma página muestra la fecha de vencimiento de
   cada token: anótala en `actualizacion_local.md` («Secretos, accesos y avisos») y pon un recordatorio una semana antes.
3. **Dónde se cambia en GitHub:** en el repositorio, Settings → Secrets and variables → Actions → `EARTHDATA_TOKEN` →
   «Update secret», pegar el token nuevo y guardar.
4. **Probar:** Actions → «Lluvia por satélite (IMERG)» → «Run workflow», o `gh workflow run imerg.yml`. Debe terminar en
   verde y el paso «Descargar y sumar IMERG» debe decir «48 de 48 medias horas».

## 5. Reglas de diseño y de redacción

El detalle está en `mantenimiento/design-system.md`. Lo esencial:

- **Un solo acento** (azul `--acento`) para lo importante. **El rojo es solo para alertas** («Dato no actualizado», obras
  paralizadas, «Muy lento»).
- **Los colores, tamaños y espacios salen de los tokens de `:root`** en `index.html`. Un valor nuevo se agrega como token, no
  suelto. Tipografías: Montserrat (títulos y cifras) y Nunito Sans (texto), servidas desde `docs/fuentes/`.
- **Modo claro fijo** (se incrustará en la web de la UDEP). Respetar `prefers-reduced-motion`.
- **Botones de 44 px o más.** Nada debe desplazar la página de lado en un celular de 375 px.
- **Títulos que dicen el hallazgo**, generados con reglas fijas a partir de los datos. Si ninguna regla aplica, el título es la
  pregunta («¿Cómo está el dengue?»).
- **Cada cifra con fuente y fecha** en el pie. Cada cálculo con su «Cómo se calcula». Lo que es estimación propia se rotula
  así (la canasta estimada es la única).
- **Lenguaje simple.** Lo técnico va a «Cómo se calcula» o al glosario. Las frases del ENFEN tienen 20 palabras o menos (la
  prueba lo revisa).
- **Números en formato peruano:** «24.308», «27,2 %», fechas dd/mm/aaaa.
- **Vulnerabilidad:** sin índices ni ponderaciones; cada indicador va por separado. Se evitan palabras como «crítico» o
  «afectado» cuando no hay un criterio (la prueba lo revisa).
- **Datos viejos, rotulados como viejos** (por ejemplo, «Pobreza monetaria 2018, INEI (Censo 2017)»).
- **Idioma:** español en todo (página, código, comentarios y documentación). **No se inventan datos ni columnas:** lo que no
  se puede verificar queda como pendiente.

## 6. Decisiones de método y errores ya corregidos

**Decisiones**

- **Gasto en dos vistas:**
  - «Gastado en Piura»: lo que se gasta en Piura, lo ejecute quien lo ejecute.
  - «Por entidades con sede en Piura»: lo que esas entidades gastan, se gaste donde se gaste.

  El avance se compara con el año transcurrido (el calendario), no con el ritmo habitual de cada programa.
- **Obras:** Piura no incluye la obra de Petroperú en Talara (`APARTE` en `index.html`): no tiene relación con El Niño. El tiempo paralizada se cuenta
  desde la fecha de paralización; el campo «días paralizado» de Infobras no cuadra con ella.
- **Dengue:**
  - Se cuentan casos confirmados y probables.
  - Las 2 últimas semanas son preliminares: van punteadas y no entran en la tendencia.
  - El acumulado del año sale del CDC si tiene corte de este año; si no, de la DIRESA.
- **Vacunación:** la cobertura se topa en 100 %, como en el tablero del Minsa. Cuenta las dosis según el lugar donde se aplicó
  la vacuna.
- **Camas:** la ocupación es el promedio del mes (pacientes-día entre días-cama), no la de hoy.
- **Ríos:** se muestra el nivel en la regla y el aviso oficial del Senamhi. No se usa GloFAS: en la época seca daba caudales
  muy lejos de lo medido.
- **Vulnerabilidad:** cada carencia va por separado, sin índice. La lluvia por manzana es CHIRPS de diciembre a junio.
- **Pobreza 2018:** se recalculó con las 300 simulaciones del INEI y se validó contra los 74 intervalos publicados. No se
  estima la pobreza de 2025 (ver `analisis_mapa_pobreza_2018.md`).

**Errores ya corregidos** (para no repetirlos)

- **Aceite en el SISAP:** desde enero de 2026 la caja mayorista figura como «12 kg/lt» en vez de 10,8. Eso fabricaba una
  caída de −10 %. `precios_sisap.py` corrige la equivalencia.
- **Lluvia del Senamhi:** la ventana «7:00 a 7:00» estaba mal: la lluvia del día D aparece la noche de D.
- **MEF:** el CSV está en UTF-8, no en latin-1.
- **Salitral:** hay dos distritos con ese nombre, en Morropón (200406) y en Sullana (200608). La clave es siempre el ubigeo.
- **Censo:** la clave del terreno chocaba con la de «Sin refrigeradora» y borraba el dato. Las zonas censales no respondían
  al cursor.
- **Sala del CDC:** el 13/12/2026 pasó de PDF a una aplicación Shiny. `dengue_cdc.py` se reescribió con Playwright.
- **Sala de la DIRESA de la semana 48:** no trajo la tabla por provincias y la portada perdía la tarjeta del dengue. Ahora la
  página usa el total por distritos.
- **Sala de la DIRESA de la semana 46:** no trajo la tabla semanal. El Resumen muestra el acumulado y no inventa una semana.
- **En general:** cuando una fuente cambia de formato, el script debe fallar con un mensaje claro, no publicar un dato a
  medias. Los scripts validan totales; por ejemplo, la suma de los distritos debe dar el total del departamento.

## 7. Pendientes, en orden de prioridad

1. **Token de NASA Earthdata (resuelto el 18/12/2026, vuelve a vencer).** Se renovó el secreto y `imerg.yml` volvió a
   funcionar. El próximo vencimiento hay que anotarlo y renovarlo antes (ver «Renovar el token de NASA Earthdata» en §4).
2. **Pasar el script diario del Senamhi a una computadora del equipo.** Hoy corre en la Mac de Rodrigo (launchd, 8:00 y 20:00).
   Si no corre, se pierden los datos de ríos de ese día. Instrucciones en `actualizacion_local.md`.
3. **Exportar el SISAP** (vencido desde el 23/11/2026; el portal da «500» desde el 17/12, último intento el 18/12/2026 a
   las 17:18). Cómo reintentarlo:
   - abrir https://sistemas.midagri.gob.pe/sisap/portal2/ciudades/ en el navegador (o
     `curl -s -o /dev/null -w '%{http_code}' https://sistemas.midagri.gob.pe/sisap/portal2/ciudades/`: «200» es que volvió;
     ojo, por `http://` da 200 aunque esté caído, porque solo redirige a `https://`);
   - si carga, exportar como dice «Precios de alimentos del SISAP» en `actualizacion_local.md` (pasos 1 a 6, unos 3
     minutos) y correr `test_precios_sisap.py` y `precios_sisap.py`;
   - revisar que la pestaña Precios y la tarjeta de precios del Resumen muestren la fecha nueva, y subir.
   Si sigue caído más de un mes, preguntar a la mesa de ayuda del MIDAGRI; no usar las llamadas internas de la página.
4. **Estadística agrícola del MIDAGRI (prioritario).** El MIDAGRI respondió el 17/12/2026 (expediente 2026-0034722) con
   un Excel en Google Drive: superficie sembrada **mensual por distrito**, por campaña de 2020-2021 a 2026-2027 (hasta
   octubre de 2026), y producción, cosecha, precio en chacra y rendimiento mensuales de 2021 a 2026. No trae superficie
   perdida. El enlace está en el memorando de la respuesta. Bajarlo a `data/raw/` (no se versiona), compararlo con la
   pestaña Agro y decidir si la reemplaza o complementa.
5. **Tareas a mano al día:**
   - vacunación, cada lunes;
   - ENFEN, próximo comunicado el 30/12/2026, y leer su Informe Técnico N.° 22 para el dato de Paita;
   - `actualizar_local.sh`, a inicios de enero.
6. **Revisar la próxima sala de la DIRESA.** Si sigue sin la tabla por provincias, ajustar `dengue_diresa.py` para leer el
   nuevo formato. La página ya lo tolera.
7. **Accesos:** dar acceso al repositorio (ver §8) y anotar en `actualizacion_local.md` quién recibe los correos de falla.
8. **Pendientes que debe decidir Germán** (auditoría del 10/12/2026, `mantenimiento/auditoria_2026-12-10.md`):
   - canasta estimada en la portada;
   - recorte de alcance y Vulnerabilidad como pestaña aparte;
   - scripts de tesis;
   - IMERG y fuentes del mar duplicadas.
9. **Mejoras conocidas:**
   - carga inicial (4 archivos pesados en la portada);
   - referencia histórica de 1997-98 y 2017 en la tarjeta de El Niño (falta fuente verificada);
   - revisar los nombres de zonas dudosos (`privado/revision_nombres_zonas.md`);
   - Safari y modo oscuro sin revisar.
10. **Integración con https://www.udep.edu.pe/fen/:** coordinar con DIRCOM un bloque HTML o `iframe`. La página ya admite
    enlaces por pestaña (`#dengue`, `#gasto`…).
11. **Censo 2025 por manzana de toda la región:** se pidió al INEI. Si llega, ampliar Vulnerabilidad más allá de las 26
    localidades.

## 8. Accesos en GitHub

El repositorio está en la cuenta personal de Rodrigo (`nicolas-lozg0`) y solo él tiene escritura. Hay dos opciones:

| | Agregar colaboradoras | Transferir a una organización de la UDEP |
| --- | --- | --- |
| Cómo | Settings → Collaborators → Add people (con su usuario de GitHub) | Crear o pedir una organización de GitHub de la UDEP; Settings → Transfer |
| Ventajas | Inmediato; nada cambia (dirección, Actions, secreto, Pages) | El proyecto deja de depender de una cuenta personal; varios administradores; queda en la UDEP |
| Desventajas | Sigue en una cuenta personal: si Rodrigo la cierra, se pierde; él sigue siendo el único dueño | La dirección pasa a `<organización>.github.io/observatorio-fen-piura/` (GitHub redirige el repositorio, pero **no** la página); hay que revisar Pages y el secreto después |

**Recomendación:** primero agregar como colaboradoras a las asistentes de investigación que continúan el proyecto, ya, para no frenar la actualización. Cuando
exista una organización de la UDEP (o DIRCOM la indique), transferir antes de incrustar la página en la web oficial, para que
la dirección final no cambie después. Los permisos los cambia Rodrigo; este documento no cambió ninguno.

**Secretos de Actions:** solo hay uno, `EARTHDATA_TOKEN`. Al transferir no se pierde, pero conviene reemplazarlo por un token
de una cuenta del equipo (ver «Renovar el token de NASA Earthdata» en §4). No hay otras claves: los demás datos son públicos.

## 9. Datos que no están en el repositorio

`data/raw/` (1,9 GB), `data/procesado/` (41 MB), `notas/` (42 MB) y `privado/` (81 MB) están ignorados por git: son grandes o
son borradores. La mayoría se puede volver a descargar. Lo que no se puede volver a descargar va al Drive.

### Para subir al Drive compartido (no se puede volver a descargar)

| Archivo (ruta en la computadora de Rodrigo) | Tamaño | Qué es | Lo usa |
| --- | ---: | --- | --- |
| `FEC2026-RA/CPV 2025 - Pob viv hogar - Mz Agrupadas - Piura.zip` | 20 MB | Entrega del INEI (13/11/2026): tabulados del Censo 2025 por manzana | `censo_inei.py` (se descomprime en `data/raw/inei_censo2025/tabulados/`) |
| `FEC2026-RA/Información cartográfica distrital y de manzanas CPV 2025.zip` | 114 MB | Entrega del INEI: cartografía de manzanas | `censo_inei.py` (en `data/raw/inei_censo2025/cartografia/`) |
| `data/raw/chirps/CHIRPS_Piura_1983_1998_2017_2023/` | 0,2 MB | Entrega de la UDEP (18/11/2026): lluvia CHIRPS recortada | `lluvia_manzanas.py` |
| `data/raw/topografia/CurvasPIU.zip` | 41 MB | Entrega de la UDEP: curvas de nivel de Piura y Castilla (el `.gpkg` sale de este zip) | `terreno_curvas.py` |
| `data/raw/sisap/` | 6,9 MB | Exportaciones semanales del SISAP hechas a mano (el historial ya resumido está en `data/`) | `precios_sisap.py` |
| `privado/vacunacion/` | 0,1 MB | Capturas del tablero REUNIS de cada corte (respaldo de las cifras copiadas a mano) | Control |

Las entregas del INEI se rigen por sus condiciones de uso: el Drive debe quedar restringido al equipo.

### Se pueden volver a descargar (no van al Drive)

| Carpeta en `data/raw/` | Tamaño | Cómo se obtiene |
| --- | ---: | --- |
| `mapa_pobreza_2018/` | 585 MB | INEI, microdatos, código 676, módulos 1487, 1488 y 1489 (URL en `analisis_mapa_pobreza_2018.md`) |
| `enaho2025/` | 255 MB | INEI, microdatos ENAHO 2025 |
| `datos_abiertos_vigilancia_dengue_2000_2025_0.csv` | 112 MB | datosabiertos.gob.pe, «Vigilancia epidemiológica de dengue»; descarga en el navegador (bloquea scripts) |
| `agro/` | 81 MB | MIDAGRI, «Nueva dinámica» de campañas (ver `agro_midagri.py`) |
| `hand/` | 69 MB | `hand_manzanas.py` lo vuelve a descargar (GLO-30 HAND en AWS) |
| `lluvias/` | 26 MB | Gráficos del equipo y referencias en PDF: no los usa ningún script |
| `teselas/`, `osm/` | 14 MB | OpenStreetMap y Nominatim, con los scripts de Vulnerabilidad |
| `osinergmin/`, `inei_ipc/`, `inei_pobreza/` | 10 MB | Los scripts de Actions los vuelven a bajar |
| `chirps/v3_global/` | 0,2 MB | `chirps_meses.py` |
| `data/procesado/` | 41 MB | Se regenera con `lluvia_manzanas.py`, `hand_manzanas.py` y `censo_inei.py` |

### No se comparte sin revisión

En `privado/` hay borradores de correos y solicitudes (`solicitud_contraloria.md`, `mensaje_susalud.md`, `correo_*.md`),
el paquete para Germán (`para_german/`) y capturas de cada ronda. Rodrigo decide qué pasa al equipo. Las reglas para manejar
información personal y sensible están en `FEC2026-RA/TRANSFERENCIA_GENERAL.md`.

## 10. Créditos

El portal fue desarrollado por Rodrigo Lozano como asistente de investigación del Prof. Germán Vega (Facultad de Ciencias
Económicas y Empresariales, Universidad de Piura).
