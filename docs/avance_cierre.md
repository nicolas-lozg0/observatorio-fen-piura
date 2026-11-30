# Ronda de cierre: los 4 puntos de Germán (30/11/2026)

## Resumen en 5 líneas

1. **Canasta:** la caída de la parte del SISAP (−4,8 %) es real, por el azúcar, el arroz y el pollo. Hubo un error de datos en el aceite mayorista (la caja pasó a figurar como de 12 litros), ya corregido en el script. En los ajustes finales el azúcar pasó a estimarse con el IPC nacional, porque con el dato del SISAP la canasta cambiaba de mensaje: la tarjeta da **+3,1 %**, frente a +1,9 % habitual (ver «Ajustes finales»).
2. **Contra el IPC:** la diferencia con el IPC nacional de alimentos es de tendencia, no de nivel (azúcar +19,7 % frente a −20,9 %), y no hay IPC mensual de alimentos de Piura. Los gráficos de producto y de diésel ahora van en % acumulado, con el artículo en el título y la comparación con 2024 y 2025.
3. **Productos que faltan:** el pescado no se agrega (no hay fuente oficial con historial y descarga documentada), y azúcar, aceite y leche ya estaban. El SISAP no se puede automatizar: la guía manual está en `docs/actualizacion_local.md`.
4. **Stata:** el binscatter usa solo comandos básicos, se corrió con Stata SE 18 y sus puntos coinciden con Python (diferencia < 0,001). El paquete para Germán (PDF de 21 gráficos, resumen de pobreza de 1 página e infografía) está en `privado/para_german/`.
5. **Pruebas:** las tres pasan. Quedan pendientes la comparación del plátano con Lima (requiere exportar Lima a mano del SISAP) y la revisión en Safari.

## Decisiones acordadas antes de empezar

1. Tarjeta de la canasta: la cifra grande es la canasta completa estimada, (b); la parte cubierta por el SISAP va como cifra secundaria y el titular la explica.
2. Atípico: un precio diario más de 3 veces mayor o menor que la mediana del mismo producto en ±15 días. Un producto se excluye si cambia de unidad o de variedad sin empalme claro. Todo se corrige en el script, nunca a mano.
3. Plátano seda congo: comparar con Lima en el SISAP (exportación manual) y, si no se puede, con el IPC.
4. Pescado: si no hay una fuente con historial 2024-2026 y descarga documentada, no se agrega; solo queda el inventario.
5. Binscatter en Stata: `collapse (sum)` para los puntos y `regress … ibn.tramo, vce(cluster id_celda)` para el intervalo; `binsreg` queda como alternativa comentada.
6. PDF para Germán: armado con Python, A4 vertical.
7. Un commit local por parte, sin push.

## Parte 1. Verificación de la canasta estimada y de los precios

### Diagnóstico (5 líneas)

1. La caída de la parte cubierta (−4,8 %, minorista) es real en los datos del SISAP: no hay cambios de unidad, variedad ni mercado en los productos minoristas, ni atípicos ni meses con pocas fechas (todos los meses de 2026 tienen entre 5 y 10 fechas).
2. La explican tres productos de alto peso: azúcar rubia (−20,9 %; −2,2 puntos), arroz superior (−8,4 %; −1,9) y pollo (−5,1 %; −1,0). El azúcar baja igual en las cuatro series del SISAP (rubia y blanca, mayorista y minorista), así que no es un error de registro.
3. Sí había un error de datos, pero en los precios mayoristas: desde enero de 2026 el SISAP anota la caja de aceite como «12 kg/lt» en vez de 10,8, aunque el precio de la caja no cambió. Eso fabricaba una caída de −10 %. Ya está corregido en el script, junto con 4 atípicos de 2022 y 2024. La tarjeta, que usa precios minoristas, no cambia.
4. La diferencia con el IPC nacional de alimentos (+5,9 %) es de tendencia, no de nivel: en los mismos productos, el IPC nacional sube y el SISAP de Piura baja (azúcar +19,7 % frente a −20,9 %). Mayorista y minorista bajan juntos (−5,7 % y −4,8 %). El IPC general de Piura (+3,3 %) también sube menos que el nacional (+4,6 %).
5. En la tarjeta va la canasta completa estimada, +1,6 % (lo habitual es +1,9 %), porque cubre toda la canasta y no solo el 33,6 % del SISAP. El titular ahora dice: «Los alimentos de los mercados de Piura bajaron en promedio (−4,8 %), pero algunos subieron mucho más que lo habitual: el plátano seda congo, el plátano bellaco y la yuca».

