# Avance de la ronda 14 (11/12/2026)

Commits locales, sin push: `dbf1d15` (punto 1), `e3aec19` (2), `e3190ba` (4), `ab2a54e` (3) y el de este archivo (5).
Pruebas al cierre: `test_pagina.py` (9 pestañas a 1280 y 375 px), `test_contrato.py` (29 archivos) y `test_dengue.py`: todas OK.
Capturas en `privado/capturas_tarea14/` (no se suben al repositorio).

| Punto | Estado | Qué se hizo y por qué | Capturas |
| --- | --- | --- | --- |
| 1a. Globo del mapa de hexágonos dentro del mapa | Resuelto | Se abre a la izquierda o a la derecha según el lado del mapa y se corrige si toca cualquier borde; texto con ancho máximo. Probado en los 4 bordes. | `1a_bordes.png`, `1a_{izq,der,arriba,abajo}.png` |
| 1b. Rojos que se veían malva | Resuelto (opción B) | La transparencia mezclaba el rojo con blanco y daba malva. Ahora los hexágonos van opacos y las pocas viviendas se muestran con un hexágono más chico (4 tamaños). La opción A (transparencia más baja) seguía viéndose malva. | `1b/comparacion_1280.png`, `1b/comparacion_375.png` |
| 1c. Mapa fijo al desplazarse | Resuelto | En PC (≥1024 px) el mapa queda fijo bajo la barra de controles; la leyenda flotante pasó arriba a la derecha para no tapar sectores. | `1c_*`, `p1_vulnerabilidad_{1280,375}.png` |
| 1d. Reparto solo con rangos | Resuelto | La lista del reparto muestra rangos («25–50 %») en lugar de etiquetas, salvo en vistas de número o magnitud. | `p1_vulnerabilidad_*.png` |
| 2. Terreno por zona censal | Parcial | «Zonas bajas» (% de viviendas en manzanas ≥0,5 m más bajas que su entorno a 500 m) y «Pendiente», por zona; gris «Sin dato de terreno»; contorno visible. Parcial por cobertura: solo hay curvas de nivel para 21 de 136 zonas (15 % de las viviendas). Para el resto se necesitan curvas más amplias o el MDT de Hidráulica de la UDEP. El GLO-30 (30 m) se descartó: error medio de 1,22 m en la altura relativa y 77 % de acuerdo en la clasificación (`mantenimiento/terreno_cobertura.md`). | `p2_{baja,pend}_{1280,375}.png`, `p2_comparacion.png` |
| 3. Lluvia y localidades alrededor de «mi zona» | Resuelto | Buscador a lo ancho con «Usar mi ubicación»; ficha con frase y dos barras de posición (raya = toda la ciudad: censo para el indicador, promedio ponderado por viviendas para la lluvia); zona de ejemplo = la de más viviendas del cuadrante destacado; gráfico y mapa a la misma altura, zona resaltada en los dos y mapa encuadrado en ella y sus vecinas; «promedio de las zonas» en las líneas; línea visible sobre las celdas de ~5 km e «igual que otras N zonas»; nota plegable «Cómo leer este gráfico»; en el celular: buscador, ficha, mapa, gráfico. Se mantienen la sincronía, Preguntas, Personalizar, el Niño y la nota de no causalidad. | `p3_vulnerabilidad_{1280,375}.png`, `boceto3/` |
| 4. Una pestaña «Dengue y salud» | Resuelto | Situación (tarjetas, curva semanal, mapa y top 5), capacidad (camas, ocupación, hospitalizados) y vacunación. Un solo mapa Leaflet con rangos fijos, selector de año (abre en 2026, semanas 1 a N) y capa de establecimientos con camas apagada por defecto. `#salud` lleva a Capacidad y `#vacunacion` a Vacunación; el menú y los botones «Siguiente» se actualizaron. | `p4_dengue_{1280,375}.png` |
| 5. Fuentes de salud más recientes | Resuelto (solo investigación) | `mantenimiento/fuentes_salud_recientes.md`. La sala diaria del CDC trae los 59 distritos, pero solo acumulados y en una página de ~19 MB. Camas (REUNIS) y vacunación (REUNIS, por distrito priorizado) están en tableros Tableau sin descarga. Por la regla de no usar endpoints internos de tableros, no se automatizó nada. Recomendación: captura manual con fecha visible y pedido de datos abiertos a DGOS/OGEI. | — |

## Decisiones pendientes para Germán

- Punto 5: ¿se adopta alguna fuente (captura manual de vacunación desde REUNIS, copia diaria de la sala del CDC) o se espera la respuesta a los pedidos de datos?
- Punto 2: ¿se pide el MDT de Hidráulica de la UDEP para cubrir las 115 zonas sin dato de terreno?
