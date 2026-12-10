# Tarea 26: zonas censales del INEI con nombre en el gráfico y el mapa de vulnerabilidad

Decisión: opción A (zonas censales). El hexágono de 350 m queda como detalle en «Personalizar».

## Decisiones acordadas

1. **Lugar de cada manzana:** el polígono residencial de OpenStreetMap que la contiene o, si no hay, el barrio más cercano a 500 m o menos.
2. **Zonas sin ningún lugar:** «Zona [número] de [distrito]».
3. **Alcance:** zonas y hexágonos, solo para la Ciudad de Piura. Las otras 25 localidades siguen en «un punto por localidad».
4. **Terreno:** al menos el 80 % de la población con ubicación (sin las 9999).
5. **Polígono:** cierre de 10 m. Simplificación: se acordó 3 m y se usó 5 m (ver la sección 1).
6. **«Un punto por»:** zona censal (por defecto), detalle con hexágono de 350 m o localidad.

## 1. Construcción (`scripts/zonas_censales.py`)

- **Indicadores por zona:** suma de numeradores y denominadores de todas sus manzanas, incluidas las dispersas (código 9999).
- **Polígono:**
  - unión de las manzanas de la cartografía 2025, sin las «extensas» (aeropuerto, campus);
  - cierre de 10 m para tapar las calles;
  - relleno de huecos interiores menores de 2.500 m² y descarte de piezas menores de 300 m²;
  - simplificación a 5 m.
- **Peso de `docs/data/zonas_censales.json`:** **374 KB, unos 85 KB comprimido** (GitHub Pages lo sirve comprimido). Con 3 m pesaba 520 KB; con 5 m los bordes siguen las manzanas sin deformarse (ver las capturas).
- **Nombre:** el lugar de OpenStreetMap con más población de la zona: «[lugar] y alrededores». Si se repite, «[1.º] y [2.º]»; si aún se repite, con «(zona N)». Sin lugar, «Zona [número] de [distrito]».
- **Búsqueda por barrio:** cada zona guarda además los barrios de OpenStreetMap que caen dentro de ella (a 50 m). El buscador los encuentra aunque no le den el nombre.
- **Lluvia:** promedio de sus manzanas ponderado por población (las 9999 no tienen ubicación).
- **Terreno:** promedio ponderado si las manzanas con dato reúnen el 80 % de la población con ubicación. Va en `terr` y no en `t`, porque `t` es la clave del indicador «Sin refrigeradora». Ese choque borraba el terreno y se corrigió.
- **Tabla para revisar a mano:** `privado/zonas_nombres.csv` (zona, distrito, nombre, población y los 3 lugares con más población, con su población).

## 2. Cifras de control

| | |
| --- | --- |
| Zonas en la Ciudad de Piura | **136**: Piura 38, Castilla 60, Veintiséis de Octubre 38. De ellas, 128 tienen polígono; las 8 restantes solo tienen manzanas dispersas (1.604 personas, sin ubicación ni lluvia) |
| Población por zona | mínima **9**, mediana **3.925**, máxima **15.349** |
| Población total | **542.373**, igual al total de los tres distritos en el Excel del INEI (hoja POBLACIÓN). Lo verifica una aserción del script |
| Población recuperada (manzanas 9999) | **39.567** personas, que antes quedaban fuera de los puntos |
| Nombres | 88 «[lugar] y alrededores»; **25 repetían el primer lugar** y se resolvieron con el segundo; 5 necesitaron además el número de zona (Ejidos de Huan ×3, Las Mercedes, UPIS La Flor de Piura); 18 sin lugar («Zona N de distrito») |
| Con dato de terreno | 21 zonas |

**«Los Rosales de Miraflores»:** es un punto de barrio de OpenStreetMap en Castilla, pero las manzanas de alrededor quedan más cerca de otros barrios, así que no da nombre a ninguna zona. Cae dentro de **«La Primavera 3ª Etapa y alrededores»**. El buscador la sugiere así: «La Primavera 3ª Etapa y alrededores · incluye Los Rosales de Miraflores».

## 3. Mapa y gráfico

- **Mapa:**
  - polígonos de zona que siguen el trazado de las manzanas, sin pintar el aeropuerto, el río ni áreas vacías;
  - bordes blancos finos y los mismos colores del gráfico (rojo, gris, marino);
  - globo con nombre, distrito, población y los dos valores del gráfico;
  - zoom al distrito elegido (recortando el 10 % de zonas más alejadas) y acercamiento a la zona seleccionada si el mapa está lejos;
  - contorno de terreno en ese eje.
- **Gráfico:** una pelotita por zona, con tamaño según la población. Se mantienen el corrimiento de ±1 %, la transparencia (0,5, y 0,3 con selección), el marino del seleccionado, la etiqueta con línea guía y el resaltado enlazado con el mapa.
- **Protección:** si una combinación no deja puntos, el gráfico dice «No hay datos para esta combinación». Antes el eje quedaba con un mínimo infinito y la página se colgaba.

## 4. Controles

- **Fuera de «Personalizar»:** solo la pregunta, el distrito y el buscador de zonas.
- **Dentro de «Personalizar»:** año de la lluvia, un punto por, **un solo «Eje horizontal»** (lluvia, indicadores, terreno, tamaño) y eje vertical. Se quitó el segundo selector de eje y el de localidad. Con un punto por localidad, las opciones de terreno quedan desactivadas.
- **Concordancia:** «las zonas… más bajas que su entorno», «entre ellas», «muy pocas zonas».

## 5. Método

- **Nota del gráfico:** qué es una zona censal (con definición), que incluye las 9999, cómo se nombra y por qué la lluvia se repite.
- **«Fuentes y método»:** un párrafo nuevo, «Zonas censales en el gráfico de puntos y su mapa». El de hexágonos queda como detalle.

## 6. Pruebas

`test_pagina.py` pasa completa (10 pestañas a 1280 y 375 px). El control nuevo revisa:
- la unidad por defecto y los 128 puntos con su lluvia real;
- que la población de las zonas sea igual al total de los distritos;
- la nota con las 9999 y un solo «Eje horizontal»;
- que no esté el selector de localidad;
- el buscador por barrio («Rosales de Mira» → la zona que lo incluye), la selección en el gráfico, la leyenda y el mapa;
- el clic para seleccionar y quitar;
- el filtro de Castilla;
- el terreno desde el eje único («zonas de 136») y que la pregunta guiada vuelva a la lluvia.

## Capturas

`privado/capturas_tarea26/`:
- `zonas_{1280,375}.png`: gráfico y mapa con «La Primavera 3ª Etapa y alrededores» seleccionada;
- `mapa_{1280,375}.png`;
- `sugerencias_{1280,375}.png`.

## Pendiente

- Revisar a mano `privado/zonas_nombres.csv`.
- Sin push.