### 1.1 Contribución de cada producto (minorista, diciembre de 2025 a octubre de 2026)

Contribución = peso en la canasta × variación ÷ cobertura (33,6 %). La suma da la variación de la parte cubierta: −4,82 %.

| Producto | Peso en la canasta (%) | Variación (%) | Contribución (puntos) |
| --- | ---: | ---: | ---: |
| Azúcar rubia | 3,59 | −20,9 | −2,23 |
| Arroz superior | 7,72 | −8,4 | −1,93 |
| Pollo | 6,37 | −5,1 | −0,97 |
| Cebolla roja | 0,69 | −22,2 | −0,46 |
| Aceite vegetal | 2,37 | −6,4 | −0,45 |
| Huevos | 1,46 | −8,2 | −0,36 |
| Ajo | 0,58 | −15,5 | −0,27 |
| Papa amarilla | 1,14 | −4,6 | −0,16 |
| Plátano seda congo | 0,81 | −6,3 | −0,15 |
| Lenteja | 0,91 | −3,8 | −0,10 |
| Yuca | 0,58 | −4,8 | −0,08 |
| Zanahoria | 0,37 | +4,3 | +0,05 |
| Choclo | 0,63 | +5,1 | +0,10 |
| Camote morado | 0,60 | +22,1 | +0,39 |
| Leche en tarro | 4,56 | +3,3 | +0,45 |
| Limón sutil | 0,60 | +28,5 | +0,51 |
| Palta | 0,62 | +46,6 | +0,86 |

Precios mensuales minoristas de los 5 que más restan (S/ por kg; aceite, por botella de 900 ml):

| Producto | Dic-25 | Ene | Feb | Mar | Abr | May | Jun | Jul | Ago | Set | Oct-26 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Azúcar rubia | 4,52 | 4,04 | 4,06 | 4,23 | 3,58 | 2,79 | 2,62 | 2,47 | 2,50 | 2,99 | 3,58 |
| Arroz superior | 3,70 | 3,61 | 3,64 | 3,49 | 3,50 | 3,40 | 3,41 | 3,10 | 3,16 | 3,06 | 3,39 |
| Pollo | 10,11 | 9,28 | 9,77 | 11,28 | 11,53 | 10,57 | 10,60 | 10,51 | 10,53 | 9,87 | 9,59 |
| Cebolla roja | 4,00 | 3,49 | 3,37 | 3,93 | 4,46 | 3,92 | 3,54 | 3,40 | 3,23 | 2,96 | 3,11 |
| Aceite vegetal | 10,30 | 10,00 | 10,15 | 10,60 | 10,39 | 10,27 | 10,47 | 10,73 | 10,90 | 10,18 | 9,64 |

Revisión de cada causa posible:

- **Unidad:** en los minoristas no cambia: todos están por kilogramo, y el aceite por «litro», que en realidad es la botella de 900 ml y no se divide. El único cambio que afecta a 2026 es la caja mayorista de aceite, de 10,8 a 12, con el precio de la caja igual (S/ 97,50 el 22/12/2025 y el 12/01/2026). Se corrigió con `EQUIVALENCIA` en `scripts/precios_sisap.py`: aceite mayorista de −8,0 % a +2,3 % en el año, y canasta mayorista (b) de +1,1 % a +1,4 %.
- **Variedad y mercado:** en 2025 y 2026 el SISAP de Piura tiene un solo mercado por tipo («Piura», mayorista y minorista), con el mismo nombre de producto.
- **Atípicos:** con el criterio acordado caen 4 precios: el tomate mayorista del 15 al 19/01/2024 (S/ 0,18 frente a S/ 4,11) y el camote del 23/03/2022. Ninguno es de 2026. Se quitan en `sin_atipicos()`.
- **Meses con pocas fechas:** de diciembre de 2025 a octubre de 2026, los productos de la canasta tienen entre 5 y 10 fechas por mes. El aceite minorista tiene 3 en agosto y el mango no tiene ninguna de abril a julio, pero el mango no está en la canasta.
- **Efecto de la base:** la cebolla minorista partió de un diciembre alto (en 2025 había subido 58,6 %). El azúcar ya había bajado −21,0 % de diciembre a octubre de 2024, así que su caída a mitad de año se repite y no es nueva.

