# Tarea 21: explorador lluvia–vulnerabilidad a escala fina (paso A1)

Pedido de Germán Vega: bajar el gráfico de puntos de la pestaña Vulnerabilidad a unidades chicas con nombre («cerca de Quinta Ana María»), aceptando que muchos puntos repitan la lluvia de CHIRPS.

## Lo que había

- **El gráfico de puntos no era por distrito, sino por localidad:** un punto por cada una de las 26 localidades, con su lluvia promedio.
- **Las etiquetas «Sector cerca de …» son los sectores del mapa:** hexágonos H3 de unos 350 m (resolución 9) con el nombre de OpenStreetMap. Hay 1.512 en las 26 localidades y 599 en la Ciudad de Piura. Cada uno guarda el numerador y el denominador de los 23 indicadores, sumados desde sus manzanas (sin las extensas).
- **Lluvia por sector:** ya existía en `lluvia_sectores.json`. Es el promedio de la celda CHIRPS de cada manzana, ponderado por viviendas y sin interpolar. En la Ciudad de Piura, los 599 sectores tienen 47 valores distintos de lluvia de 2017.

## Decisiones (acordadas antes de empezar)

1. **Unidad:** los sectores de 350 m con nombre.
2. **Ámbito:** Ciudad de Piura por defecto, con un filtro por localidad o «Todas».
3. **Mínimo:** al menos 30 viviendas (o personas) en la base del indicador, el mismo corte del mapa.
4. **Filas 9999:** fuera de los puntos, porque no tienen ubicación. Se dicen en la nota y siguen contando en los totales de distrito y de localidad.
5. **Vista para comparar:** selector «Un punto por: sector / localidad»; la vista por localidad queda igual que antes.
6. **Puntos con igual lluvia:** corrimiento horizontal fijo de hasta ±1 % del ancho del eje, sacado del código del sector. Es solo visual: el globo da la lluvia real.
7. **Ubicación:** la misma vista «Gráfico de puntos» de Vulnerabilidad, con sus preguntas guiadas y «Personalizar».

## Qué se hizo

- **`scripts/sectores_puntos.py`** (nuevo) arma `docs/data/sectores_puntos.json` (646 KB) con los 1.512 sectores: nombre, localidad, ubigeo, centro, población, viviendas, conteos de los 23 indicadores y lluvia de 1983, 1998, 2017 y 2023. No lee datos crudos: junta lo que ya está publicado.
  - La clave del sector es localidad + código H3: 10 hexágonos del borde están en dos localidades vecinas, cada una con sus propias manzanas.
  - El archivo solo se descarga al elegir la vista por sector.
- **Página (`docs/index.html`):**
  - **Controles nuevos:** «Un punto por» (sector o localidad), «Localidad» y «Buscar sector». El buscador resalta con borde negro los sectores cuyo nombre contiene el texto y siempre los rotula.
  - **Puntos:** el tamaño es la población y el eje de lluvia empieza cerca del mínimo. En el celular, como máximo 3 divisiones en ese eje.
  - **Globo:** nombre, distrito (y localidad, fuera de la ciudad), los dos valores reales, población y viviendas. Los sectores no tienen zona censal: un hexágono mezcla manzanas de varias zonas, así que el globo no la muestra.
  - **Titular:** con cientos de puntos, cuenta los sectores del cuadrante destacado y nombra los 3 de mayor valor, sin repetir nombres.
  - **Nota:** explica la lluvia de 5,5 km, el corrimiento de ±1 %, cuántos sectores se omiten por el mínimo y cuántas personas viven en manzanas 9999 (en la Ciudad de Piura, 39.567).
  - **Detalle:** la correlación sin ponderar y la ponderada por población.
  - **Fuentes y método:** un párrafo nuevo, «Gráfico de puntos por sector».
- **Ejemplo:** la **Urbanización Quinta Ana María** sale con 0 % sin desagüe y unos 750 mm de lluvia en 2017.
- **Pruebas:** `test_pagina.py` pasa completa. Tiene un control nuevo que revisa:
  - que la vista por sector sea la predeterminada;
  - que haya más de 300 puntos, todos con su base de 30 o más;
  - que la lluvia del dato sea la real (el corrimiento es solo del dibujo);
  - la nota del corrimiento;
  - que el buscador resalte y rotule la Quinta Ana María.

  Las comprobaciones antiguas de la vista por localidad ahora eligen esa vista explícitamente.

## Capturas

`privado/capturas_tarea21/sectores_1280.png` y `sectores_375.png`: Ciudad de Piura, lluvia de 2017 frente a «sin desagüe», con «Quinta Ana» en el buscador.

## Para el paso A2 (terreno): lo ya revisado

- **Cobertura de las curvas:** según el propio archivo, van de la latitud −5,097 a −5,186 y de la longitud −80,665 a −80,610. Dejan fuera el centro de Piura (la Plaza de Armas está en −5,194) y casi todo Castilla. Con terreno quedarían unas 1.028 manzanas.
- **Anomalía de 1 a 20 m:** cae en **Ejidos de Huan** (carretera Piura–Curumuy), un barrio plano y poblado según la imagen satelital y OpenStreetMap; no hay cantera ni lagunas. Las curvas de 1 a 32 m son **una sola línea abierta por metro** que llega hasta el borde noroeste del archivo, mientras que las de 33 m en adelante tienen decenas de tramos cada una. Apunta a un error de rotulado o de generación, sin confirmar todavía.

## Pendiente

- Revisar las capturas contigo antes del paso A2.
- Sin push.
