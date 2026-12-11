# Tarea 12: cinco pedidos del Prof. Germán Vega (10/12/2026)

Orden de trabajo: 5 → 2 → 1 → 4 → 3. Hay un commit local por tarea y **no se hizo push**. Las capturas a 375 y 1280 px
están en `privado/capturas_tarea12/`, fuera del repositorio.

## Pendientes y decisiones para Germán

1. **Franjas de lluvia:** ¿agregar una franja de 2500 o 3000 mm, ahora que el total del evento es mayor? Hoy la de arriba
   junta todo lo que pasa de 2000 mm. Celdas (de 1291) con 2000 mm o más / 2500 o más / 3000 o más: 1982-83, 131 / 43 / 13;
   1997-98, 337 / 127 / 55; 2016-17, 91 / 15 / 0; 2022-23, ninguna.
2. **Abril de 2017 con 0 mm en CHIRPS:** ¿hay datos de estación (SENAMHI, UDEP) para contrastar?
3. **Pobreza:** ¿pedir al INEI los microdatos del Censo 2025 (o acceso en su laboratorio de datos) y el mapa de pobreza
   distrital en formato de datos?
4. **Revisión y push:** pendientes de la revisión de Rodrigo: los cinco commits «Tarea 12.x», el commit de cierre y las capturas
   en `privado/capturas_tarea12/`.


| Tarea | Commit | Pruebas |
| --- | --- | --- |
| 5. Eje vertical del gráfico de puntos | `Tarea 12.5` | `test_pagina.py`: prueba nueva que cambia el indicador y revisa el eje |
| 2. Inflación acumulada en el año | `Tarea 12.2` | `test_pagina.py`: tres cifras y el gráfico nuevo |
| 1. Pendiente en el mapa por manzana | `Tarea 12.1` | `test_pagina.py`: colores, contorno, leyenda y globo de la capa |
| 4. Lluvia total por evento | `Tarea 12.4` | validación contra los 73 gráficos del equipo; `test_pagina.py` |
| 3. Factibilidad de la pobreza por manzana | `Tarea 12.3` | (solo nota) |

## Dónde estaba el material

- **Rásters CHIRPS:** `data/raw/chirps/CHIRPS_Piura_1983_1998_2017_2023/`. Son 16 GeoTIFF, de enero a abril de 1983, 1998,
  2017 y 2023, recortados de CHIRPS v3.0 «latam» (versión de noviembre de 2024). Los meses nuevos están en
  `data/raw/chirps/v3_global/`.
- **Pendientes:**
  - curvas de nivel: `data/raw/topografia/CurvasPIU.gpkg`;
  - cálculo: `scripts/terreno_curvas.py`;
  - resultado por manzana: `data/procesado/terreno_manzana.csv`;
  - resultado por sector: `docs/data/terreno_sectores.json`.
- **Material nuevo del equipo:**
  - gráficos: `data/raw/lluvias/graficos_equipo_2026-12/`, en las carpetas `Graficos_provincias/` y `Graficos_distritos/`
    (no `provincias/` y `distritos/`, como dice el LEEME);
  - informe del SENAMHI: `data/raw/lluvias/referencias/`.

## Tarea 5: el eje vertical no se actualizaba

- **Causa:** el eje solo fallaba después de usar «Personalizar». Al elegir un eje a mano, la página pasa a usar los ejes
  personalizados, y el selector «Indicador» dejaba de mover el eje vertical. Por ejemplo, con el indicador en
  «Días sin agua», el gráfico seguía en «Sin desagüe», de 0 a 100 %. Con los valores por defecto sí se actualizaba.
- **Corrección:** al cambiar el indicador, el eje vertical toma el indicador elegido; el horizontal conserva lo que eligió la
  persona. Además, «dias» se muestra con tilde en los rótulos.
- **Prueba:** con «Personalizar» en uso, cambia el indicador a días sin agua y a piso de tierra. Revisa el rótulo, la unidad
  («días, promedio» o «% de viviendas») y el tope de la escala. La prueba falla con el código anterior y pasa con el nuevo.

## Tarea 2: base de la inflación

- **Respuesta a Germán (¿la inflación se calculaba contra diciembre?):** no.
- **Antes:** el titular, la cifra grande y el gráfico «Inflación anual» usaban la **variación en 12 meses**, es decir, el mes
  frente al mismo mes del año anterior. La **acumulada en el año** (frente a diciembre anterior) ya se leía del INEI, pero solo
  aparecía en la tabla.