### 1.2 Plátano seda congo (+58 puntos sobre lo habitual, mayorista)

- **Unidad y variedad:** iguales en toda la serie («Ciento», 14 kg; «Platano seda congo», mercado Piura). No hay atípicos con el criterio acordado.
- **Serie:** el ciento sube en un solo día de S/ 22,5 a S/ 32 (15/06/2026, +42 %). Después sigue subiendo poco a poco: S/ 37 en octubre y S/ 40 el 23/11. Por kg, la media mensual pasa de 1,78 en diciembre de 2025 a 2,65 en octubre de 2026 (+49 %) y a 2,83 en noviembre.
- **Contraste en Piura:** el plátano bellaco mayorista también sube (+44 % de diciembre a octubre) y el plátano isla dejó de cotizarse en marzo. El seda congo **minorista** no se mueve (S/ 4,4 en diciembre de 2025 y S/ 4,15 en octubre de 2026).
- **Lima:** no se comparó. El SISAP solo se exporta a mano y aquí no hay una exportación de Lima. Queda **pendiente**: exportar «Plátano seda» del Gran Mercado Mayorista de Lima, de 2024 a 2026, con los pasos de `docs/actualizacion_local.md`. El IPC nacional no publica el plátano por separado (Frutas: +6,7 % en el año) y el plátano no figura entre los productos que más variaron en octubre.
- **Conclusión:** no hay un error de unidad ni de variedad. El salto del 15/06 es real en el registro mayorista, y el bellaco va en la misma dirección. Que el minorista no lo siga hace pensar en un problema de oferta mayorista que los minoristas todavía no trasladan. Se mantiene en el gráfico; la comparación con Lima queda pendiente.

### 1.3 Contraste con el IPC

- **IPC de alimentos de Piura:** el informe técnico mensual del INEI solo publica el IPC general de la ciudad (Cuadro 2: Piura +3,26 % de enero a octubre de 2026, frente a +4,60 % nacional). El IPC por divisiones de Piura solo aparece como serie anual en el compendio departamental (hasta 2025), así que no sirve para enero a octubre de 2026. No existe en un formato mensual utilizable.
- **IPC nacional por clases (Cuadro 1, enero a octubre de 2026) frente al SISAP minorista de Piura:**

| Clase del IPC nacional | IPC nacional | SISAP Piura (mismos productos) |
| --- | ---: | --- |
| Pan y cereales | +0,1 % | Arroz −8,4 % |
| Carne | −0,9 % | Pollo −5,1 % |
| Leche, queso y huevos | +3,7 % | Leche +3,3 %, huevos −8,2 % |
| Aceites y grasas | +0,5 % | Aceite −6,4 % |
| Frutas | +6,7 % | Palta +46,6 %, limón +28,5 %, plátano −6,3 % |
| Hortalizas, legumbres y tubérculos | +21,8 % | Cebolla −22,2 %, papa amarilla −4,6 %, choclo +5,1 %, camote +22,1 % |
| Azúcar | +19,7 % | Azúcar rubia −20,9 % |
| Pescados y mariscos | +18,4 % | (no está en el SISAP) |

- **¿Nivel o tendencia?** Es de **tendencia**. Si el problema fuera mayorista frente a minorista, el SISAP minorista se acercaría al IPC, y no pasa: mayorista y minorista bajan juntos, mientras que el IPC nacional (cerca de la mitad es Lima) sube en las mismas clases. En el azúcar el signo es opuesto. Lo que más empuja el IPC nacional de alimentos (hortalizas y tubérculos +21,8 %, pescado +18,4 %, azúcar +19,7 %) o no está en el SISAP de Piura o en Piura no subió. El IPC general de Piura, más bajo que el nacional, apunta en la misma dirección.

