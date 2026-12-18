# Análisis con el Mapa de Pobreza 2018 del INEI (ronda 16, 17/12/2026)

Pedido del Prof. Germán Vega: aplicar el análisis usando el Mapa de Pobreza 2018 del INEI. Todo lo que sigue se calculó con
los microdatos oficiales y se puede rehacer con `scripts/mapa_pobreza_2018.py`.

## Resumen

1. **Nivel de los datos:** el resultado más fino que se puede unir a nuestros datos es el **distrito**. El INEI entrega cada
   hogar del Censo 2017 con su distrito y su conglomerado del marco censal, pero sin zona ni manzana, y el conglomerado no
   tiene cartografía pública.
2. **Réplica exacta:** con las 300 simulaciones del INEI se recalculó la pobreza de Piura y de sus 8 provincias y 65
   distritos. Los 74 intervalos coinciden con los publicados (diferencia de 0,1 puntos como máximo). Piura: **27,2 %** (24,7 a
   29,8 %); urbana 21,3 % y rural 49,6 %.
3. **Pobreza 2018 frente a carencias 2025:** en las 26 localidades urbanas, las de distritos más pobres en 2018 siguen siendo
   las de más carencias en 2025 (correlación de rangos de +0,77 con un índice de 10 carencias; intervalo bootstrap de 0,50 a
   0,91). De las 9 localidades con más pobreza urbana en 2018, 8 están también entre las 9 con más piso de tierra en 2025.
4. **Modelo del INEI aplicado al Censo 2025 (iii):** **no es posible** con lo que hay. El INEI publica qué variables eligió
   su modelo, pero no los coeficientes; 29 de las 108 son registros administrativos de 2017-2018 y la mayoría de las de hogar
   (empleo, educación del cónyuge, tipo de hogar) no están en los tabulados del Censo 2025. Se podría reestimar con la ENAHO
   que trae el paquete, pero aplicarlo a tabulados tiene el sesgo por agregación de la nota de factibilidad.
5. **Publicado en la página:** un panel en Vulnerabilidad, rotulado «Pobreza monetaria 2018, INEI (Censo 2017)», con el mapa
   distrital, el cruce con la lluvia del Niño 2017 y la tabla de las 26 localidades.

## Aclaraciones (18/12/2026)

**¿Qué son los 74 intervalos, si Piura tiene 65 distritos?** Son 74 unidades: 1 departamento, 8 provincias y 65 distritos,
todas con su intervalo de 95 % en el Anexo 2 de la publicación del INEI (pp. 141 a 143). De los 65 distritos, 28 no tienen
cifra propia: el INEI los publica en 11 grupos de 2 a 4 distritos vecinos, y cada distrito agrupado lleva la cifra y el
intervalo de su grupo. Por ejemplo, Sullana, Bellavista y Salitral comparten 19,4 %. Por eso, de las 74 cifras solo 57 son
distintas (1 + 8 + 37 distritos con cifra propia + 11 grupos). La réplica compara las 74, una por unidad.

**¿A qué nivel se calculó la correlación de +0,77, con cuántas unidades y con qué carencia?**

- **Nivel:** las **26 localidades urbanas** del Censo 2025 que tiene el observatorio (n = 26), no los 65 distritos.
- **Pobreza:** a cada localidad se le asigna la pobreza **urbana** 2018 de su distrito. Para la Ciudad de Piura se usa el
  promedio ponderado de Piura, Castilla y Veintiséis de Octubre (14,1 %).
- **Carencia:** un **índice de 10 carencias**. Es el promedio de los 10 indicadores estandarizados: sin desagüe por red
  pública, sin agua por red pública, piso de tierra, paredes precarias, techos precarios, cocinan con leña, carbón o bosta,
  sin teléfono celular, no sabe leer ni escribir, sin educación superior completa y sin EsSalud ni seguro privado (claves `a`,
  `b`, `h`, `i`, `q`, `t`, `x`, `le`, `an`, `z` de `docs/data/censo_piura.json`).
- **Medida:** Spearman, +0,77 (intervalo bootstrap de 0,50 a 0,91). La carencia sola que más se le parece es el piso de
  tierra (+0,78).
- **Pobreza total:** con la pobreza total del distrito, en vez de la urbana, la correlación baja a +0,65.

**¿Qué localidades rompen el patrón?** Se ordenaron las 26 localidades por pobreza urbana 2018 y por el índice de carencias
2025 (puesto 1 = la más pobre o con más carencias). Las que más se apartan, a 5 puestos o más:

