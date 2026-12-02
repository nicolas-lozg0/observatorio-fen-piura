# Tarea 22: terreno desde las curvas de nivel (paso A2, piloto)

Sigue a la Tarea 21: el gráfico de puntos por sector de la pestaña Vulnerabilidad suma el terreno como eje horizontal.

## 1. Curvas excluidas (control en `privado/terreno/anomalia_curvas.md`)

- **Control general de todo el archivo** (105.063 elementos): se buscaron geometrías repetidas con ELEV distinto (Hausdorff menor de 0,5 m). No hay duplicados exactos con el mismo ELEV. Hay dos grupos de copias, **44 elementos en total**, y se excluyen sin corregir valores:
  - **Línea de 8,7 km rotulada de 1 a 26 m** (26 copias). Al principio parecían ser de 1 a 21 m: las copias de 22 a 26 m estaban escondidas entre cientos de tramos reales. Son tramos rectos al oeste de la carretera Piura–Curumuy, probablemente el borde del levantamiento. El punto de Ejidos de Huan era solo su centro geométrico.
  - **Fragmento de 5,5 m rotulado de 35 a 52 m** (18 copias), junto al río. A menos de 15 m solo hay curvas reales de 33 y 34 m.
- **Las curvas de 22 a 32 m son reales:** siguen el cauce del río Piura y zonas bajas de la ciudad.
- **Capturas sobre OpenStreetMap y satélite:** `privado/terreno/anomalia_curvas_osm.png` y `anomalia_curvas_satelite.png`.
- **Reproducible:** `scripts/terreno_curvas.py` repite la búsqueda cada vez y tiene una autocomprobación.

## 2. Cálculo

- **Superficie:** TIN (triangulación de Delaunay sobre 764.879 vértices, curvas simplificadas a 1 m), en una grilla de 10 m.
- **Regla de los 250 m:** una celda tiene dato solo dentro de la triangulación y a no más de 250 m de una curva; fuera de eso no se extrapola. El 90 % de las manzanas del rectángulo está a menos de 29 m de una curva, así que la regla solo descarta los bordes sin curvas (con 100 m quedarían casi las mismas).
- **Por manzana:**
  - altitud en el centroide;
  - pendiente media (%) de las celdas dentro de la manzana;
  - altura relativa = altitud menos la mediana del terreno a 300 m y a 500 m a la redonda, si al menos la mitad del círculo tiene dato.
- **Por sector:** promedio ponderado por población, solo si las manzanas con dato reúnen al menos el 80 % de su población.
- **Cobertura después de la exclusión:** **974 manzanas** (de 1.053 dentro del rectángulo del archivo y 5.096 de la Ciudad de Piura) y **126 sectores de 599**. En el gráfico entran 101, porque 25 tienen menos de 30 viviendas en la base de «sin desagüe».

### 300 m frente a 500 m

| | 300 m | 500 m |
| --- | --- | --- |
| Altura relativa por manzana, percentiles 5 / 25 / 50 / 75 / 95 | −1,0 / −0,2 / 0,0 / +0,7 / +2,0 m | −1,3 / −0,5 / 0,0 / +1,0 / +3,6 m |
| Manzanas por debajo de su entorno | 33 % | 39 % |

- **Correlación entre los dos radios:** 0,89 por manzana y 0,90 por sector.
- **Diferencias:** cambian de signo 152 de 974 manzanas, y de tercil 25 de 126 sectores. La diferencia mediana es de 0,3 m.
- **Elegido, 500 m:** con 300 m el rango es angosto, cerca de la precisión de curvas cada 1 m. Los dos quedan en los datos (`rel300` y `rel500`).

### Validación

| Punto | TIN | SRTM 30 m (satélite) |
| --- | ---: | ---: |
| UDEP (campus) | **33,8 m** (se esperaban ~33) | 39 m |
| Ejidos de Huan | 46,1 m | 51 m |
| Río Piura, frente a Los Ejidos | 32,9 m | 37 m |
| Los Ejidos del Norte | 33,0 m | 35 m |