### 1.4 IPC de alimentos de Piura

No existe en publicación mensual (ver 1.3), así que la (b) no se recalcula y sigue con el IPC nacional de alimentos y de restaurantes.

### 1.5 Decisión

- **Errores de datos corregidos en el script y recalculado todo:** caja de aceite mayorista (`EQUIVALENCIA`) y atípicos (`sin_atipicos`, con una prueba propia). Ningún producto se excluye.
- **Caída real:** se mantiene. La tarjeta de Precios lleva un titular generado: «Los alimentos de los mercados de Piura bajaron en promedio (−4,8 %), pero algunos subieron mucho más que lo habitual: …». Nombra los productos que van al menos 10 puntos sobre lo habitual y subieron al menos 10 % en el año, los mismos que encabezan la lista del gráfico de productos. La cifra grande es la canasta (b), +1,6 %. Una nota dice qué la hace bajar: «Bajan sobre todo el azúcar rubia (−21 %), el arroz superior (−8 %) y el pollo (−5 %)».
- **Resumen:** la tarjeta tiene la misma forma (cifra +1,6 %, lo habitual +1,9 %, las mismas frases).

### 1.6 Ajustes del gráfico del producto y del diésel

- El eje está en variación acumulada en %: 0 % en diciembre y rótulos «−20 %», «+20 %». La etiqueta final dice «2026: +59 %». No queda ningún «diciembre = 100» en títulos, notas, etiquetas accesibles ni globos.
- Título con artículo: «Cuánto ha subido el precio de los huevos / del limón sutil / de la papa amarilla en lo que va del año». El artículo de cada producto se define junto a su nombre (`ARTICULO`, en `scripts/precios_sisap.py`, con un `assert` que exige uno por producto) y viaja en `precios_mensual.json`.
- El titular compara con 2024 y 2025 cuando el producto va sobre lo habitual. Por ejemplo: «El precio de los huevos … acumula 7 puntos más que lo habitual, aunque menos que en 2025» y «El precio del plátano seda congo … 58 puntos más que lo habitual, y más que en 2024 y 2025».
- El diésel usa el mismo eje en % («2026: +72 %»). La tabla mensual del detalle pasó de «Índice» a «Acumulada 2026» en %.
- Las notas de «Cómo se calcula» explican la variación acumulada, la corrección del aceite y el criterio de atípicos.
- Pruebas: `test_pagina.py` revisa el eje en %, el rótulo final, el título con artículo, la comparación con 2024 y 2025 y el titular de la tarjeta.

## Parte 2. Productos que faltan en Precios

### 2.1 Pescado: no se agrega

| Fuente | Especies | Frecuencia | Historial desde 2024 | Formato | ¿Automatizable? |
| --- | --- | --- | --- | --- | --- |
| SISAP del Midagri (la fuente actual) | Ninguna: los 55 productos de Piura son agrícolas, carnes de ave, vacuno y porcino, huevos y abarrotes | — | — | — | — |
| PRODUCE, tablero BI «Abastecimiento diario de productos hidrobiológicos de los principales mercados mayoristas pesqueros» | Según la prensa, 312 especies, por departamento (Piura incluido; en Piura destacan bonito, perico, lisa, caballa y cachema) | Diaria | Según la prensa, desde enero de 2020 | Tablero Power BI en el portal de PRODUCE | **No**: no tiene descarga documentada. Leerlo requiere las llamadas internas de Power BI, que la regla del proyecto excluye |
| INEI, compendio departamental de Piura | Precios mayoristas promedio de productos hidrobiológicos | Anual (promedio de meses) | Hasta 2025 | PDF o Excel del compendio | Solo anual: no sirve para el gráfico mensual de 2026 |
| Dirección Regional de la Producción (Gobierno Regional de Piura) | Notas de prensa con precios sueltos | Irregular | No | Notas web | No |
| Prensa local (El Tiempo, Correo) | Caballa, jurel, cachema, bonito | Irregular | No | Notas | No (no es una fuente oficial) |

