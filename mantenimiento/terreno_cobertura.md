# Terreno: cobertura actual y prueba de un modelo satelital (ronda 14, punto 2; 11/12/2026)

## Qué cubren hoy los datos de terreno

- **Fuente:** curvas de nivel del núcleo Piura–Castilla (CurvasPIU), una curva por cada metro de altura. Las entregó la UDEP.
- **Área:** solo el norte de la ciudad, entre 5,097° y 5,186° S y entre 80,665° y 80,610° O. El área donde se puede calcular la altura mide unos 47 km².
- **Manzanas:** tienen dato 974 de las 5096 manzanas de la Ciudad de Piura.
- **Zonas censales:** tienen dato 21 de las 136. Se exige que las manzanas con dato reúnan al menos el 80 % de la población de la zona. Esas 21 zonas suman 21 622 de las 148 591 viviendas, el **15 %**:

  | Distrito | Zonas con dato |
  | --- | --- |
  | Piura | 17 |
  | Veintiséis de Octubre | 3 |
  | Castilla | 1 |

- **Lo que queda fuera:** el centro de Piura, casi todo Castilla y la mayor parte de Veintiséis de Octubre.

## Qué haría falta para cubrir toda la ciudad

Hay dos opciones, en este orden:

1. **Curvas de nivel más amplias**, con el mismo formato (una curva por metro) y que cubran Castilla, el centro y el sur de la ciudad. Se pueden pedir a Germán o a la UDEP. El script `scripts/terreno_curvas.py` las procesa sin cambios: basta reemplazar el archivo `data/raw/topografia/CurvasPIU.gpkg` y volver a correr ese script y `scripts/zonas_censales.py`.
2. **El modelo digital de terreno del equipo de hidráulica de la UDEP**, si cubre la ciudad completa. Lo ideal es un modelo de terreno desnudo (sin edificios ni árboles) con celdas de 5 m o menos. Haría falta adaptar el primer paso del script para que lea una grilla en lugar de curvas; el resto se mantiene igual.

## Modelo satelital de 30 m: error frente a las curvas

**Datos usados:** Copernicus GLO-30 (Agencia Espacial Europea), hoja S06 W081, descargada el 11/12/2026 de su copia pública en AWS. Se comparó contra la superficie de las curvas en los 51 734 puntos de 30 m donde coinciden las dos fuentes. El script está en `privado/terreno/comparar_glo30.py`.

| Medida | Resultado |
| --- | --- |
| Altitud: diferencia media (GLO-30 menos curvas) | +1,15 m (mediana +0,64 m) |
| Altitud: error absoluto medio | 1,55 m |
| Altitud: percentil 90 del error absoluto | 3,67 m |
| Altitud: correlación | 0,95 |
| Altura relativa a 500 m: error absoluto medio | 1,22 m (2981 puntos al azar) |
| Altura relativa a 500 m: percentil 90 del error | 2,69 m |
| Altura relativa a 500 m: correlación | 0,77 |
| «Más bajo que su entorno» (0,5 m o más por debajo): coinciden | 77 % de los puntos |
| De los puntos bajos según las curvas, GLO-30 también los marca bajos | 72 % |

**Conclusión: GLO-30 no sirve para reemplazar las curvas en el indicador «Zonas bajas».**

- **Error frente al umbral:** el error típico de la altura relativa (1,2 m) es más del doble del umbral que define una manzana baja (0,5 m).
- **Puntos bajos perdidos:** GLO-30 no marca 3 de cada 10 de los puntos que son bajos según las curvas.
- **Origen del error:** GLO-30 mide la superficie (techos y árboles incluidos), no el suelo. Por eso sale en promedio 1 m más alto, y más en las zonas con edificios.

**Para qué sí podría servir:** para la altitud general (correlación de 0,95), por ejemplo para distinguir la parte alta de la parte baja de la ciudad, pero no para encontrar hondonadas de pocos metros.