| Localidad | Pobreza urbana 2018 (puesto) | Índice de carencias 2025 (puesto) | Lectura |
| --- | --- | --- | --- |
| Nuevo Sullana | 18,6 % (18.°) | 3.° | **Más carencias que su pobreza.** Hereda la cifra del distrito de Sullana, que comparte grupo con Bellavista y Salitral, pero el 97 % de sus viviendas no tiene agua por red pública. Es el caso más claro de que el promedio distrital esconde la periferia |
| Huancabamba | 14,2 % (25.°) | 17.° | **Más carencias que su pobreza.** Su pobreza urbana es baja, pero la del distrito es 43,5 %; la localidad está a medio camino |
| Los Órganos | 15,6 % (22.°) | 15.° | **Más carencias que su pobreza.** Lleva la cifra del grupo de Talara (4 distritos) y el 36 % de sus viviendas no tiene agua por red pública |
| San Lucas (Colán) | 29,7 % (9.°) | 4.° | Algo más de carencias que su pobreza (5 puestos) |
| Tambogrande | 34,0 % (3.°) | 13.° | **Menos carencias que su pobreza.** Es la tercera localidad más pobre en 2018, pero queda en la mitad de la tabla en carencias |
| Chulucanas | 27,2 % (11.°) | 19.° | **Menos carencias que su pobreza.** Lleva la cifra del grupo con Buenos Aires y Morropón |

Las otras 20 localidades se apartan 4,5 puestos o menos. Las tres que tienen más carencias de lo esperado llevan una cifra de
pobreza de grupo o de un distrito mucho más grande que la localidad. Por eso conviene leer la tabla del panel con la nota de
que la pobreza 2018 es del distrito, no de la localidad.

**Panel de Vulnerabilidad:** no cambia ninguna cifra. El panel no muestra la correlación ni el índice; solo muestra la pobreza
2018 por distrito, el cruce con la lluvia y la tabla de las 26 localidades, que no cambian con estas aclaraciones.

## 1. Los archivos (código 676, módulos 1487 a 1489)

Descargados de `http://proyectos.inei.gob.pe/iinei/srienaho/descarga/STATA/676-ModuloNNNN.zip` a
`data/raw/mapa_pobreza_2018/` (fuera del repositorio; 1 GB entre zip y rar). Todos traen el sufijo `_20` (Piura).

| Módulo | Archivo | Qué trae | Tamaño |
| --- | --- | --- | --- |
| 1487 «Variables internas y externas» | `cpv_20.dta` (dentro de `cpv_20.rar`) | Los 491 942 hogares del Censo 2017 de Piura con 1270 variables: identificadores, área, dominio, estrato, línea de pobreza y todas las variables candidatas del modelo, de hogar, de manzana (`mz_`), de conglomerado (`cong_`), de distrito (`ubi_`) y de registros administrativos | 1,9 GB sin comprimir (35 MB el rar) |
| 1487 | `enc_20.dta` | La ENAHO de Piura armonizada con el censo: 3285 hogares con el gasto per cápita (`gpcm`, `lgpcm`), las líneas, el factor y las mismas 1270 variables. Es la base con la que el INEI estimó el modelo | 13 MB |
| 1488 «Variables candidatas para modelos» | `variables_resumen_lasso_adaptado_20.dta` | Las 108 variables que eligió el LASSO para Piura, con una columna `peso` (todos positivos: parece la importancia de la variable, **no el coeficiente**) | 5 KB |
| 1488 | `valid_unida_20.dta` | Lista de 758 variables candidatas validadas (solo nombres) | 24 KB |
| 1489 «Resultados de la simulación» | `sim_20.dta` (dentro de `sim_20.rar`) | Por hogar: `idhogar`, `_ID` (1 000 000 + ubigeo), `_WEIGHT` (personas del hogar), `linea0` (línea de pobreza) y 300 simulaciones del gasto per cápita (`_YHAT1` a `_YHAT300`) | 610 MB sin comprimir (500 MB el rar) |

**Identificadores para unir con nuestros datos:**

| Código | ¿Está? | Se puede unir con |
| --- | --- | --- |
| Ubigeo del distrito (`idubigeo`) | Sí | Todo lo que tenemos por distrito: dengue, gasto, obras, agro, lluvia por distrito, límites |
| Área urbana o rural (`area`, en el censo) | Sí | Ámbito urbano de nuestras 26 localidades (aproximado: la parte urbana del distrito no es solo la localidad) |
| Conglomerado del marco 2017 (`mconglome`, 3252 en Piura) | Sí | Nada: no hay cartografía pública de conglomerados |
| Centro poblado, zona o manzana | **No** | — (las variables `mz_` son promedios de la manzana, sin código de manzana) |

