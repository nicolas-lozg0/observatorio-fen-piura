# Tarea 25: gráfico de puntos con mapa enlazado (Vulnerabilidad) y Agro reorientado a El Niño

## Parte 1. Vulnerabilidad: gráfico de puntos más usable y con mapa

**Decisiones**
- El año pasa a la fila de controles.
- Con un punto por sector, el mapa de franjas de lluvia se reemplaza por el de hexágonos; vuelve con un punto por localidad.
- El filtro de distrito solo aplica a la Ciudad de Piura; las otras localidades se eligen en «Personalizar».
- Cada hexágono lleva el mismo color que su punto.
- El buscador tiene lista propia con teclado.
- Un clic o toque selecciona un sector; otro clic o Esc lo quita.

**Qué se hizo**
- **Controles principales:** Distrito (Todos, Piura, Castilla o Veintiséis de Octubre), Buscar sector y Año. El distrito filtra los puntos, el mapa y las sugerencias.
- **Buscador:** al escribir «Ana Ma» sugiere «cerca de Urbanización Quinta Ana María» bajo «Piura».
  - Hasta 8 sugerencias, agrupadas por distrito y sin «Sector».
  - Los nombres repetidos en un mismo distrito llevan «(2)», «(3)», ordenados por población.
  - Se maneja con flechas, Enter y Esc.
- **Selección:** con el buscador, con un clic en un punto o en un hexágono. El seleccionado va en marino, más grande y encima, con su nombre en el gráfico y en el mapa. La leyenda dice «● [nombre] (seleccionado)».
- **Rótulo del seleccionado:** si no cabe al costado, va arriba o abajo del punto, y si es más ancho que el gráfico se acorta con «…».
- **«Personalizar»:** un punto por sector o localidad, eje horizontal (lluvia, altura relativa o pendiente), localidad, ejes libres y color por provincia.
- **Mapa enlazado:** al lado del gráfico en PC (60/40) y debajo en el celular. Usa el mismo `mapaBase` de Leaflet.
  - **Colores:** hexágonos de 350 m con los del gráfico (rojo, gris, marino; en el eje de terreno, la escala de la lluvia).
  - **Enlace en los dos sentidos:** pasar el cursor por un punto resalta su hexágono y al revés.
  - **Zoom:** se ajusta a la ciudad (sin el 3 % de sectores más alejados) o al distrito elegido, y lleva al seleccionado si queda fuera de la vista.
  - **Terreno:** en ese eje, el contorno punteado de la zona con curvas va en este mapa.
- **Se mantiene** el corrimiento de ±1 %, la transparencia, el marino y la nota de método. La cuenta de «sectores omitidos» ya no mezcla los que no tienen terreno.
- **Corrección:** al volver a «un punto por localidad», el mapa de franjas (que estuvo oculto) se reencuadra y se rotula de nuevo.

**Capturas** (`privado/capturas_tarea25/`): `vul_lluvia_{1280,375}.png` y `vul_rel_{1280,375}.png`, con la Quinta Ana María seleccionada.

## Parte 2. Agro: ¿cuánto del agro de Piura está expuesto a El Niño y qué tan grande fue el golpe la última vez?

**Datos:** `piura_agro_2018_2026may_v2.csv`, con `en_vbp` y el valor de la producción.
- **Totales de control:** vuelven a cuadrar (111,7; 129,6; 127,1 y 118,5 mil ha).
- **Copias exactas:** 9 (antes eran 15).
- **Valor:** solo cultivos con `en_vbp = SI`.

**Decisiones**
- Meses de lluvia: enero a abril.
- Precios constantes de 2022.
- «Qué está en juego»: valor de 2025 a precios corrientes.
- Pérdidas: solo octubre de 2024 marcado como «causa por verificar».
- Mapa con tres variables; la tarjeta del Resumen, con las hectáreas en el campo.

**Estructura nueva de la pestaña** (la portada de la sección es «¿Cuánto del agro de Piura está expuesto a El Niño?»):
1. **Lo que hay en el campo cuando llueve:** **235.606 ha** en abril, el mes pico de lluvias (promedio 2019–2025). Área apilada por mes (transitorios, semipermanentes, permanentes, pastos), la línea punteada de 2026 (hasta mayo) y los meses de lluvia sombreados.
2. **Lo que dejó el Niño costero 2023:** **9.188 ha** perdidas en la campaña 2022-23.
   - **Pérdidas mensuales de 2018 a hoy:** el pico de abril de 2023 (5.847 ha) va anotado y octubre de 2024 lleva «causa por verificar».
   - **Por cultivo:** maíz amarillo duro, plátano, algodón…
   - **Por provincia:** Piura, Morropón, Huancabamba…
   - **Valor a precios de 2022:** 2023 quedó **unos 141 millones de soles (−4,5 %)** por debajo del promedio de 2022 y 2024; con precios de 2019–2022, 131 millones. Bajaron sobre todo limón (−107), mango (−71) y algodón (−47); subieron frijol caupí, plátano y vid.
   - **Advertencia:** no todo es atribuible a El Niño, y no se usan toneladas porque la caña para etanol domina el total.
3. **Qué está en juego:** los 10 cultivos de mayor valor en 2025 (toda la producción: 4.665 millones de soles), encabezados por vid, mango, arroz, caña para etanol, limón y plátano. **Los 10 cumplen la regla «en el campo en meses de lluvia»** (superficie de enero a abril de al menos la mitad de su máximo del año), así que no hay nada que separar y la nota lo dice.
4. **Por distrito:** selector entre hectáreas en el campo en abril, pérdidas de 2022-23 y valor de la producción de 2025, en cinco grupos con el mismo número de distritos. Reemplaza el mapa de «variación frente al promedio».
5. **Detalle** (colapsado): siembras de transitorios por campaña como línea que no arranca en cero, la tabla de cultivos, la tabla por distrito y «Cómo se calcula».

- **Lo que se quitó:** las barras de siembras y las líneas de superficie verde como piezas principales.
- **Pie de cada tarjeta:** «Fuente: MIDAGRI-SIEA (base procesada por BCRP Sucursal Piura), datos a 05/2026 · Cómo se calcula».
- **Término nuevo con definición:** precios constantes.
- **Resumen:** «Unas 236 mil hectáreas de cultivos están en el campo en abril, el mes pico de lluvias», con el golpe de 2023 en la línea de abajo.

**Capturas:** `agro_{1280,375}.png`, `agro-campo_375.png`, `agro-nino_375.png`, `agro-juego_375.png` y `resumen_agro_{1280,375}.png`.

## Pruebas

- `test_agro.py`: limpieza, totales de control, pico en abril (entre 230 y 240 mil ha), golpe negativo y estable con las dos bases, y marca en 2024-10.
- `test_pagina.py`: OK con 10 pestañas a 1280 y 375 px.
  - **Controles nuevos:** sugerencias agrupadas y sin «Sector»; selección por el buscador, por clic y otro clic que la quita; nombre en el mapa; filtro de distrito; contorno de terreno en el mapa de sectores; Agro con 4 paneles y su pie; «Meses de lluvia», «Niño costero 2023» y «causa por verificar»; golpe con su advertencia; 10 cultivos; selector del mapa con 3 variables; tarjeta del Resumen.
  - **Carrera intermitente corregida:** el control del Resumen ahora espera a que carguen los datos de ríos.

## Pendiente

- Revisión. Sin push.
