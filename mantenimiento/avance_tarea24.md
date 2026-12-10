# Tarea 24: superficie agrícola de Piura (MIDAGRI-SIEA, pestaña Agro)

## 1. Verificación antes de construir

- **Base:** `data/raw/agro/piura_agro_2018_2026may.csv` (no versionada), con 112.530 filas, 56 de los 65 distritos y 86 cultivos, de enero de 2018 a mayo de 2026.
- **Campaña:** de agosto a julio en el 100 % de las filas. 2017-18 está incompleta (de enero a julio de 2018) y 2025-26 es parcial (agosto a mayo).
- **Filas repetidas:** hay 397 pares por año, mes, distrito y cultivo, siempre de la misma categoría y solo en limón, plátano y algodón. En el Excel de respaldo (hoja PRODUCCION, columna `dsc_producto`) son **dos productos con el mismo cultivo**: limón sutil y limón Tahití, plátano y banano orgánico, algodón y algodón pima. **Se suman.**
- **Copia exacta:** 15 pares son idénticos en todas las columnas (plátano en Amotape, de agosto de 2024 a noviembre de 2025). Se descartan; pesan el 0,18 % de la superficie verde semipermanente.
- **Valores raros:** 5 vacíos cuentan como 0 y 3 superficies verdes negativas (−2 ha, plátano en Bernal, 2023) se ponen en 0.
- **Totales de control** (siembras de transitorios = TR_PRINCIPAL + TR_COMUN, de agosto a mayo): **cuadran los cuatro**.

| Campaña | Calculado | Control |
| --- | ---: | ---: |
| 2018-19 | 111,7 mil ha | 111,7 |
| 2022-23 | 129,6 | 129,6 |
| 2024-25 | 127,1 | 127,1 |
| 2025-26 | 118,5 | 118,5 |

Sin sumar los pares, 2024-25 daría 126,5 y no cuadraría: eso confirma que se suman.

## 2. Datos: `scripts/agro_midagri.py` y `scripts/test_agro.py`

- **Esquema fijo:** `ESQUEMA`, leído por el adaptador `leer_bcrp()`. Para la base del MIDAGRI basta con otro adaptador que devuelva esas columnas.
- **Fecha de corte:** se calcula del último mes con datos (hoy, 05/2026). La ventana comparable va de agosto a ese mes y se aplica a todas las campañas; 2017-18 queda fuera de la comparación.
- **`docs/data/agro_campanas.json`** (8 KB):
  - siembras de transitorios por campaña;
  - promedio de las 5 anteriores (2020-21 a 2024-25);
  - los 8 principales cultivos frente a la campaña anterior y al promedio de 5;
  - superficie verde mensual de permanentes y semipermanentes;
  - pérdidas por campaña (todas las categorías, campañas completas, con marcas de parcial, incompleta y «Niño costero 2023»).
- **`docs/data/agro_distritos.json`** (7 KB): por distrito, siembras de la campaña en curso, promedio de 5 y variación. Con menos de 100 ha de base el distrito va como «base chica».
- **`test_agro.py`** revisa la suma de los dos productos, el descarte de copias exactas, los vacíos y negativos, y los cuatro totales de control.

## 3. Página: pestaña nueva «Agro» (entre Precios y Fuentes y método)

1. **Tendencia:** «Las siembras de esta campaña van 4,3 % bajo lo habitual (agosto a mayo)». Son 118.536 ha frente a un promedio de 123.824 (−6,7 % frente a 2024-25). Barras por campaña en los mismos meses, con 2025-26 más clara y marcada «parcial».
2. **Principales cultivos (agosto a mayo):**
   - arroz 49.869 ha (−2,5 % frente al promedio);
   - maíz amarillo duro +30,8 %;
   - maíz amiláceo −12,8 %;
   - frijol caupí +30,7 %;
   - frijol grano seco −15,4 %;
   - trigo −55,4 %;
   - arveja −19,3 %;
   - algodón −17,6 %.
3. **Superficie verde** de permanentes y semipermanentes: 119.567 ha en mayo de 2026 (+1,2 % frente a mayo de 2025). Serie mensual desde 2018, en miles de hectáreas.
4. **Pérdidas por campaña:** la mayor es 2022-23 (9.188 ha, rotulada «Niño costero 2023»). 2024-25 también es alta (8.704 ha) y no se interpreta. 2025-26 va en 4.149 ha (parcial).
5. **Mapa por distrito** (el mismo `mapaBase` de Leaflet): variación de las siembras de transitorios frente al promedio de 5, en cinco clases (azul: menos; naranja: más), con «base chica o sin dato» en blanco.

- **Pie de cada panel:** «Fuente: MIDAGRI-SIEA (base procesada por BCRP Sucursal Piura), datos a 05/2026 · Cómo se calcula», con enlace a las notas del detalle.
- **Detalle:** tabla por distrito y «Cómo se calcula».
- **Términos con definición** (subrayado punteado): campaña agrícola, cultivos transitorios y superficie verde.
- **Resumen:** tarjeta compacta al final, con la cifra (−4,3 %) y «Ver agro».
- **Fuentes y método:**
  - un párrafo que explica por qué no se compara con 1998 ni 2017 ni se proyecta el impacto: la serie empieza en 2018 y solo cubre el Niño costero de 2023;
  - una fila en la tabla de fuentes.
- **Celular:**
  - barras con rótulos cortos («24-25»), uno sí y uno no;
  - superficie verde con eje de años, uno sí y uno no;
  - nombres cortos al final de las líneas.

## 4. Pruebas

- `test_agro.py`: «todo bien».
- `test_pagina.py`: OK con 10 pestañas a 1280 y 375 px. Tiene un control nuevo de Agro:
  - los 5 paneles con el pie exacto;
  - los 3 gráficos;
  - «parcial» y «Niño costero 2023»;
  - los 8 cultivos;
  - el mapa;
  - la tabla por distrito;
  - la tarjeta del Resumen.

  Los controles de la portada ahora esperan 7 tarjetas, con Agro al final.

## Capturas

`privado/capturas_tarea24/`:
- `agro_1280.png` y `agro_375.png` (pestaña completa);
- `agro-tendencia_*.png`, `agro-verde_*.png` y `agro-perdidas_*.png`;
- `resumen_agro_*.png`.

## Pendiente

- Revisión. Sin push.