## 2. Qué se calculó

`scripts/mapa_pobreza_2018.py` lee los dos `.rar` por partes, sin descomprimirlos en el disco, y aplica el mismo cálculo del
método ELL que usa el INEI: en cada simulación, pobreza = personas en hogares con gasto simulado menor que la línea ÷
personas; la estimación es el promedio de las 300 simulaciones y el intervalo, ±1,96 desviaciones estándar. Tarda 35 segundos.

- **Validación:** `data/pobreza_2018_inei.csv` trae los intervalos del Anexo N.° 2 del libro del INEI (págs. 141 a 143). El
  script se detiene si alguno de los 74 (departamento, provincias y distritos) difiere en más de 0,15 puntos. Hoy coinciden
  todos.
- **Distritos agrupados:** el INEI publica 28 de los 65 distritos de Piura en 11 grupos, porque solos no tenían precisión
  suficiente. El JSON y la página les dan la cifra del grupo, como en la publicación.
- **Área urbana y rural por distrito:** el INEI no la publica. Sale de unir `area` del censo por `idhogar`. Su error estándar
  es de 2 a 8 puntos: sirve para comparar, no para afirmar una cifra exacta por distrito.

### Resultados

| Ámbito | Pobreza 2018 | Intervalo de 95 % |
| --- | ---: | --- |
| Departamento de Piura | 27,2 % | 24,7 a 29,8 % |
| Urbano | 21,3 % | 18,4 a 24,2 % |
| Rural | 49,6 % | 45,5 a 53,6 % |

Provincias: Ayabaca 55,7 %, Huancabamba 49,2 %, Morropón 35,2 %, Sechura 28,1 %, Piura 23,0 %, Paita 22,5 %, Sullana 21,9 % y
Talara 15,6 %. Los distritos más pobres son de la sierra: Lagunas 68,0 % (56,0 a 80,0), Pacaipampa 67,2 %, Sapillica 62,0 %,
Frías 61,4 %, Sondorillo 55,0 % y Yamango 54,8 %. Los menos pobres: Lobitos 8,6 %, Piura 9,8 %, Arenal 14,9 % y Pariñas 15,5 %.

## 3. Cruces

### (i) Con la lluvia (65 distritos)

Correlación de rangos (Spearman) entre la pobreza 2018 y la lluvia acumulada de diciembre a junio por distrito (CHIRPS):
**+0,50 en el Niño de 2017** y −0,21 en el de 1998. En 2017, los distritos más pobres (sierra de Ayabaca y Huancabamba) también
estuvieron entre los de más lluvia; en 1998 la relación es al revés, aunque débil. 27 de los 65 distritos tenían en 2018 más pobreza que el
promedio de Piura y recibieron en 2017 más lluvia que la mitad de los distritos. Los de más lluvia: Sícchez, Santo Domingo,
Chalaco, Ayabaca y Santa Catalina de Mossa.

### (ii) Con las carencias del Censo 2025 (26 localidades)

Cada localidad urbana del Censo 2025 se comparó con la pobreza **urbana** 2018 de su distrito (para la Ciudad de Piura, el
promedio ponderado de Piura, Castilla y Veintiséis de Octubre: 14,1 %). Spearman, n = 26:

| Carencia 2025 (manzanas de la localidad) | Correlación con la pobreza urbana 2018 |
| --- | ---: |
| Piso de tierra | +0,78 |
| Sin internet fijo | +0,77 |
| Sin teléfono celular | +0,74 |
| No sabe leer ni escribir | +0,74 |
| Sin educación superior completa | +0,71 |
| Cocinan con leña, carbón o bosta | +0,70 |
| Sin refrigeradora | +0,58 |
| Sin EsSalud ni seguro privado | +0,56 |
| Sin desagüe por red pública | +0,49 |
| Basura sin recolector municipal | +0,42 |
| Paredes de material precario | −0,07 |
| Techos de caña, estera, triplay o paja | −0,16 |
| Sin agua por red pública | −0,33 |
| **Índice de 10 carencias** (promedio de valores estandarizados; solo para este análisis, no se publica) | **+0,77** (bootstrap: 0,50 a 0,91) |

