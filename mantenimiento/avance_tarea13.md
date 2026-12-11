# Tarea 13: auditoría de UI/UX (ronda 13, 11/12/2026)

Orden de trabajo: A → B → C → D. Hay siete commits locales y **no se hizo push**. Las capturas finales de las 10 pestañas,
a 375 y 1280 px, están en `privado/capturas_tarea13/final/`, fuera del repositorio. Las capturas de las dos opciones de B3
están en `privado/capturas_tarea13/b3/`.

## Pendientes y decisiones para Germán

1. **Incidencia de dengue por distrito (C13):** el mapa muestra casos en rangos fijos. Para mostrar la tasa por 100 000
   habitantes hace falta la población de los 65 distritos (INEI, estimaciones o Censo 2025), que no está en el repositorio.
2. **Sala situacional de la DIRESA, SE 47 (A2):** la suma por distrito no cuadra con la fila TOTAL (faltan 87 casos).
   La página lo marca como aviso y usa el TOTAL. Además, la DIRESA ya no publica las semanas 1 a 26 de 2026 una por una:
   la serie semanal empieza en la semana 27.
3. **Comparación con el país (Obras):** los totales nacionales no se depuran como los de Piura (A4). La comparación es
   aproximada.
4. **Ríos (C7):** el Senamhi publica solo las últimas 24 horas y la serie local tiene huecos (16-17/11, 29-30/11, 9-10/12).
   El gráfico muestra solo el último tramo continuo. Para tener una serie completa hay que correr la descarga a diario.
5. **Revisión y push:** quedan por revisar los siete commits «Ronda 13» y las capturas.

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

## Punto por punto