Conclusión: no hay una fuente oficial con historial mensual de 2024 a 2026 y descarga documentada, así que el pescado **no se agregó**. Lo viable más adelante sería pedir a PRODUCE (OGEIEE) la serie del tablero para Piura en CSV, por transparencia o por correo. No abrí el tablero en el navegador: lo que dice la tabla sobre su alcance viene de notas de prensa (Andina y Gestión) y está **sin verificar**.

### 2.2 Azúcar, aceite vegetal y leche evaporada: ya estaban

Se agregaron en la ronda del 24/11/2026 y esta vez solo se verificaron:

- **Azúcar rubia** («Azucar rubia nacional (granel)»): tiene datos completos de 2022 a 2026 y está en la canasta como n.° 84 «azúcar» (peso 3,59 %).
- **Aceite vegetal** («Aceite clásico botella 900 ml», empalmado con la botella de 1 l): está en la canasta como n.° 35 (peso 2,37 %). En esta ronda se corrigió la equivalencia de la caja mayorista (Parte 1).
- **Leche en tarro** («Leche reconstituida (azul) 395 gr»): el SISAP de Piura no registra leche evaporada. Se une a la n.° 30 «leche evaporada» (peso 4,56 %), con una nota.
- **Cobertura:** sigue en 33,6 % del valor de la canasta, con 17 productos cubiertos (el tomate y la papa yungay no tienen precio en diciembre de 2023).

### 2.3 Automatizar el SISAP: no hay forma documentada

- No hay API pública ni conjunto en datosabiertos.gob.pe. El portal SIEA del Midagri solo cubre Lima, y el «Datero Agrario» es una aplicación sin descarga.
- La tabla de «Precios en ciudades» se arma con llamadas internas no documentadas, y por regla del proyecto no se usan.
- La guía de la exportación manual pasó de `scripts/actualizacion_local.md` a **`docs/actualizacion_local.md`** (sección «Precios de alimentos del SISAP»), y se actualizaron las 5 referencias. Se agregó cada cuánto hacerla (una vez por semana, de preferencia el lunes), qué hacer si el SISAP cambia una unidad y cómo exportar Lima sin mezclarla con Piura.

## Parte 3. Binscatter en Stata sin paquetes

- **`data/procesado/ejemplo_lluvia.do`:** el binscatter ahora usa solo comandos básicos, en el programa `binscat`:
  1. 20 tramos de manzanas por lluvia de enero a abril.
  2. `collapse (sum)` del numerador y del denominador por tramo.
  3. % por tramo.
  4. Intervalo del 95 % con `regress pct ibn.tramo [aw = den], vce(cluster id_celda) noconstant`.
  5. `twoway (rcap) (scatter)` con 2017 y 1998 en el mismo gráfico.

  Corre 3 indicadores de ejemplo (sin desagüe, piso de tierra, no sabe leer ni escribir) y trae comentada la lista de los 21. Las salidas van a `data/procesado/binscatter_stata/` (PNG y CSV). `binsreg` queda como alternativa comentada.
- **Se corrió de verdad** con Stata SE 18 en modo batch (`stata-se -b do ejemplo_lluvia.do`, unos 20 segundos y sin errores en el log).
- **Cambio frente a lo pedido, `xtile`:** no se usa para los tramos. Todas las manzanas de una celda CHIRPS tienen la misma lluvia y `xtile` no parte empates, así que da tramos de tamaños muy distintos y puntos que no coinciden con Python. Los tramos se arman ordenando por lluvia y, en los empates, por el orden de la base, igual que `pd.qcut(rank(method="first"))` en Python. La línea con `xtile` queda comentada.
- **Verificación con 3 indicadores, Stata frente a `privado/binscatter/*.csv` (40 puntos cada uno, 2017 y 1998):**

