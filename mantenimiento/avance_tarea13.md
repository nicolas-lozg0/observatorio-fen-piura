# Tarea 13: auditoría de UI/UX (ronda 13, 11/12/2026)

«Tarea 13» y «ronda 13» son lo mismo. Los puntos A1 a D3 son los de la lista de revisión que Rodrigo envió el 11/12/2026,
en cuatro bloques: **A**, errores de datos y de sincronía; **B**, mapa de Vulnerabilidad; **C**, pestaña por pestaña;
**D**, celular. Estos B1 a B9 no son los de `mantenimiento/auditoria_2026-12-10.md`, que usa la misma letra para otras cosas.

Orden de trabajo: A → B → C → D. Todo está guardado en la computadora (siete commits de trabajo y el de este resumen);
**no se ha publicado en la web (no hay push)**. Las capturas finales de las 10 pestañas, en ancho de celular (375 px) y de
computadora (1280 px), están en `observatorio-fen-piura/privado/capturas_tarea13/final/`, carpeta que no se sube al
repositorio. Las de las dos opciones de B3, en `privado/capturas_tarea13/b3/`.

Estados: **Resuelto**, cambiado y comprobado; **Resuelto en parte**, falta algo que depende de datos que no tenemos;
**Descartado**, no se cambió, con el motivo en la fila.

## Decisiones para Germán

1. **Incidencia de dengue por distrito (C13).** Hoy el mapa muestra casos en rangos fijos. Para la tasa por 100 000
   habitantes falta la población de los 65 distritos. ¿Usamos las estimaciones de población del INEI por distrito o
   esperamos al Censo 2025?
2. **Comparación de obras con el país (A4).** En Piura se cuenta una vez cada inversión con varias obras de igual costo;
   en el total nacional no se hace esa depuración, así que la comparación es aproximada. ¿La mantenemos marcada como
   aproximada o la quitamos?
3. **Nivel de los ríos (C7).** El Senamhi publica solo las últimas 24 horas y la serie guardada tiene huecos
   (16-17/11/2026, 29-30/11/2026 y 9-10/12/2026). El gráfico muestra solo el último tramo sin huecos. ¿Alguien corre la
   descarga cada día o aceptamos la serie con huecos?

## Avisos

- **Sala situacional de la DIRESA, semana epidemiológica (SE) 47 de 2026 (A2).** La fila TOTAL dice 1489 casos y la suma
  de los distritos, 1402: faltan 87. La causa es la fila «Otros distritos», que no cuadra y la DIRESA no detalla. La página
  usa el TOTAL y muestra el aviso. Además, la DIRESA ya no publica las semanas 1 a 26 de 2026 una por una: la serie
  semanal empieza en la semana 27.
- **Excepciones al formato del pie «Fuente, datos al dd/mm/aaaa» (C6).** Las fuentes mensuales dicen el mes en lugar del
  día: el IPC del INEI («noviembre de 2026»), SUSALUD (mes del reporte y luego la fecha de descarga) y Agro («datos de mayo
  de 2026»). Todas indican fuente y fecha.

## Pendiente de Rodrigo

- Revisar los commits y las capturas, y decidir el push.
- `CLAUDE.md` todavía dice que el Censo 2025 está pedido al INEI; la página usa los tabulados por manzana entregados el
  13/11/2026. Conviene actualizarlo.

## Commits

| Commit | Contenido |
| --- | --- |
| `50ff6b5` | A: errores de sincronía, dengue, precios y obras |
| `f855182` | B: mapa de vulnerabilidad |
| `b818de3` | C1-C11: Resumen y Clima |
| `9a5a7cb` | C12-C14 y C20-C23: Dengue y Salud |
| `d1f015c` | C15-C19: Gasto y Obras |
| `5264e15` | C24-C33: Precios, Agro y Fuentes |
| `120dea7` | D1-D3: móvil |
| `32b0171` y siguiente | Este resumen y las correcciones de la revisión |

Un commit anterior, «Ronda 13: pestaña Clima» (`8139571`), es de otra ronda y solo comparte la etiqueta.

## Punto por punto