| Punto | Estado | Qué se hizo o por qué no |
| --- | --- | --- |
| A1 | Resuelto | La Pregunta escribe en los menús de «Personalizar»; si se cambia un menú a mano, la Pregunta pasa a «Personalizada». El reescalado del eje X ya funcionaba. Prueba nueva (598 combinaciones, 0 fallas). |
| A2 | Resuelto | La DIRESA tituló la sala de la SE 47-2026 como «047-2025» y el script la ignoraba; ahora toma la publicación más reciente. El descuadre de 87 casos queda como aviso (pendiente 2). |
| A3 | Resuelto | La cebolla dice si el precio es minorista o mayorista y su periodo. |
| A4 | Resuelto | Una inversión (CUI) con varias obras de igual costo cuenta una vez; nombres cortos. El total del país no se depura (pendiente 3). |
| A5 | Resuelto | La barra de filtros de Vulnerabilidad ya no tapa la cabecera. |
| A6 | Resuelto | Tabla por distrito leída con columnas medidas en cada PDF; serie semanal desde la fila TOTAL. |
| A7 | Resuelto | La cifra grande usa la última semana completa; el valor «##» de hospitalizados ya no entra al total. |
| B1 | Resuelto | Transparencia de los sectores de 350 m según viviendas (30-99, 100-249, 250-499, 500 o más). |
| B2 | Resuelto | Encuadre inicial: el mapa abre ajustado a los sectores que reúnen el 90 % de las viviendas de la ciudad (sin el espacio vacío al norte) y se vuelve a ajustar al cambiar de localidad (`encuadrar()`). Verificado en la captura a 1280 px. |
| B3 | Resuelto | Opción «b»: la clase más baja es neutra (#f7f7f7); paleta validada para daltonismo. |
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
| C5 | Resuelto | Espacio duro entre el número y el %. |
| C6 | Resuelto | Pies con el formato «Fuente, datos al dd/mm/aaaa · Cómo se calcula». Dos excepciones: el Censo dice «INEI, Censos Nacionales 2025» (no hay fecha exacta) y Agro dice «datos de mayo de 2026» (la fuente es mensual). |
| C7 | Resuelto | Ríos con eje de tiempo real; solo el último tramo continuo y nota de los días sin dato (pendiente 4). |
| C8 | Resuelto | Sin «estación X (estación X)» ni «avisos hidrológicos» repetido. |
| C9 | Resuelto | Las barras de lluvia de más de 60 mm van cortadas con doble raya y una nota. |
| C10 | Resuelto | 2016, punteada; leyenda del relleno cálido y fresco. |
| C11 | Resuelto | La imagen del radar sí carga (se verificó); el recuadro gris era el fondo mientras cargaba. Ahora tiene su proporción y un aviso de carga. |
| C12 | Resuelto | El mapa de dengue por distrito abre en el último año completo (2025); rayado = sin dato, gris = 0 casos. |
| C13 | Resuelto en parte | Rangos fijos de casos (1-9, 10-99, 100-499, 500-1.999, 2.000 o más), iguales en todos los años y en Salud. La incidencia queda pendiente (pendiente 1). |
| C14 | Resuelto | El aviso de dato viejo ya no se pega al texto del pie. |
| C15 | Resuelto | La tabla de gasto separa «Este año» (PIM, devengado, avance) de «Desde el inicio» (avance financiero y físico acumulados): nunca se compara un avance anual con uno acumulado. |
| C16 | Resuelto | Columnas ordenables (botón en la cabecera, `aria-sort`); nombres en oración y el nombre original al pasar el cursor. |
| C17 | Resuelto | Tiempo paralizada en años: menos de 1, 1-2, 2-3, 3-5 y más de 5. |
| C18 | Resuelto | Barras por provincia a lo ancho y el mapa debajo. |
| C19 | Resuelto | Un solo aviso rojo en «Obras en ejecución». |
| C20 | Resuelto | Hospitalizados termina en la semana de la sala; la semana en curso se explica en la frase. |
| C21 | Resuelto | Vacunación: «Sin respuesta de la DIRESA Piura (plazo vencido el 18/11/2026)». |
| C22 | Resuelto | Los números de los grupos del mapa van arriba a la derecha y dejan ver los nombres de las ciudades. |
| C23 | Resuelto | Vacunación a lo ancho (sin tarjeta huérfana). |
| C24 | Descartado | Los rótulos de Precios ya se leían bien a 1280 y 375 px; no se cambió nada. |
| C25 | Resuelto | Las notas del azúcar y la cobertura pasan a «Cómo se calcula»; la tarjeta queda con la frase principal. |
| C26 | Resuelto | Las series en revisión (plátano seda congo, palta) van al final de la lista, aparte y con su motivo. |
| C27 | Descartado | El diésel (+65 %: de 15,36 a 25,32 soles por galón) se comparó con los PDF de Osinergmin. La subida de marzo es nacional (Lima de 14,95 a 20,05; Arequipa y Tumbes igual): es un cambio real de precio, no un quiebre de serie, así que no se corta. |
| C28 | Resuelto | Los rótulos «Alerta ENFEN» y «Sube el diésel» van a dos alturas y ya no se pisan. |
| C29 | Resuelto | Sin doble negativo: «valió unos 141 millones de soles menos». |
| C30 | Resuelto | Se quitó la marca «causa por verificar» del gráfico; el método explica por qué ese pico no se anota. |
| C31 | Resuelto | Los rangos del mapa de Agro ya no se solapan («hasta 1.006», «1.007 a 1.897»). |
| C32 | Resuelto | Cada cifra de valor dice a qué precios está: 2022 para comparar 2022-2024, 2025 para «Qué está en juego». |
| C33 | Resuelto | «Actualización manual» en lugar de «desde una computadora». |
| D1 | Resuelto | A 375 px la cabecera y la barra fija son más bajas y la fecha ocupa una sola línea (solo CSS). |
| D2 | Resuelto | Fundido en el borde de las pestañas cuando hay más de ese lado, y la pestaña activa queda centrada. Usa la técnica de Modern Web Guidance (línea de tiempo de desplazamiento) con un respaldo para navegadores sin ella. |
| D3 | Resuelto | «Alerta de El Niño costero» cabe en una línea: la letra se ajusta al ancho de su columna. |

## Pruebas

- `scripts/test_pagina.py`: OK en las 10 pestañas a 1280 y 375 px. Se actualizó para los cambios: espacio duro, orden de la
  tabla de gasto, tramos de paralización, rangos del dengue, año por defecto, orden de Precios con las series en revisión,
  pie de Agro y la marca quitada de pérdidas.
- `scripts/test_contrato.py`: OK (29 archivos).
- `scripts/test_dengue.py`: OK.