| Indicador | Máx. diferencia en el % (puntos) | Lluvia, manzanas y celdas por tramo | Ancho del intervalo, Stata ÷ Python |
| --- | ---: | --- | --- |
| Sin desagüe | 0,0005 | iguales | mediana 0,96 (de 0,71 a 0,99) |
| Piso de tierra | 0,0005 | iguales | mediana 0,96 (de 0,71 a 0,99) |
| No sabe leer ni escribir | 0,0005 | iguales | mediana 0,96 (de 0,71 a 0,99) |

- **Diferencia en los intervalos (documentada en el .do):** Stata ajusta los grados de libertad con todas las celdas y todos los tramos juntos, (N−1)/(N−K) × G/(G−1), y Python con G/(G−1) de las celdas de cada tramo. Por eso los intervalos de Stata son un 4 % más angostos en la mediana, y hasta un 29 % en los tramos con 2 celdas. En los tramos con 1 sola celda Stata daba un intervalo de ancho cero, que era falso. Ahora queda vacío, igual que en Python.

## Parte 4. Paquete para Germán (`privado/para_german/`, fuera del repositorio público)

- **`binscatter_lluvia.pdf`** (22 páginas): índice y una página por indicador. Cada página lleva:
  - un título en lenguaje simple («¿Hay más viviendas sin desagüe por red pública donde más llovió?»);
  - cómo leerlo en 2 líneas;
  - el dato de 2017 en las manzanas de menos y de más lluvia;
  - el gráfico;
  - la nota (celda de unos 5,5 km, errores agrupados por celda, descriptivo y no causal).

  Los 21 PNG van copiados en `binscatter/`.
- **`factibilidad_pobreza_resumen.md` y `.pdf`** (1 página, comprobado en el PDF): las 5 líneas del veredicto, la tabla de poder predictivo (b, c, d), el sesgo por agregación y qué pedirle al INEI. Lleva el matiz pedido: la prueba de que las variables faltantes «no ayudan» se hizo con conglomerados de unos 6 hogares, con mucho ruido, así que es razonable pero no definitiva. Dos detalles:
  - el veredicto original dice que el sesgo es de 3,9 puntos y la tabla, de −3,8; en el resumen va «unos 4 puntos» y −3,8 en el detalle;
  - el resumen lo escribí a mano a partir de `privado/factibilidad_pobreza.md`, sin volver a correr el modelo.
- **`infografia_precios_quincena.png`** (1920 × 2276 px): exportada con el botón «Descargar PNG» de la propia infografía, con datos al 23/11/2026.
- **`README.md`** con la lista de archivos, y **`armar_paquete.py`**, que lo rehace todo en un solo paso.

## Parte 5. Revisión final

### 5.1 Pruebas (corridas el 30/11/2026 con los cambios de esta ronda)

| Prueba | Resultado | Tiempo |
| --- | --- | --- |
| `scripts/test_precios_sisap.py` | «todo bien» | 1 s |
| `scripts/test_censo_inei.py` | OK: 5096 manzanas, 23 indicadores, coincidencia de 100,00 %, 0,43 MB; densidad e indicadores nuevos OK | 4 s |
| `scripts/test_pagina.py` | OK: 9 pestañas a 1280 y 375 px; sincronía de Vulnerabilidad, 598 combinaciones sin fallas | 2 min 47 s |

`test_pagina.py` tiene un control nuevo para Precios:
- eje en %;
- rótulo «2026: ±x %» en el producto y en el diésel;
- ningún «= 100»;
- título con artículo;
- comparación con 2024 y 2025 en el titular;
- titular de la tarjeta de la canasta.

En la primera corrida falló un control viejo que buscaba el titular «Papa amarilla…». Lo actualicé al nuevo «El precio de la papa amarilla…».

### 5.2 Para revisar a mano en Safari (Playwright no corre Safari en este Mac)

1. **Íconos parciales** (Vulnerabilidad, cuadrícula de 10 o 100 y tira de puntos): que el último ícono se vea cortado en la fracción justa y no entero ni vacío.
2. **Controles fijos** (Vulnerabilidad): al bajar, que la barra de controles compacta quede pegada arriba sin taparse con las pestañas, y que el mapa a la derecha conserve el alto de la columna.
3. **Gráficos de Precios:**
   - que los rótulos del eje («+20 %», «−20 %») y el final «2026: +59 %» no se corten a la derecha a 375 px;
   - que el sombreado por encima y por debajo de lo habitual se vea;
   - que el globo aparezca al tocar el gráfico.