| Punto | Estado | Qué se hizo o por qué no |
| --- | --- | --- |
| A1 | Resuelto | La Pregunta escribe en los menús de «Personalizar»; si se cambia un menú a mano, la Pregunta pasa a «Personalizada». El reescalado del eje horizontal ya funcionaba. Prueba nueva: las 5 Preguntas escriben en los menús y un cambio a mano deja «Personalizada». |
| A2 | Resuelto | La DIRESA tituló la sala de la SE 47-2026 como «047-2025» y el script la ignoraba; ahora toma la publicación más reciente. El descuadre de 87 casos queda como aviso (pendiente 2). |
| A3 | Resuelto | La cebolla dice si el precio es minorista o mayorista y su periodo. |
| A4 | Resuelto | Una inversión (CUI) con varias obras de igual costo cuenta una vez; nombres cortos. El total del país no se depura (pendiente 3). |
| A5 | Resuelto | La barra de filtros de Vulnerabilidad ya no tapa la cabecera. |
| A6 | Resuelto | Tabla por distrito leída con columnas medidas en cada PDF; serie semanal desde la fila TOTAL. |
| A7 | Resuelto | La cifra grande usa la última semana completa; si el PDF trae un valor cortado («##»), se deduce restando las demás celdas al total de su fila; si hay más de uno, la sala no se publica. |
| B1 | Resuelto | Transparencia de los sectores de 350 m según viviendas (30-99, 100-249, 250-499, 500 o más). |
| B2 | Resuelto | Encuadre inicial: el mapa abre ajustado a los sectores que reúnen el 90 % de las viviendas de la ciudad (sin el espacio vacío al norte) y se vuelve a ajustar al cambiar de localidad. Comprobado en la captura de computadora. |
| B3 | Resuelto | Opción «b»: la clase más baja es un gris casi blanco y los rojos quedan más separados. La paleta se pasó por un validador de contraste y daltonismo. |
| B4 | Resuelto | Límites grises finos y nombre de cada distrito (solo en el área metropolitana, para que no se tapen). |
| B5 | Resuelto | Leyenda flotante en una esquina del mapa; la nota del color va debajo. |
| B6 | Resuelto | Clases con el indicador: «0–5 % sin desagüe por red pública». |
| B7 | Resuelto | Números 1-5 en la lista y en el mapa; al pasar el cursor por una fila se resalta su sector. |
| B8 | Resuelto | Resumen corto: cifra grande y una línea por distrito; la base del % va en la definición punteada. |
| B9 | Resuelto | En el celular, el mapa va primero, al 60 % del alto de la pantalla. |
| C1 | Resuelto | La magnitud del ENFEN ya no se repite. |
| C2 | Resuelto | Con alerta, el titular es «Alerta de El Niño costero de magnitud extraordinaria»; mar y aire, debajo. |
| C3 | Resuelto | El Resumen explica por qué sube la canasta aunque los mercados bajen. |
| C4 | Resuelto | La grilla del Resumen no deja tarjetas sueltas. |
| C5 | Resuelto | El número y el % ya no se separan en dos líneas. |
| C6 | Resuelto | Pies con el formato «Fuente, datos al dd/mm/aaaa · Cómo se calcula». El Censo dice ahora «datos entregados el 13/11/2026». Las fuentes mensuales dicen el mes (ver Avisos). |
| C7 | Resuelto | Nivel de los ríos con las fechas a escala en el eje; se muestra solo el último tramo sin huecos, con una nota de los días sin dato (decisión 3). |
| C8 | Resuelto | Sin «estación X (estación X)» ni «avisos hidrológicos» repetido. |
| C9 | Resuelto | Las barras de lluvia de más de 60 mm van cortadas con doble raya y una nota. |
| C10 | Resuelto | 2016, punteada; leyenda del relleno cálido y fresco. |
| C11 | Resuelto | La imagen del radar sí carga (se verificó); el recuadro gris era el fondo mientras cargaba. Ahora tiene su proporción y un aviso de carga. |
| C12 | Resuelto | El mapa de dengue por distrito abre en el último año completo (2025); rayado = sin dato, gris = 0 casos. |
| C13 | Resuelto en parte | Rangos fijos de casos (1-9, 10-99, 100-499, 500-1.999, 2.000 o más), iguales en todos los años y en Salud. La incidencia queda pendiente (pendiente 1). |
| C14 | Resuelto | El aviso de dato viejo ya no se pega al texto del pie. |
| C15 | Resuelto | La tabla de gasto separa «Este año» (PIM, devengado, avance) de «Desde el inicio» (avance financiero y físico acumulados): nunca se compara un avance anual con uno acumulado. |
| C16 | Resuelto | Las columnas de cifras se ordenan con un clic en su título; los nombres van en minúsculas normales y el nombre oficial aparece al pasar el cursor. |
| C17 | Resuelto | Tiempo paralizada en años: menos de 1, 1-2, 2-3, 3-5 y más de 5. |
| C18 | Resuelto | Barras por provincia a lo ancho y el mapa debajo. |
| C19 | Resuelto | Un solo aviso rojo en «Obras en ejecución». |
| C20 | Resuelto | Hospitalizados termina en la semana de la sala; la semana en curso se explica en la frase. |
| C21 | Resuelto | Vacunación: «Sin respuesta de la DIRESA Piura (plazo vencido el 18/11/2026)»; es el plazo de la solicitud de acceso a la información pública. |
| C22 | Resuelto | Los números de los grupos del mapa van arriba a la derecha y dejan ver los nombres de las ciudades. |
| C23 | Resuelto | Vacunación ocupa todo el ancho (ya no queda una tarjeta sola en su fila). |
| C24 | Descartado | Los rótulos de Precios ya se leían bien a 1280 y 375 px; no se cambió nada. |
| C25 | Resuelto | Las notas del azúcar y la cobertura pasan a «Cómo se calcula»; la tarjeta queda con la frase principal. |
| C26 | Resuelto | Las series en revisión (plátano seda congo, palta) van al final de la lista, aparte y con su motivo. |
| C27 | Descartado | Diésel B5 S-50 en Piura: +65 % entre diciembre de 2025 y noviembre de 2026 (de 15,36 a 25,32 soles por galón, Osinergmin). Casi la mitad es el salto de marzo de 2026: Piura pasó de 15,27 a 19,97 (+31 %) y Lima, de 14,95 a 20,05 (+34 %), según el PDF de precios de Osinergmin consultado (no se guardó en el repositorio). Como el salto fue nacional, es un cambio real de precio y no un quiebre de la serie: no se corta. |
| C28 | Resuelto | Los rótulos «Alerta ENFEN» y «Sube el diésel» van a dos alturas y ya no se pisan. |
| C29 | Resuelto | Sin doble negativo: la producción agrícola de 2023 «valió unos 141 millones de soles menos» que el promedio de 2022 y 2024, a precios de 2022. |
| C30 | Resuelto | Se quitó la marca «causa por verificar» del gráfico; el método explica por qué ese pico no se anota. |
| C31 | Resuelto | Los rangos del mapa de Agro (hectáreas en el campo en abril) ya no se solapan: «hasta 1.006», «1.007 a 1.897»… |
| C32 | Resuelto | Cada cifra de valor dice a qué precios está: 2022 para comparar 2022-2024, 2025 para «Qué está en juego». |
| C33 | Resuelto | «Actualización manual» en lugar de «desde una computadora». |
| D1 | Resuelto | En el celular, la cabecera y la barra fija son más bajas y la fecha cabe en una línea. |
| D2 | Resuelto | En la barra de pestañas, un fundido en el borde avisa que hay más pestañas de ese lado, y la pestaña activa queda centrada. Funciona también en navegadores antiguos. |
| D3 | Resuelto | «Alerta de El Niño costero» cabe en una línea: la letra se ajusta al ancho de su columna. |

## Pruebas

Todas las pruebas automáticas pasan. Detalle para Rodrigo:

- `scripts/test_pagina.py`: OK en las 10 pestañas a 1280 y 375 px. Se actualizó para los cambios: espacio duro, orden de la
  tabla de gasto, tramos de paralización, rangos del dengue, año por defecto, orden de Precios con las series en revisión,
  pie de Agro y la marca quitada de pérdidas.
- `scripts/test_contrato.py`: OK (29 archivos).
- `scripts/test_dengue.py`: OK.