SRTM da entre 2 y 5 m más porque mide la superficie, con techos y árboles. El orden entre los puntos coincide.

## 3. Página

- **Selector «Eje horizontal»:** lluvia del año del mapa, altura relativa o pendiente. Con terreno solo se muestran los sectores con dato. Elegir terreno fija la Ciudad de Piura, y elegir otra localidad vuelve a la lluvia.
- **Color y cuadrante:** con terreno, el color es la lluvia del año (de claro a oscuro). El cuadrante destacado de altura relativa es «más bajo que su entorno y con más [indicador]», a la izquierda; la pendiente no tiene cuadrante.
- **Mapa:** el de lluvia de al lado se acerca a la zona cubierta y dibuja su contorno punteado.
- **Nota:** «Terreno disponible solo para el norte de Piura: 126 sectores de 599 de la Ciudad de Piura tienen dato…». CHIRPS, altura relativa y pendiente llevan definición con subrayado punteado.
- **Fuentes y método:** párrafo nuevo, «Terreno: altura relativa y pendiente».
- **Hallazgo (2017, sin desagüe):** en los sectores más bajos que su entorno, sin desagüe tiende a ser *más bajo* (relación débil). Con la pendiente, a más pendiente, más sin desagüe.
- **Datos:** `docs/data/terreno_sectores.json` (25 KB). La grilla (`data/procesado/terreno_grilla.npz`) y la tabla por manzana (`terreno_manzana.csv`) no se publican.

## 4. «Zonas a mirar» (no publicado)

- **Con terciles, como se planteó** (`privado/terreno/zonas_a_mirar_terciles.md`): solo **3 sectores** cumplen las tres condiciones. Los terciles no funcionan bien aquí:
  - casi todos los sectores del norte tienen 0 % sin desagüe, así que el corte del tercil alto es **0,8 %** y «Los Cocos del Chipe» (1 %) cuenta como vulnerable;
  - la lluvia de 2017 tiene solo 9 valores distintos entre 101 sectores, así que el tercil alto equivale a «las dos celdas más lluviosas».
- **Alternativa con cortes fijos** (`privado/terreno/zonas_a_mirar_cortes_fijos.md`): sin desagüe por encima de 50 % (la regla de «sector crítico» del mapa), altura relativa por debajo de 0 m y lluvia de 2017 en el tercil alto. Cumplen las tres **Fundo La Victoria** (89 % sin desagüe, −1,4 m) y **La Providencia** (90 %, −0,8 m). Avenida Dos Pista Este (100 %, −1,1 m) cumple dos. La tabla lista los 15 sectores críticos, con el porqué de cada uno.

## 5. Corrimiento frente a beeswarm (por elegir)

- **Capturas:** `privado/capturas_tarea22/lluvia_corrimiento_{1280,375}.png` y `lluvia_enjambre_{1280,375}.png`. El beeswarm se ve con `?separar=enjambre` en la dirección; es temporal y se quita cuando elijas.
- **Beeswarm:** separa todos los puntos, pero en las filas llenas (100 % sin desagüe) los empuja muy lejos de su valor: puntos con unos 750 mm aparecen hasta en 1.500 mm. Falsea el eje horizontal justo donde hay más sectores.
- **Corrimiento de ±1 %:** nunca mueve un punto más de 1 % del eje, pero deja columnas apiladas.

## Capturas del paso

- `privado/capturas_tarea22/terreno_rel_1280.png` y `terreno_rel_375.png`: altura relativa, con el contorno en el mapa.
- `terreno_pend_1280.png`: pendiente.
- Las de corrimiento y beeswarm de la sección 5.

## Pruebas

`test_pagina.py` pasa completa. Tiene un control nuevo de terreno:
- solo sectores de la Ciudad de Piura con dato;
- la nota de cobertura con «de 599»;
- el contorno en el mapa;
- el titular de «más bajos que su entorno»;
- que elegir otra localidad vuelva a la lluvia y quite el contorno.

## Pendiente

- Elegir entre corrimiento y beeswarm, y quitar el interruptor temporal.
- Decidir los cortes de «zonas a mirar» antes de publicar nada.
- Sin push.