4. **Selector de producto y lista** (Precios): que tocar un producto de la lista cambie el gráfico y el selector. Revisa también si la lista muestra todos los productos: en las capturas de Chromium termina en «Choclo −46» y no se ven la vainita, el mango ni el limón (puede ser un alto máximo con desplazamiento; no lo cambié).
5. **Infografía:** que «Descargar PNG» baje el archivo en Safari, que maneja distinto las descargas generadas por la página.

### Capturas

En `privado/capturas_cierre/` (fuera del repositorio):
- `precios_platano_375.png` y `precios_platano_1280.png`
- `precios_huevos_375.png` y `precios_huevos_1280.png`
- `resumen_375.png` y `resumen_1280.png`

Las de Precios toman la tarjeta de la canasta y el panel del producto; las del Resumen, la página completa.

### Commits locales (sin push)

Uno por parte: Precios (Parte 1), partes 1 y 2 (resúmenes y guía), Parte 3, Parte 4 y este cierre. El `.do` (`data/procesado/`) y todo `privado/` no se versionan, por `.gitignore`.

## Ajustes finales (30/11/2026)

### Decisiones acordadas antes de empezar

1. **Serie en revisión:** el precio mayorista cambia más de 30 % entre dos fechas seguidas y el minorista no se mueve al menos 10 % en la misma dirección en los 30 días siguientes, frente a los 30 anteriores. Se busca desde diciembre del año anterior.
2. **Titular:** las series en revisión no van en el titular de la canasta.
3. **«Cambia el mensaje»:** la canasta pasa de estar debajo de lo habitual a encima, o al revés, por más de 0,1 puntos.
4. **IPC del azúcar:** la clase «01.1.8 Azúcar y otras presentaciones» del IPC nacional, que incluye dulces (el INEI no publica el azúcar sola).
5. **Mayorista:** la columna de precios mayoristas lleva el mismo tratamiento del azúcar.
6. **Promedio del titular:** si se usa (i), el promedio «de los mercados» del titular va sin el azúcar, y la nota lo dice.
7. **Lista de productos:** altura según el contenido, sin desplazamiento interno.

### 1. Azúcar: tres variantes de la canasta (minorista, diciembre a octubre)

| Variante | 2024 | 2025 | 2026 | Lo habitual (2024-2025) | 2026 frente a lo habitual |
| --- | ---: | ---: | ---: | ---: | --- |
| Actual (azúcar del SISAP) | +2,3 % | +1,5 % | +1,6 % | +1,9 % | debajo (−0,3) |
| **(i) Azúcar con el IPC nacional** | +3,0 % | +0,9 % | **+3,1 %** | +1,9 % | **encima (+1,2)** |
| (ii) Sin azúcar, repartiendo su peso | +3,2 % | +1,4 % | +2,5 % | +2,3 % | encima (+0,2) |

Con precios mayoristas, (b): actual +1,4 %, (i) +2,3 % y (ii) +1,7 %. Lo habitual: +3,0 %, +2,5 % y +2,9 %.

- **Decisión:** (i) cambia el mensaje (la canasta pasa de debajo a encima de lo habitual), así que **la tarjeta usa (i)**. El Resumen también da +3,1 %. La parte de los mercados del titular, sin el azúcar, es **−2,9 %** (antes −4,8 %). «Cómo se calcula» explica por qué el azúcar usa el IPC y la tabla del detalle muestra las tres variantes, con la usada en negrita. La elección es automática (`variante` en `canasta_estimada.json`): si con datos nuevos (i) deja de cambiar el mensaje, la tarjeta vuelve a la actual y la nota muestra la sensibilidad.
- **IPC nacional de azúcar, enero a octubre:** 2024 −2,65 %, 2025 −13,91 % y 2026 +19,73 %. El SISAP de Piura (minorista) da −21,0 %, +4,3 % y −20,9 %. **Van en sentido contrario en los tres años**, no solo en 2026, así que el problema parece de fondo (azúcar a granel en un mercado de Piura frente a la canasta nacional, más envasada) y no un error puntual.
- **Presentación, unidad y mercado en 2026:** sin cambios. Mayorista: «Saco normal (50 kg)»; minorista: «Kilogramo»; un solo mercado, «Piura», desde 2022. La rubia y la blanca se mueven igual.