- **Ahora:** tres cifras, cada una con su definición en el término punteado: variación mensual, **acumulada en el año (vs.
  dic. anterior)** y **anual (12 meses)**. El selector del gráfico agrega «Acumulada en el año frente al país».
  Noviembre de 2026:

  | | Piura | Nacional |
  | --- | ---: | ---: |
  | Acumulada en el año | 4,13 % | 5,64 % |
  | Anual (12 meses) | 4,23 % | 5,86 % |

- **Datos:** `ipc_inei.py` guarda la acumulada nacional, que ya venía en el Cuadro 2 del mismo PDF del INEI. El script
  releyó una vez los 30 informes de la lista. En cada mes, la acumulada nacional coincide con las variaciones mensuales
  compuestas: la comprobación no dio ninguna advertencia. Mayo de 2024 ya no está en la lista del INEI y queda sin la acumulada nacional (el gráfico muestra
  24 meses y no lo incluye).

## Tarea 1: pendiente en el mapa por manzana

- **De dónde sale:** ya estaba calculada por manzana en `terreno_curvas.py`:
  - superficie TIN de las curvas de nivel en una grilla de 10 m;
  - pendiente media de las celdas dentro de cada manzana.

  No hubo que calcular nada nuevo, salvo agregar a los hexágonos de 130 m con la misma regla del 80 % de población.
  `terreno_curvas.py --solo-capas` lo hace sin rehacer el TIN, que tarda unos 9 minutos.
- **Unidad:** %, la misma del gráfico de puntos. En terreno casi plano se lee mejor que en grados: la mediana es 1,4 %.
- **Cobertura:** solo el norte de la Ciudad de Piura, donde hay curvas.

  | Nivel | Con dato |
  | --- | ---: |
  | Manzanas | 974 de las 5096 de la Ciudad de Piura |
  | Hexágonos de 130 m | 509 de 2498 |
  | Sectores de 350 m | 126 de 599 |

- **En la página:**
  - el botón «Indicador del censo / Pendiente» está sobre el mapa de Vulnerabilidad y usa el mismo control segmentado de la
    comparación;
  - cinco clases fijas: menos de 0,5 %, 0,5 a 1 %, 1 a 2 %, 2 a 5 % y 5 % o más;
  - escala verde validada con el script de dataviz: diferencia de color perceptible (ΔE) con daltonismo ≥ 13,5 y con visión normal ≥ 16,5 entre clases
    vecinas;
  - «Sin dato de terreno» en gris, contorno punteado de la zona con curvas, y leyenda y globo propios;
  - el botón solo aparece en la Ciudad de Piura, y el resumen de la izquierda sigue mostrando el indicador del censo.

## Tarea 4: lluvia total por evento

- **Ventana:** de **diciembre del año anterior a junio**, para los cuatro eventos: 1982-83, 1997-98, 2016-17 y 2022-23.
  - **Diciembre:** cuenta sobre todo en 1997-98, con 113 mm en la provincia de Piura. El SENAMHI (1999, p. 11) dice que en
    Piura las lluvias crecieron desde diciembre de 1997.
  - **Mayo y junio:** recogen la cola de 1983, con 118 y 67 mm en la provincia de Piura.
  - **Noviembre:** agrega 20 mm o menos por provincia. La excepción es 1997 en Ayabaca (90 mm) y Huancabamba (77 mm), entre
    el 5 y el 7 % de su total. Queda fuera de la ventana, pero la base guarda el total de noviembre a junio
    (`lluvia_novjun_*`) como sensibilidad.
- **Meses que faltaban:** se bajaron 16 meses con `scripts/chirps_meses.py` (noviembre y diciembre previos, y mayo y junio de
  cada evento).
  - **Fuente:** CHIRPS v3.0 global, en COG del Climate Hazards Center, unos 29 MB por archivo. Se baja uno a la vez, se
    recorta a la grilla de la UDEP y se borra el global.
  - **Versión:** la UDEP entregó recortes de v3.0 «latam» (noviembre de 2024) y el servidor hoy solo publica el global
    (febrero de 2025). Se compararon dos meses de control (marzo de 1998 y abril de 2017): **coinciden celda por celda**, con
    una diferencia de 0,00 mm. El global trae también celdas fuera de Piura, que se dejan sin dato, como en la entrega de la
    UDEP.