**Respuesta:** sí, en general las localidades de los distritos más pobres en 2018 siguen siendo las de más carencias en 2025,
sobre todo en piso de tierra, conectividad, educación y combustible para cocinar. El agua y los materiales precarios no siguen
ese orden: hay localidades poco pobres con mucha falta de agua por red pública (ver «Aclaraciones»).

**No se pudo hacer por zona censal:** la pobreza 2018 solo llega al distrito. Dentro de la Ciudad de Piura solo hay 3
distritos, así que las 136 zonas censales quedan con apenas 3 valores de pobreza distintos.

## 4. (iii) ¿Se puede aplicar el modelo del INEI al Censo 2025?

| Pregunta | Respuesta |
| --- | --- |
| ¿El INEI publica las variables del modelo? | Sí: las 108 que eligió el LASSO para Piura (módulo 1488) |
| ¿Publica los coeficientes? | **No.** La columna `peso` es positiva en todas las variables, así que no es un coeficiente. Tampoco hay varianzas ni efectos de área |
| ¿Se podrían reestimar? | Sí: `enc_20.dta` trae la ENAHO con el gasto y las mismas variables. Con un MCO de `lgpcm` sobre las 108 se tendría un modelo parecido (no idéntico: falta la parte de efectos de área y de heterocedasticidad) |
| ¿Existen esas variables en los tabulados del Censo 2025 por manzana? | Pocas. De las 108: 29 son registros administrativos de 2017-2018 (RENAMU, ECE, Minsa, SIAGIE) que habría que volver a armar con años nuevos; 27 son promedios de manzana, conglomerado o distrito del censo 2017; las 52 de hogar incluyen empleo por rama, categoría del jefe, educación del cónyuge, tipo y tamaño de hogar y equipamiento, que nuestros tabulados no traen. Solo unas 10 tienen equivalente directo (materiales de la vivienda, seguro, combustible, celular e internet, algunos grupos de edad) |
| ¿Y con microdatos del Censo 2025? | Sería el camino correcto: reestimar con la ENAHO 2025 y aplicar hogar por hogar. Es lo mismo que recomienda la nota de factibilidad (`mantenimiento/factibilidad_pobreza.md`) |

**Veredicto:** no se construyó la estimación actualizada. Con los tabulados se repetirían los problemas de la nota de
factibilidad (sesgo por agregación de unos 4 puntos, variables que no existen o se miden distinto) y, además, faltarían la
mitad de las variables que más pesan en el modelo del INEI. Lo útil del paquete es la réplica oficial de 2018, que ya está en
la página.

## 5. Límites

- **Son datos de 2018, basados en el Censo 2017.** No miden la pobreza de hoy: entre 2018 y 2025 hubo la pandemia, el Niño
  costero de 2023 y cambios de precios. Así se rotula en la página.
- La pobreza urbana por distrito no es una cifra oficial del INEI; tiene errores de 2 a 8 puntos.
- La comparación con 2025 compara órdenes, no niveles: son años, fuentes (gasto frente a vivienda), ámbitos (parte urbana del
  distrito frente a manzanas de la localidad) y definiciones distintas.
- Los límites distritales de la página son de 2007: Veintiséis de Octubre va dentro de Piura (el mapa los colorea con el
  promedio ponderado; el globo muestra los dos).
- Condiciones de uso de los microdatos del INEI: no se publica nada por hogar ni por conglomerado; solo agregados por distrito,
  provincia y departamento, iguales a lo que el INEI ya publicó.

## 6. Qué se puede publicar

| Dato | ¿Publicar? |
| --- | --- |
| Pobreza 2018 por departamento, provincia y distrito (con los grupos del INEI) | Sí; ya está en la página |
| Pobreza urbana y rural por distrito | Solo como apoyo de comparación (tabla de las 26 localidades), con la nota de que no es una cifra oficial |
| Cruce con la lluvia y con las carencias 2025 | Sí, como frases generadas con los datos; sin índice |
| Índice de carencias | No (la página usa cada indicador por separado) |
| Estimación de pobreza 2025 con el modelo del INEI | No: no es posible con los datos de hoy |

## Archivos

- `scripts/mapa_pobreza_2018.py` (con prueba: `--prueba`) → `docs/data/pobreza_2018.json` (15 KB).
- `data/pobreza_2018_inei.csv`: grupos e intervalos publicados por el INEI (control).
- Página: panel `#pob18-panel` en Vulnerabilidad; comprobación en `scripts/test_pagina.py`.
- Datos de origen, fuera del repositorio: `data/raw/mapa_pobreza_2018/` (se pueden volver a descargar con las URL de arriba).
