# Fuentes de salud: dengue, camas y vacunación (ronda 15)

Revisión del 11/12/2026. Solo se leyeron páginas públicas, PDF y CSV con URL directa, y tableros mirados a mano en el navegador. No se usó ningún endpoint interno (ni Tableau vizql, ni Power BI, ni el websocket de Shiny). Calendario: la SE 47 va del 22 al 28/11, la SE 48 del 29/11 al 05/12 y la SE 49 del 06 al 12/12.

Situación actual del observatorio (docs/data): dengue según la DIRESA, SE 47 con corte al 02/12 (22 795 casos C+P, 94 graves, 30 fallecidos; solo 20 distritos con nombre más una fila de importados); histórico de datos abiertos con corte al 22/10; camas de SUSALUD D1 de octubre; vacunación sin dato.

## 1. Tabla por fuente

| Fuente | Qué trae | Nivel | Frecuencia | Rezago medido (últimas publicaciones) | Formato | URL estable | ¿Descarga automática sin endpoints internos? | ¿Mismas definiciones que la DIRESA? | Veredicto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **CDC-Minsa, sala diaria de dengue** | Casos acumulados del año (confirmados y probables), incidencia, fallecidos, casos por forma clínica (sin signos de alarma, con signos de alarma, grave); casos y fallecidos por semana | **Distrito**: hoy 59 distritos de Piura (60 al 01/12). Las semanas vienen solo por departamento | Diaria, de lunes a viernes | **Mismo día.** Corte 01/12 08:00, visible en Wayback el 02/12 a las 06:22 (hora de Perú). Corte 04/12, visible el 05/12. Corte 07/12, visible el 07/12 a las 22:39. Corte 10/12 08:00, archivo con Last-Modified del 10/12 a las 12:08 (hora de Perú) | HTML estático de 19,8 MB con tablas *reactable* en `<script type="application/json">` | https://app7.dge.gob.pe/maps2/sala_diaria_dengue.html | **Sí, probado.** Un script de unas 30 líneas (`re` + `json`) baja la página y saca de las tablas "por distrito" y "por distrito y forma clínica" los **59 distritos**: casos, incidencia, fallecidos, graves, con signos y sin signos de alarma. También saca la fila de departamento (confirmados, probables, fallecidos "relacionados" y "en investigación") y las tablas por semana. La fecha de corte está en el texto ("Acumulado al 10-12-2026, Hora de corte: 08:00"). Comprobación: los 59 distritos suman 24 751, igual al total del departamento | Casos: **sí** ("Los casos corresponden a confirmados y probables"); la diferencia con la DIRESA es de 1 % (ver sección 2). Graves: sí (por provincia coinciden casi uno a uno). **Fallecidos: no**, porque el CDC cuenta "relacionados a dengue" más "en investigación". **Semana: no del todo**, porque la serie semanal del CDC se reacomoda mucho entre cortes | **Incorporar como fuente principal de casos, graves e incidencia por distrito.** Da datos 8 días más recientes (10/12 contra 02/12), trae los 59 distritos en vez de 20 y es oficial y automatizable. Los fallecidos y la serie semanal deben seguir saliendo de la DIRESA, o mostrarse con su propia definición |
| CDC-Minsa, sala semanal de dengue (PDF) | p. 23: los 9 distritos de Piura con más casos más "demás distritos", con incidencia, casos de la SE, defunciones, letalidad y serotipos (2026: DENV-2 y DENV-3). p. 24: curso de vida por forma clínica | Departamento y 9 distritos | Semanal, con huecos | **De 9 a 13 días.** SE 43 (cierra el 31/10): 09/11. SE 44 (07/11): 18/11. SE 45: no existe (302 a la portada). SE 46 (21/11): 30/11. SE 47 (28/11): 11/12 a las 09:01 (fecha de creación del PDF y Last-Modified). SE 48 y 49: no existen | PDF de 12 MB, impreso desde PowerPoint, con marca de agua "MINSA/CDC" en el texto | https://www.dge.gob.pe/portal/docs/vigilancia/sala/2026/SE{nn}/dengue.pdf | Sí: URL directa y texto legible tras quitar la marca de agua. Pero hay semanas que no se publican | Sí: C+P, 94 graves en la SE 47, igual que la DIRESA. Fallecidos 23 contra 30 | **Solo respaldo.** Sale después de la DIRESA y de la sala diaria y trae menos distritos. Lo único que aporta son los serotipos |
| CDC-Minsa, sala de metaxénicas (Shiny) | Tablero de dengue y otras metaxénicas, con 15 botones "Descargar" (tablas tbl04 a tbl08, en las pestañas "ten" y "dir") | No verificado (tiene filtros por DIRESA) | No verificada | No verificado | Aplicación Shiny | **No.** Los botones son `shiny-download-link` y nacen desactivados (`aria-disabled="true"`). Solo funcionan dentro de una sesión Shiny, que va por websocket. A mano en el navegador sí serían una descarga oficial | No verificado | **Descartar para la automatización.** Lo que ofrece ya está en la sala diaria |
| CDC-Minsa, datos abiertos "Vigilancia epidemiológica de dengue" | Un registro por caso, por distrito de **lugar probable de infección**, con semana de inicio de síntomas, C/P/S, edad y sexo | Distrito y localidad | Semanal según el texto; en la práctica, irregular | **Sin novedades después del corte del 22/10.** La página dice "Fecha modificada 2026-10-21"; el CSV `datos_abiertos_vigilancia_dengue_2000_2025_0.csv` tiene Last-Modified del 22/10/2026 a las 15:14 GMT y pesa 117 866 478 bytes | CSV | https://www.datosabiertos.gob.pe/dataset/vigilancia-epidemiol%C3%B3gica-de-dengue | Con reservas: el portal bloquea con 418 a los clientes que no son navegadores (solo se leyó la cabecera, con un User-Agent de navegador) | El distrito es el de infección probable, no el de residencia | **Mantener como histórico**, sin cambios |
| **Nueva: GORE Piura, datos abiertos "Casos de dengue en la región Piura"** (autor: DIRESA Piura, UF Epidemiología) | Un registro por caso: distrito y ubigeo, localidad, **establecimiento que notifica**, edad, sexo, fechas de inicio de síntomas, de notificación y de ingreso, semana de notificación. **No trae** tipo de diagnóstico (C/P) ni forma clínica | Distrito, localidad y establecimiento | Dice "mensual" | **5 meses de atraso.** FECHA_CORTE = 20260702; Last-Modified del CSV: 02/07/2026; ficha modificada el 15/09/2026 | CSV de 5,9 MB más diccionario xlsx | https://www.datosabiertos.gob.pe/sites/default/files/dataset_dengue_actualizado.csv (ficha: https://www.datosabiertos.gob.pe/dataset/casos-de-dengue-en-la-regi%C3%B3n-piura-gobierno-regional-piura) | URL directa, pero en el mismo portal que bloquea con 418 | Sin C/P no se puede comparar | **Solo respaldo.** Hoy está muy desactualizado. Conviene pedir a la DIRESA que lo actualice cada semana: sería la mejor fuente por establecimiento |
| DIRESA Piura, notas e informes en gob.pe | Informe "Epidemia de dengue y riesgo de colapso de los servicios de salud tras la intensificación de lluvias…" (PDF subido hacia el 03/12/2026) | Región | Ocasional | No medido | PDF | https://www.gob.pe/institucion/regionpiura-diresa/informes-publicaciones/8899314-epidemia-de-dengue-y-riesgo-de-colapso-de-los-servicios-d | Sí (PDF) | No verificado | **Solo respaldo** (contexto). No encontré notas de prensa de diciembre con cifras oficiales |
| OPS/PLISA | Dengue por país y semana. Informes de situación en PDF (por ejemplo, de la SE 33, publicado en septiembre) | **País** (que haya datos de Perú por departamento no está verificado) | Semanal o quincenal | De semanas | Tablero y PDF | https://www3.paho.org/data/index.php/es/temas/indicadores-dengue.html (respondió 502 el 11/12) | No verificado | Usa lo que reporta el Minsa | **Descartar**: no tiene nivel departamental y llega tarde |
| **Minsa REUNIS / DGOS, Monitoreo de camas (Tableau)** | Vista 12 ("lluvias"): por hospital, total de camas, UCI, hospitalización, camillas de emergencia y camas libres. Vista 2: camas de hospitalización de adultos (total, ocupadas, % de ocupación, disponibles). Vista 13: camas ocupadas **por leptospirosis y sarampión** (no por dengue); Piura: 8 UCI, 1 UCIN, 21 hospitalización y 10 emergencia | Establecimiento con código RENIPRESS. **Piura con todas las instituciones (vista 12): 9 establecimientos**, que son 3 del Gobierno Regional (Chulucanas, Las Mercedes de Paita, Apoyo II-2 Sullana) y 6 privados (Tresa, Inmaculada, Los Cocos, Norsalud, Virgen del Pilar, Hospital Privado del Perú). En total: 496 camas, 8 UCI y 208 libres. **No aparece EsSalud ni el Hospital Santa Rosa ni el III-1 Sullana.** En la vista 2 solo informan los 3 hospitales del Gobierno Regional (215 camas de adultos y 47 disponibles, 78 % de ocupación; Chulucanas al 100 %) | Diaria | **Mismo día**: el tablero dice "Fecha actualización 2026/12/11 10:11"; corte 11/12/2026 | Tableau Public | **No.** El autor desactivó la descarga | Distinta de SUSALUD: es disponibilidad del día, no días-cama del mes | **Complemento con captura manual semanal** (vista 12 filtrada a Piura con "(All)" instituciones y la fecha visible). No sirve como total regional |
| **Minsa (DGOS / RENOXI), "Tablero de camas dengue" (Power BI)** | 9 páginas: resumen, hospitalización, UCI, emergencia, UVICLIN, unidad febril, monitoreo y mapa. En hospitalización: total de camas, ocupadas, % de ocupación, disponibles y **camas ocupadas por dengue**, por DIRESA y por establecimiento, con serie diaria y picos mensuales | DIRESA y establecimiento. **Piura: 260 camas, 204 ocupadas (78,5 %), 56 disponibles, 22 ocupadas por dengue.** Por hospital: Chulucanas 102/95 (93,1 %), 3 por dengue; Apoyo II-2 Sullana 82/49 (59,8 %), 8 por dengue; Las Mercedes de Paita 76/60 (78,9 %), 11 por dengue. Son los mismos 3 hospitales del Gobierno Regional; tampoco aparece EsSalud | Diaria (corte 11/12/2026 a las 10:30; publicado el 11/12 a las 12:54) | Mismo día | Power BI público | **No.** No vi opción de exportar en la vista pública. Tiene un botón "Descargar instructivo", que es el manual, no datos | **Es el único dato público de hospitalizados por dengue al día**, pero solo cubre 3 hospitales | **Captura manual semanal** de la página Hospitalización, con Piura desplegada, junto con la vista 12 de DGOS. Mejor aún: pedirlo como datos abiertos |
| Minsa, Centro de Emergencia Sanitaria ante lluvias | Según la prensa, una sala de daños, operatividad y respuesta | — | — | — | — | **No se encontró una URL pública.** Lo más cercano: el tablero SIREED de COE Salud (https://www.gob.pe/41278; el portal respondió 418 y no se pudo leer) | — | — | **Pendiente.** Pedir el enlace a la DIGERD o al COE Salud |
| EsSalud, camas | No publica disponibilidad de camas, ni en página ni en datos abiertos. Solo hay notas de prensa con cifras que no cuadran entre sí (unas 170 camas de hospitalización en la red Piura; UCI de 21 o 25 a "más de 30"; UVICLIN de 25 a 50) | — | — | — | — | — | No | — | **Descartar como fuente**, aunque es un vacío importante: el Cayetano Heredia no está en ningún tablero. Pedirlo por transparencia a la Red Asistencial Piura |
| SUSALUD, Consulta D1 (fuente actual de camas) | Camas, días-cama, ingresos, egresos, pacientes-día: 65 establecimientos de Piura de todos los sectores | Establecimiento | Mensual | Octubre publicado el 17/11 | CSV | (inventario, sección 6) | Sí | — | **Mantener** |
| SUSALUD, "Data histórica del registro de camas diarias" (datos abiertos) | Camas diarias disponibles y ocupadas (xlsx, más definiciones en PDF) | Establecimiento | No verificada | Ficha modificada el 15/09/2026; no se sabe si cubre 2026 | xlsx | https://www.datosabiertos.gob.pe/dataset/data-hist%C3%B3rica-del-registro-de-camas-diarias-disponibles-y-ocupadas | Portal con bloqueo 418 | — | **Pendiente**: revisar a mano si trae datos de 2026 |
| **Minsa REUNIS / OGEI, Vacunación contra el dengue (Tableau)** | Meta, dosis aplicadas y cobertura de la 1.ª y la 2.ª dosis. Fuente: HIS Minsa, **contado según el lugar donde se aplicó la vacuna** | Distrito priorizado. **Lista completa de Piura (15 distritos)**: Chulucanas, La Matanza, Morropón, San Juan de Bigote (Morropón); Castilla, Catacaos, La Arena, Las Lomas, Piura, Tambo Grande, Veintiséis de Octubre (Piura); Bellavista, Lancones, Sullana (Sullana); Pariñas (Talara) | **Diaria** (el tablero dice "Frecuencia de actualización: diaria") | **Un día. Verificado:** "Fecha de actualización: 11/12/2026", "Fecha de corte: 10/12/2026". Antes, Piura (distrito) 1.ª dosis: 8095; ahora 8179 | Tableau Public | **No para los datos.** El botón oficial "Download" solo ofrece **Image, Vector Image, PDF y PowerPoint**: no hay Crosstab ni Data. El PDF o la imagen sirven como captura oficial con la fecha, no como datos. No descargué ningún archivo | — (es otra variable) | **Incorporar con captura manual semanal**: copiar las 15 filas de Piura con la fecha de corte y guardar la imagen oficial como respaldo. Además, pedir a la OGEI datos abiertos en CSV |
| Datos abiertos de vacunación contra el dengue | No existe ningún conjunto de datos en datosabiertos.gob.pe: la búsqueda "vacunacion dengue" devolvió cero resultados | — | — | — | — | — | — | — | Pedir por transparencia (ya está pendiente con la DIRESA) |

### Cifras de vacunación en Piura (corte 10/12/2026, leídas en pantalla)

| Provincia | Distrito | Meta | 1.ª dosis | Cob. 1.ª | 2.ª dosis | Cob. 2.ª |
| --- | --- | --- | --- | --- | --- | --- |
| Morropón | Chulucanas | 3376 | 3178 | 94,1 % | 536 | 15,9 % |
| Morropón | La Matanza | 1037 | 204 | 19,7 % | 45 | 4,3 % |
| Morropón | Morropón | 1026 | 84 | 8,2 % | 36 | 3,5 % |
| Morropón | San Juan de Bigote | 458 | 74 | 16,2 % | 5 | 1,1 % |
| Piura | Castilla | 8050 | 5577 | 69,3 % | 824 | 10,2 % |
| Piura | Catacaos | 6017 | 542 | 9,0 % | 30 | 0,5 % |
| Piura | La Arena | 3452 | 392 | 11,4 % | 14 | 0,4 % |
| Piura | Las Lomas | 2640 | 996 | 37,7 % | 121 | 4,6 % |
| Piura | Piura | 8686 | 8179 | 94,2 % | 965 | 11,1 % |
| Piura | Tambo Grande | 5633 | 3284 | 58,3 % | 924 | 16,4 % |
| Piura | Veintiséis de Octubre | 10130 | 868 | 8,6 % | 89 | 0,9 % |
| Sullana | Bellavista | 1945 | 1880 | 96,7 % | 448 | 23,0 % |
| Sullana | Lancones | 1190 | 342 | 28,7 % | 41 | 3,4 % |
| Sullana | Sullana | 8194 | 3365 | 41,1 % | 1279 | 15,6 % |
| Talara | Pariñas | 4164 | 2770 | 66,5 % | 697 | 16,7 % |

(En todas las filas, la meta de la 2.ª dosis es igual a la de la 1.ª. Cifras copiadas a mano de la pantalla: hay que revisarlas antes de publicarlas.)

## 2. Concordancia: CDC (sala diaria y PDF semanal) frente a la DIRESA

Se comparó con la DIRESA SE 47 (corte 02/12). Para la sala diaria se usó la copia de Wayback del 02/12 a las 11:22 UTC, que trae el corte del **01/12 a las 08:00**: es el corte del CDC más cercano. Las copias del 01/12 a las 20:55 y del 03/12 a las 22:32 dieron 429 en Wayback.

### Total del departamento

| Indicador | DIRESA SE 47 (corte 02/12) | CDC sala diaria (corte 01/12) | CDC PDF SE 47 ("hasta la SE 47") | CDC sala diaria (corte 10/12) |
| --- | --- | --- | --- | --- |
| Casos C+P | 22 795 (incluye 118 importados) | 22 538 | 22 742 | 24 751 |
| Sin importados | 22 677 | 22 538 (diferencia: −139, −0,6 %) | — | — |
| Confirmados / probables | 13 063 / 9 732 | 12 853 / 9 685 | — | 14 008 / 10 743 |
| Graves | 94 | 91 (en los distritos de Piura) | 94 | 100 |
| Fallecidos | 30 (13 confirmados + 17 probables) | 23 (13 relacionados + 10 en investigación) | 23 | 24 (17 + 7) |
| Casos de la SE 47 | 1489 | 1175 | 1403 | 2382 |

### Por provincia (DIRESA SE 47 frente a CDC con corte 01/12)

| Provincia | Casos DIRESA | Casos CDC | Graves DIRESA | Graves CDC | Fallecidos DIRESA | Fallecidos CDC |
| --- | --- | --- | --- | --- | --- | --- |
| Piura | 11 720 | 11 619 | 59 | 58 | 19 | 13 |
| Sullana | 4825 | 4820 | 13 | 13 | 1 | 1 |
| Morropón | 4157 | 4161 | 11 | 11 | 3 | 3 |
| Paita | 794 | 784 | 5 | 5 | 4 | 4 |
| Talara | 575 | 549 | 4 | 3 | 1 | 1 |
| Sechura | 322 | 320 | 0 | 0 | 0 | 0 |
| Ayabaca | 248 | 250 | 0 | 0 | 0 | 0 |
| Huancabamba | 36 | 35 | 1 | 1 | 1 | 1 |
| Importados | 118 | — | 1 | — | 1 | — |

### Por distrito (los 20 que publica la DIRESA)

| Distrito | DIRESA SE 47 | CDC diaria 01/12 | Diferencia | Dif. % | CDC PDF SE 47 | CDC diaria 10/12 |
| --- | --- | --- | --- | --- | --- | --- |
| Tambo Grande | 3446 | 3426 | −20 | −0,6 % | 3440 | 3596 |
| Sullana | 2723 | 2732 | +9 | +0,3 % | 2734 | 2818 |
| Chulucanas | 2382 | 2390 | +8 | +0,3 % | 2434 | 2395 |
| Castilla | 2281 | 2251 | −30 | −1,3 % | 2278 | 2583 |
| Veintiséis de Octubre | 2006 | 1982 | −24 | −1,2 % | 1999 | 2208 |
| Piura | 1451 | 1392 | −59 | −4,1 % | 1444 | 1786 |
| Bellavista | 870 | 864 | −6 | −0,7 % | 865 | 967 |
| La Arena | 820 | 799 | −21 | −2,6 % | 821 | 899 |
| Morropón | 710 | 703 | −7 | −1,0 % | — | 719 |
| Catacaos | 776 | 831 | **+55** | **+7,1 %** | 832 | 853 |
| La Matanza | 512 | 515 | +3 | +0,6 % | — | 522 |
| Pariñas | 448 | 426 | −22 | −4,9 % | — | 562 |
| Paita | 423 | 418 | −5 | −1,2 % | — | 548 |
| Las Lomas | 377 | 376 | −1 | −0,3 % | — | **298** |
| Salitral (Morropón) | 319 | 319 | 0 | 0 % | — | 343 |
| Cura Mori | 347 | 348 | +1 | +0,3 % | — | 441 |
| Marcavelica | 308 | 310 | +2 | +0,6 % | — | 326 |
| Ignacio Escudero | 262 | 258 | −4 | −1,5 % | — | 257 |
| Miguel Checa | 256 | 256 | 0 | 0 % | — | 292 |
| Sondor | 1 | 1 | 0 | 0 % | — | 2 |
| Los otros 40 distritos | no publicados (fila "otros" con sumas que no cuadran) | 1941 | — | — | "demás distritos" (no comparable) | — |

### Por semana (Piura, departamento)

| SE | DIRESA SE 47 | CDC 01/12 | Dif. | CDC 10/12 | Dif. |
| --- | --- | --- | --- | --- | --- |
| 40 | 724 | 722 | −2 | 701 | −23 |
| 41 | 879 | 884 | +5 | 819 | −60 |
| 42 | 1041 | 1049 | +8 | 940 | −101 |
| 43 | 1358 | 1486 | +128 | 1122 | −236 |
| 44 | 2127 | 2131 | +4 | 1613 | −514 |
| 45 | 2532 | 2509 | −23 | 2458 | −74 |
| 46 | 2537 | 2463 | −74 | 2671 | +134 |
| 47 | 1489 | 1175 | −314 | 2382 | +893 |

### Causas de las diferencias

1. **Fecha de corte.** Entre el corte del CDC (01/12 a las 08:00) y el de la DIRESA (02/12) hay un día de notificaciones. Eso explica casi toda la diferencia en la SE 47 (−314), la semana que todavía se estaba llenando. Para el 10/12, el CDC ya sumaba 1956 casos más que la DIRESA SE 47.
2. **Importados.** La DIRESA suma 118 casos "importados" (notificados en Piura pero de otro origen). El CDC los asigna a su departamento de origen. Sin ellos, la diferencia total baja a −139 (−0,6 %).
3. **Lugar asignado.** Los datos abiertos del CDC usan el distrito de *infección probable*. La DIRESA asigna los casos al distrito de procedencia o residencia, según su ficha: no está verificado en el documento. Eso explicaría los traslados entre distritos vecinos de la misma conurbación, como Piura (−59), Castilla (−30) y Veintiséis de Octubre (−24) frente a Catacaos (+55), mientras los totales provinciales casi no cambian (provincia de Piura: −101).
4. **Depuración posterior.** El CDC sigue limpiando su base: Las Lomas bajó de 376 a 298 y Ayabaca de 5 a 2 entre el 01/12 y el 10/12. Su serie semanal también se reacomoda mucho: la SE 44 pasó de 2131 a 1613 mientras el total subía. Parece reclasificación (probables descartados) o cambio de semana (inicio de síntomas corregido), pero **no está verificado**. Por eso la serie semanal del CDC no sirve para comparar semana a semana con la DIRESA.
5. **Definición de fallecido.** La DIRESA cuenta defunciones confirmadas más probables (30). El CDC cuenta "relacionados a dengue" más "en investigación" (23 o 24). No son comparables: hay que mostrar cada cifra con su propia etiqueta.
6. **El PDF semanal del CDC** coincide con la DIRESA en graves (94) y casi en el total (22 742, −53). Su fecha de extracción no se publica, y el PDF salió el 11/12, 9 días después del corte de la DIRESA.

Conclusión: en casos y graves las fuentes concuerdan dentro del ±1 % por provincia y del ±5 % en casi todos los distritos (Catacaos llega a +7 %). En fallecidos y en la serie por semana no concuerdan por definición.

## 3. Recomendación final

1. **Dengue: incorporar ya la sala diaria del CDC** como fuente principal de casos acumulados, incidencia y graves por distrito (59 distritos, con el corte del día anterior). Sirve el script que se probó (`re` + `json` sobre las tablas *reactable*): validar que los distritos sumen el total del departamento y leer la fecha de corte del texto. Etiquetar "Casos confirmados y probables, por distrito según CDC-Minsa, acumulado al dd/mm". **Mantener la DIRESA** para la serie semanal, los fallecidos (con su definición), los hospitalizados por establecimiento y el canal endémico, con su propia fecha. No mezclar en una misma cifra los fallecidos de las dos fuentes. Si se quiere tener casos por semana y distrito, guardar una copia diaria de la sala del CDC en un archivo liviano (unos 3 KB por día) y restar, avisando que el CDC reacomoda las semanas.
2. **Hospitalización y camas: captura manual semanal**, por ejemplo cada lunes, con la fecha visible: (a) la página Hospitalización del Power BI "Tablero de camas dengue", con Piura desplegada (camas ocupadas por dengue en 3 hospitales del Gobierno Regional); (b) la vista 12 de DGOS en REUNIS, con Región = Piura e Institución = (All) (9 establecimientos). Advertir en la página que **no incluyen a EsSalud ni al Hospital Santa Rosa**. Mantener SUSALUD D1 como serie mensual completa. Lo que recomiendo pedir (uno solo, a la DGOS del Minsa o a la OGTI/RENOXI, por transparencia y como datos abiertos): el registro diario de camas operativas, ocupadas y ocupadas por dengue por establecimiento (RENIPRESS) en CSV, y aparte a EsSalud (Red Asistencial Piura) sus camas.
3. **Vacunación: incorporar con captura manual semanal** del tablero de REUNIS (15 distritos de Piura, corte diario). El botón oficial solo entrega imagen, PDF o PowerPoint: guardar el PDF oficial como respaldo y copiar las 15 filas a `data/`. Pedir a la OGEI del Minsa la tabla por distrito en CSV en datos abiertos. La etiqueta debe decir "según el lugar de vacunación".
4. **Descartar**: el PDF semanal del CDC como fuente principal (salvo serotipos), la sala Shiny, OPS/PLISA y el dataset del GORE Piura mientras no se actualice. Este último conviene pedirlo actualizado a la DIRESA, porque es el único con establecimiento notificante.

## 4. Lo que no se pudo verificar

- Qué criterio de lugar usa la DIRESA (residencia o infección probable) y si la sala diaria del CDC usa infección probable como los datos abiertos.
- Por qué el CDC mueve casos entre semanas (SE 43-44) y baja distritos (Las Lomas, Ayabaca) entre cortes.
- La fecha exacta de extracción de los datos del PDF semanal del CDC.
- La fecha real de publicación de la DIRESA SE 47. Las fuentes no coinciden: la marca `?v=` del archivo en gob.pe equivale al 04/12/2026 a las 20:14, y el inventario anterior decía "hacia el 02/12", que es la fecha de corte. La SE 48 de la DIRESA no estaba publicada al 11/12.
- Las cifras de la vista de hospitalización del Power BI (Sullana 82/49/8 y las demás) se leyeron en una captura con zoom: confirmarlas antes de publicarlas.
- Si el Power BI permite exportar en alguna página. Solo revisé las páginas de inicio y Hospitalización.
- Si la vista 13 de DGOS tiene un filtro de diagnóstico que incluya el dengue. En pantalla solo había leptospirosis y sarampión.
- El contenido de los botones "Descargar" de la sala Shiny (formato y nivel), porque solo funcionan con sesión.
- Si PLISA trae datos de Perú por departamento: la página respondió 502.
- El tablero SIREED de COE Salud y la URL del Centro de Emergencia Sanitaria: gob.pe respondió 418.
- Si el dataset de SUSALUD "camas diarias" tiene datos de 2026.
- Las cifras de vacunación se copiaron a mano: revisarlas antes de publicarlas.


## 5. Decisiones tomadas (ronda 15, 11/12/2026)

- Dengue: la sala diaria del CDC pasa a ser la fuente del mapa por distrito, el top 5 y los casos del año (`scripts/dengue_cdc.py`, diario en GitHub, aviso a los 4 días). La DIRESA sigue para la curva semanal, los fallecidos, los hospitalizados y como respaldo del total. Solo se guarda el último corte del CDC.
- Camas y hospitalizados al día: sin captura manual; pedido de datos abiertos a la DGOS y a RENOXI, y a EsSalud (textos en `mantenimiento/pedidos_datos_salud.md`). Siguen SUSALUD (mensual) y los hospitalizados de la DIRESA.
- Vacunación: captura manual semanal del tablero REUNIS/OGEI (15 distritos), con la fecha de corte, y pedido de datos a la OGEI.
- Respaldo sin uso en las cifras: PDF semanal del CDC y registro de casos de la DIRESA en los datos abiertos del GORE Piura.

---

# Revisión anterior (11/12/2026, ronda 14)


Fecha de revisión: 11/12/2026. Solo se revisaron páginas públicas. No se usaron endpoints internos de tableros.

Fuentes que usa hoy el observatorio:
- Dengue: sala situacional de la DIRESA Piura en PDF. La última es la SE 47, publicada hacia el 02/12/2026.
- Camas: SUSALUD, archivo mensual. El último es de octubre de 2026, publicado el 17/11/2026.
- Vacunación: no hay datos. Se pidieron por transparencia y el plazo venció el 18/11/2026.

Calendario usado: la SE 47 de 2026 va del 22 al 28/11/2026 y la SE 49 del 06 al 12/12/2026.

### Tabla de fuentes

| Fuente | Qué trae | Nivel | Frecuencia | Rezago real (ejemplo) | Formato | ¿Descarga automática sin endpoints internos? | URL exacta | Recomendación |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **CDC-Minsa, Sala situacional diaria de dengue** | Casos acumulados del año (confirmados y probables), incidencia por 100 mil, fallecidos y casos por forma clínica (con signos de alarma, sin signos de alarma, grave). Además, casos y fallecidos por semana y departamento. | Departamento y **distrito**: los 59 distritos de Piura con al menos un caso. Las semanas solo vienen por departamento. | Diaria, de lunes a viernes, salvo feriados | **Cero o un día.** Corte al 10/12/2026 a las 08:00. El archivo se modificó el 10/12/2026 a las 17:08 GMT. Ya incluye la SE 49 en curso. Piura al 10/12: 24 751 casos, 24 fallecidos e incidencia de 1127,65 por 100 mil. | HTML estático de unos 19 MB. Los datos van incrustados en la misma página, en tablas *reactable*. | **Sí.** Se baja la página pública con una sola petición y se leen las tablas incrustadas, por ejemplo las tablas "por distrito" y "por distrito y forma clínica". No hace falta llamar a ningún servicio aparte. Los botones "Descargar indicadores en excel" generan el archivo en el navegador. | https://app7.dge.gob.pe/maps2/sala_diaria_dengue.html (se llega desde https://www.dge.gob.pe/portalnuevo/sala-de-situacion/) | **Usarla como fuente principal de dengue por distrito.** Es más rápida que la DIRESA y además trae los casos graves por distrito. |
| CDC-Minsa, Sala de situación semanal de dengue (PDF) | Casos por departamento desde 2020 y por semana, y tipo de diagnóstico por curso de vida. En la p. 23 trae "Dengue en el departamento de Piura": **los 9 distritos con más casos y "demás distritos" agrupados**, con incidencia, casos de la última SE, defunciones, letalidad y serotipos. En la p. 24, curso de vida y tipo de dengue en Piura. | Departamento y distrito, pero solo los distritos con más casos | Semanal | **De 9 a 13 días.** El PDF de la SE 47 (cierra el 28/11) tiene fecha de creación 11/12/2026 09:01. El de la SE 46 (cierra el 21/11) es del 30/11/2026. Las URL de las SE 45, 48 y 49 redirigen a la portada, o sea que no existen o no se publicaron. | PDF de 11 a 12 MB, 109 páginas, con marca de agua en el texto | Sí, con descarga directa del PDF. La URL es fija y solo cambia la SE. El texto se puede leer, pero la marca de agua "MINSA/CDC" lo ensucia. | https://www.dge.gob.pe/portal/docs/vigilancia/sala/2026/SE47/dengue.pdf | **No reemplaza a la DIRESA.** Sale más tarde que la DIRESA, que publicó la SE 47 hacia el 02/12, y trae menos distritos. Sirve para verificar cifras. |
| CDC-Minsa, Sala situacional de enfermedades metaxénicas | Tablero interactivo de dengue y otras enfermedades metaxénicas | No verificado | No verificado | No verificado | Aplicación Shiny interactiva | **No.** Shiny carga los datos por una conexión interna (websocket). Lo que ofrece ya está en la sala diaria. | https://app7.dge.gob.pe/maps2/shiny_metaxenicas_web/ (https://www.dge.gob.pe/sala-situacional-dengue redirige a esta) | No usar. La sala diaria cubre lo mismo con datos legibles. |
| **Minsa REUNIS, Monitoreo de Camas** (tablero de DGOS, vista 12: "Disponibilidad de camas en regiones priorizadas (lluvias)") | Por hospital: total de camas en zona regular, camas UCI, camas de hospitalización, camillas de emergencia y camas libres. El título dice "regiones priorizadas por peligro inminente ante intensas precipitaciones". Otras vistas: UCI, UCIN, tendencia de ocupación, ocupación por región y ventiladores. | **Establecimiento**, con código único RENIPRESS. Con el filtro por defecto (Gobierno Regional y Minsa) aparecen solo 3 hospitales de Piura: Chulucanas, Las Mercedes de Paita y Apoyo II-2 Sullana. | Diaria | **Mismo día.** La portada del tablero dice "Fecha actualiz. 2026/12/11 10:11" y la vista 12 tiene corte al 11/12/2026. Ejemplo: Hospital de Apoyo II-2 Sullana, 119 camas en total, 0 UCI, 82 de hospitalización, 28 camillas de emergencia y 48 libres. | Tableau Public, incrustado en REUNIS | **No.** El autor desactivó la descarga ("Download" aparece deshabilitado). | https://www.minsa.gob.pe/reunis/?op=3&niv=3&tbl=1 (tablero: https://public.tableau.com/app/profile/dgos.minsa/viz/TABLERODGOSKPIs/HistoriaKPI) | **Complemento diario de SUSALUD**, solo por captura manual con la fecha visible, o pedirlo como datos abiertos. Ver la recomendación. |
| CDC / DGOS-RENOXI, "Dashboard de ocupación de camas por dengue" | Ocupación diaria de camas por dengue, según el enlace de la sala diaria | No verificado | Diaria, según el texto de la sala diaria | No verificado | Power BI | No: es Power BI. | Enlace "Dashboard de ocupación de camas" dentro de https://app7.dge.gob.pe/maps2/sala_diaria_dengue.html | Revisarlo a mano. Si trae Piura por hospital, conviene capturarlo junto con la sala diaria. |
| Minsa, Centro de Emergencia Sanitaria ante lluvias (presentado el 03/03/2026) | Según la prensa, presenta datos por departamento, provincia, distrito y establecimiento en seis ejes: daños, operatividad, vigilancia, salud ambiental, respuesta y comunicación. Informa a diario. | Distrito y establecimiento, según la prensa | Diaria, según la prensa | No verificado | No verificado | **No verificado. No se encontró una URL pública.** Lo más cercano que es público es la vista 12 del tablero de camas de REUNIS (fila anterior). | Nota de prensa: https://elperuano.pe/noticia/290323-ministerio-de-salud-presento-el-centro-de-emergencia-sanitaria-ante-lluvias-a-nivel-nacional | Pedir el enlace o los datos a la DIGERD o al COE Salud. |
| SUSALUD, Consulta D1 (fuente actual de camas) | Camas, días-cama disponibles, ingresos, egresos y fallecidos | Establecimiento (con distrito), **de todos los sectores** | Mensual | Entre 2 y 7 semanas. El mes de octubre de 2026 se publicó el 17/11/2026. | CSV | Sí | (ya documentada en `mantenimiento/inventario.md`, sección 6) | **Mantener** como serie oficial descargable. Mide capacidad y uso del mes, no la disponibilidad del día. |
| **Minsa REUNIS, Vacunación contra el Dengue** | Meta, dosis aplicadas y cobertura de la 1.ª y la 2.ª dosis. La vista "Ver avance regional" abre la tabla por DIRESA, provincia y distrito. Fuente: HIS Minsa, contada según el lugar donde se aplicó la vacuna. | **Distrito, solo los distritos priorizados.** Piura aparece. Se vieron al menos Las Lomas, Piura, Tambo Grande, Veintiséis de Octubre, Bellavista, Lancones, Sullana y Pariñas. | Se actualiza seguido. La frecuencia exacta está en el tablero, pero el texto está cortado. | Tableau Public dice "Last Published Date: Dec 10, 2026". La "Fecha de corte" aparece cortada en pantalla ("9/…"), así que **no se verificó**. Ejemplo, distrito Piura, 1.ª dosis: meta 8686, dosis 8095, cobertura 93,2 %. Veintiséis de Octubre: meta 10 130, dosis 802, cobertura 7,9 %. | Tableau Public, incrustado en REUNIS | **No verificado.** El botón "Download" está activo, pero al pulsarlo no apareció el menú de formatos. La opción de copiar el libro está desactivada por el autor. No se intentó ninguna otra vía. | https://www.minsa.gob.pe/reunis/?op=2&niv=9&tbl=6 (tablero: https://public.tableau.com/app/profile/ogei.minsa.peru.2025/viz/VacunacionDengue/VacunacinDengue) | **Usar ya, aunque sea con captura manual.** Es la primera fuente pública con vacunación por distrito para Piura. |

### Recomendación

1. **Dengue: cambiar la fuente principal a la sala diaria del CDC.** Trae casos, incidencia, fallecidos y casos graves por distrito de Piura, al día anterior y en una página pública con los datos incrustados, que un script puede leer sin tocar endpoints internos. La DIRESA queda como respaldo y para lo que el CDC no trae por distrito: hospitalizados, serotipos y el canal endémico. El PDF semanal del CDC no aporta, porque sale más tarde que la DIRESA y solo trae los 9 distritos con más casos. Ojo: la sala diaria muestra el acumulado del año. Para tener casos por semana y distrito habría que guardar una copia cada día y restar.
2. **Camas: mantener SUSALUD (mensual, todos los sectores) y sumar el tablero diario de DGOS en REUNIS.** Como la descarga está desactivada, se puede hacer una **captura manual semanal** de la vista 12, filtrada a Piura y con la fecha de corte visible en la imagen, o, mejor, presentar un **pedido de datos abiertos**. En ese pedido, solicitar a la **DGOS del Minsa (Dirección de Monitoreo y Gestión Sanitaria)**, por la Ley de Transparencia o en la Plataforma Nacional de Datos Abiertos, el archivo diario de "disponibilidad de camas operativas por establecimiento" en CSV, con código RENIPRESS, para Piura, incluido EsSalud. El tablero solo cubre hospitales del Gobierno Regional y del Minsa.
3. **Vacunación: hay fuente pública.** El tablero de REUNIS muestra Piura por distrito priorizado. Mientras se sepa si la descarga funciona, hacer una **captura manual con la fecha de corte visible** (por ejemplo cada lunes) y copiar la fila de cada distrito de Piura. Mantener el pedido a la DIRESA, y además pedir a la **OGEI del Minsa** (autor del tablero) que publique como datos abiertos la tabla de meta, dosis y cobertura por distrito.

### Qué no se pudo verificar

- La frecuencia y la fecha de corte exactas del tablero de vacunación: el texto está cortado en el borde derecho del tablero. Solo se confirmó la última publicación, el 10/12/2026.
- Si el botón "Download" del tablero de vacunación deja bajar la tabla (crosstab o CSV). Al pulsarlo no se abrió el menú.
- La lista completa de distritos priorizados de Piura en el tablero de vacunación. Se vieron 8, pero puede haber más arriba en la tabla.
- La URL pública de la plataforma del Centro de Emergencia Sanitaria ante lluvias. Solo se encontró la nota de prensa del 03/03/2026.
- El contenido del Power BI de ocupación de camas por dengue (DGOS-RENOXI): no se abrió.
- Por qué el tablero de camas muestra solo 3 hospitales de Piura. Puede ser el filtro por defecto o la lista de hospitales priorizados. No se cambiaron los filtros.
- La fecha real de publicación de los PDF semanales del CDC. Se infirió de la fecha de creación del PDF y de la cabecera Last-Modified, que podrían cambiar si el archivo se vuelve a subir.
- La sala Shiny de metaxénicas: no se exploró a fondo porque no permite descarga sin conexión interna.