- **Resultado:** `lluvia_manzanas.py` ahora acepta ventanas que cruzan el año.
  - La página usa el total diciembre-junio en el mapa de lluvia, los globos, la comparación y la tabla.
  - La base por manzana (`data/procesado/`, no se publica) trae los meses de diciembre a junio con su año real, el total del
    evento (`lluvia_dicjun_*`), el de enero a abril (`lluvia_efma_*`, el de antes) y el de noviembre a junio.

  Ciudad de Piura, promedio de la localidad:

  | Evento | Enero a abril | Diciembre a junio |
  | --- | ---: | ---: |
  | 1982-83 | 404 mm | 563 mm |
  | 1997-98 | 1612 mm | 1731 mm |
  | 2016-17 | 721 mm | 731 mm |
  | 2022-23 | 357 mm | 359 mm |

- **Validación con los gráficos del equipo:** `privado/validar_graficos_lluvia.py` lee los 73 PNG por el color de las líneas
  y reconoce los números del eje con un catálogo de glifos identificados a mano. Si aparece un glifo nuevo se detiene. El
  detalle está en `privado/validacion_graficos_lluvia.md`.
  - Provincia de Piura, 1997-98: pico en **marzo, 530 mm** (equipo: 527; referencia del LEEME: ~530).
  - Provincia de Piura, 1982-83: pico en **abril, 228 mm** (equipo: 227; referencia: ~230).
  - En los 1168 pares (73 gráficos × 2 eventos × 8 meses), la diferencia mediana es de 0,3 mm y el percentil 95 de la
    diferencia absoluta, de 3,7 mm. La máxima es de 11,8 mm (Castilla, abril de 1998: 117 frente a 105, con un eje hasta 1000).
    La correlación es 1,000 y ningún par difiere en más del 3 % del tope del eje.
  - **Por qué difieren:** la lectura de un PNG tiene una precisión de alrededor de ±1 % del tope del eje (unos 7 mm en un eje de 700).
    Además, los dos cálculos pueden promediar las celdas de borde de manera algo distinta: nosotros ponderamos
    por el área de cada celda dentro del distrito. El equipo dice usar CHIRPS v3.0; su procesamiento exacto no se conoce. Como es la misma fuente, el control comprueba el
    procesamiento, no la exactitud de CHIRPS.
- **Revisión EGM:** los ocho revisores revisaron esta nota, la de pobreza y el texto de método; se corrigieron sus
  hallazgos (control de dos meses, no de todos; cifras de noviembre; máxima de la validación; los dos modelos de pobreza).
- **Hallazgo:** CHIRPS da **0 mm en abril de 2017** en 237 de las 1291 celdas, incluida la del centro de Piura. El global dice
  lo mismo, así que no es un error de recorte. No se verificó con estaciones; queda anotado en «Límites».
- **«Fuentes y método»:** explica la ventana, el control con los gráficos y la cita: SENAMHI (1999), Informe técnico
  «Fenómeno El Niño 1997/98 y su impacto en el país», pp. 11 y 27. Se revisó en el PDF que esas páginas dicen lo citado.
- **Sin cambiar:**
  - las cinco franjas del mapa (menos de 500 a 2000 mm o más): con el total del evento, más zonas caen en la franja de arriba;
  - el aviso de que en 1983 CHIRPS subestima la costa (compara enero a abril con la estación Miraflores, 403 frente a 1692 mm):
    la ventana nueva no lo corrige, y «Límites» ahora lo dice, con lo que midió la estación en mayo y junio.

## Tarea 3: factibilidad de la pobreza por manzana

- **Nota:** `mantenimiento/factibilidad_pobreza.md`, organizada en tres partes:
  - a) emparejamiento de las 24 variables del censo con los módulos de la ENAHO: 13 coinciden, 10 se arman con ajuste y la
    de basura sin recolector municipal no está en la ENAHO 2025;
  - b) precisión, riesgos y validación propuesta;
  - c) datos que faltan.
- **Cifras:** las del estudio de noviembre (`privado/factibilidad_pobreza.md`); no se programó nada nuevo.
- **Veredicto:** no conviene publicar pobreza por manzana con los datos de hoy (y aun con microdatos, mejor por zona censal o
  sector, solo donde el error sea aceptable). Lo que más cambia el resultado es pedir al INEI
  microdatos del Censo 2025.