### 2. Plátano seda congo y regla de «serie en revisión»

- **Por qué no sirvió la regla mensual del ejemplo:** el salto del 15/06 queda a mitad de mes y los promedios mensuales solo suben +19 % y +25 %. Por eso la regla mira fechas seguidas.
- **En 2026 marca 2 productos:**
  - plátano seda congo: +42,2 % el 15/06 (S/ 1,61 → 2,29 por kg), minorista +1,2 %;
  - palta: +30,4 % el 09/09, minorista +9,2 %.

  No marca el camote: +54 % el 23/11, pero el minorista lo acompaña con +19 %.
- **Producto por defecto:** el de mayor diferencia que no esté en revisión, hoy la **cebolla roja** (+28 puntos; en 2026 sube +9 % y va por encima de 2024 y de 2025).
- **Aviso en la lista:** el plátano y la palta siguen en la lista con «(en revisión)» y un globo («Serie en revisión: el 15/06/2026 el precio mayorista pasó de…»). Al elegirlos, la misma frase va en negrita en la nota del gráfico.
- **Titular de la canasta:** ahora nombra al plátano bellaco, la yuca y el aceite vegetal.
- **En el código:** la regla es `salto_sin_explicar()` en `scripts/precios_mensual.py`, con autocomprobación, y queda explicada en «Cómo se calcula».

### 3. Lista de productos y choclo

- **Lista:** tenía `max-height: 640px` con desplazamiento interno. Ahora tiene la altura de su contenido y se ven los 21 productos con dato, hasta el limón (−102). `test_pagina.py` comprueba que no haya desplazamiento interno.
- **Choclo (−46 puntos):** sin problemas de unidad (siempre «Ciento», 25 kg), variedad («Choclo (tipo cusco)», mercado Piura) ni atípicos. En 2026 el mayorista baja −24 % (de S/ 5,46 a 4,14 por kg), sobre todo en julio. Lo «habitual» sube +22 % por **2025**, cuando el choclo saltó +53 % el 10/03/2025 sin que el minorista lo acompañara (+6 %). En 2026 el choclo volvió al nivel de 2024 (unos S/ 4 por kg), y los −46 puntos vienen sobre todo de ese 2025 alto.
- **Pendiente, decisión tuya:** si la regla de saltos se aplica desde diciembre de 2023 (los años que forman lo habitual), además de los dos de 2026 caen saltos sin acompañar en 2024 y 2025:
  - choclo (03/2025);
  - vainita (+76 %, 04/2025);
  - limón (+38 %, 03/2025);
  - papa amarilla (+38 %, 06/2025);
  - palta (+40 %, 06/2024);
  - camote (+36 %, 09/2024).

  Son justo los productos con las diferencias negativas más grandes. Para aplicarla basta con cambiar `REVISA_DESDE` en `scripts/precios_mensual.py`. No la apliqué porque lo acordado fue 2026 y marcaría 8 de 21 productos.

### 4. Pruebas y paquete

- **Pruebas:**
  - `test_precios_sisap.py`: «todo bien», con controles nuevos de las tres variantes, la variante elegida y las series en revisión;
  - `test_censo_inei.py`: OK;
  - `test_pagina.py`: OK, con un control nuevo de la lista sin desplazamiento, los avisos de revisión, el producto por defecto sin revisión y la nota del azúcar.
- **Capturas** rehechas en `privado/capturas_cierre/`: Precios con la cebolla roja (por defecto) y el plátano (en revisión), y el Resumen, a 375 y 1280 px.
- **No regeneré la infografía ni el paquete de `privado/para_german/`:** ninguna de sus cifras cambió (la infografía usa los precios de la quincena, y el binscatter y el resumen de pobreza no dependen de Precios).
