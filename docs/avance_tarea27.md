# Tarea 27: selección directa en el mapa de zonas y nombres corregidos

## 1. Selección directa en el mapa

Para quien no sabe cómo se llama su zona.

- **Encima del mapa:** la frase «¿No sabes cómo se llama tu zona? Toca el mapa» y el botón «Usar mi ubicación». Solo aparecen con zonas censales, no con el detalle por hexágono.
- **Con cursor (escritorio):**
  - al pasar sobre una zona, borde marino grueso y globo con nombre, distrito, población y los dos valores del gráfico;
  - un clic la selecciona y otro clic la quita.
- **Con el dedo (celular):**
  - no hay globo flotante: el primer toque selecciona;
  - un toque fuera de toda zona selecciona la más cercana si está a 22 px o menos (área de toque mínima de 44 px);
  - el nombre fijo sobre la zona solo aparece con cursor, porque en celular tapaba el mapa.

  El tipo de puntero se detecta con el último que usó la persona; antes de usar ninguno, con lo que declara el aparato.
- **Tarjeta fija bajo el mapa** (en celular y en escritorio):
  - nombre, distrito, población y los dos valores del gráfico;
  - «Ver en el gráfico», que baja al gráfico y hace parpadear el punto (sin animación si el sistema pide menos movimiento);
  - una «×» que quita la selección.
- **Sincronía:** seleccionar en el mapa, el gráfico o el buscador actualiza los otros dos.
- **«Usar mi ubicación»:** pide permiso al navegador y no guarda ni envía la posición. Según dónde esté la persona:
  - **dentro de una zona:** la selecciona y marca un punto azul;
  - **a 300 m o menos de una zona:** selecciona la más cercana y dice a cuántos metros está;
  - **fuera de la Ciudad de Piura:** lo dice;
  - **en una zona sin dato para el indicador:** lo dice;
  - **sin permiso:** un mensaje simple.

  Si el filtro de distrito ocultaba la zona, vuelve a «Todos».
- **Error previo corregido (desde la Tarea 26):** las zonas se dibujaban antes de saber cuáles tenían punto y quedaban **no interactivas**. El globo al pasar el cursor nunca aparecía y el clic funcionaba de rebote. Ahora las zonas siempre reciben eventos, y los ignoran si no tienen punto.

## 2. Nombres de las zonas

### Regla automática (`scripts/zonas_censales.py`)

- **Datos:** una consulta nueva a OpenStreetMap trajo 43 polígonos de barrio, 28 áreas residenciales y 2 sectores con nombre. Las 79 «manzanas con nombre» se descartan porque son letras («A1», «Manzana B»). Los puntos de barrio son unos 390.
- **Mismo distrito y misma zona:**
  - un **polígono** cuenta si al menos el 20 % de su área cae en la zona y es del mismo distrito;
  - un **punto** pertenece a **una sola** zona: la más cercana de su distrito, a 250 m o menos. El punto de un barrio suele caer en una calle o en un terreno vacío, fuera de las manzanas.
- **Área y población:** cada manzana va al polígono que contiene su centro o, si no hay, al punto más cercano de su zona.
- **Formato:**
  - primero el lugar con más área (los polígonos antes que los puntos);
  - si el de más población es otro, va segundo: «A y B»;
  - con un solo lugar, «[lugar] y alrededores»;
  - con dos lugares se quita «Urbanización» para acortar.
- **Urbanizaciones conocidas:** si caen en la zona, entran en el nombre aunque no ganen por área (Quinta Ana María, Los Cocos del Chipe, Santa Isabel, Miraflores, La Ribera).
- **Repetidos:** se distinguen con el distrito si son de distritos distintos, luego con otro lugar y luego con norte, sur, este u oeste. Nunca con códigos.
- **Excluidos:** los nombres de los propios distritos (por eso «Castilla y alrededores» y «Talarita y Castilla» desaparecen) y lugares que no son barrio («Depósito…», «Entel», «Granja…», letras de manzana).
- **Erratas automáticas:**
  - Urbinización / Urbanizaciòn → Urbanización
  - Santa Maria → Santa María
  - Asociacion → Asociación
  - Lucia → Lucía
  - Upis → UPIS
  - Huamno → Humano
  - El Trebol → El Trébol
  - Fatima → Fátima
  - Jose → José
  - «De» → «de» en medio del nombre
  - el número de colegio delante del nombre de un barrio

### Correcciones manuales (`data/nombres_zonas_override.csv`)

Columnas: zona_id, distrito, nombre_auto, nombre_final, motivo. El nombre final siempre gana. Si la regla automática cambia, el script avisa cuando el nombre automático ya no coincide con el de la tabla. El archivo se versiona: se agregó una excepción en `.gitignore`, que ignora los `*.csv`.

Hay 37 filas:

- **Zonas sin barrio con nombre cerca**, con nombre real tomado de OpenStreetMap:
  - Centro de Piura;
  - Chapairá y Chapairá sur (centro de salud y pueblo de Chapairá);
  - Río Seco;
  - Alto Refugio Norte;
  - Cuevín y Vía de Evitamiento Este;
  - Ejidos de Huan sur, centro y norte;
  - Caserío Las Mercedes;
  - UPIS La Flor de Piura – Panamericana;
  - La Península – Av. Ejército;
  - Av. Raúl Mata de la Cruz y Dren Petroperú;
  - entre otras.
- **Castilla:**
  - **«Castilla Centro» es la zona 01200**, no la 00100. La 01200 está frente a la Plaza de Armas, cruzando el río por la Av. Grau y la Av. Ramón Castilla. La 00100 queda 1,3 km al norte y se llama «Avenidas Irazola e Independencia».
  - La zona 01300 (antes «Talarita y Castilla») pasa a «Castilla Centro sur (Parroquia del Tránsito)».
- **Hacienda Monteverde** → «Parque Residencial Monteverde».
- **8 zonas que solo tienen viviendas dispersas** (sin polígono): «Viviendas dispersas de Castilla 1» a «8». No aparecen en el mapa ni en el gráfico.
- **Cruces de distrito:** «José María Arguedas y Ignacio Merino» (Veintiséis de Octubre) pasa a «Consuelo de Velasco y alrededores», y «La Península y San Juan de Coscomba» a «La Península – Av. Ejército». San Juan de Coscomba e Ignacio Merino son de Piura y ya no nombran zonas de otro distrito.
- **Repetidos:**
  - Las Mercedes, Ejidos de Huan, Los Libertadores, Villa Perú Canadá y UPIS La Flor quedan distinguidos.
  - Con la regla nueva ya no se repiten Víctor Raúl Haya de la Torre, Almirante Miguel Grau, Santa Margarita ni Santa Julia.
  - El script falla si queda algún nombre repetido.

### Quinta Ana María

- El punto de OpenStreetMap está en (−5,1748; −80,6248), a 23 m de la **zona 20010100500** de Piura (y a 45 m de la vecina 00400). La Urbanización La Ribera cae dentro de esa misma zona, a unos 200 m.
- **Nombre:** «Quinta Ana María, La Ribera y Los Cocos del Chipe» (antes «Santa Maria del Pinar y alrededores»).
- **Buscador:** encuentra esa zona con «Quinta», «Ribera» o «Cocos». Ahora cada barrio aparece en una sola zona; antes la Quinta salía también en la 00400.

### Revisión a mano

`privado/revision_nombres_zonas.md` tiene una fila por zona con:
- número, distrito, nombre propuesto, nombre anterior y nombre automático;
- los 3 lugares con más área y los 3 con más población (con hectáreas y personas);
- población, motivo de duda y enlace a Google Maps del centro de la zona.

Orden: 37 corregidas a mano, 55 que cambiaron, 41 dudosas y 3 sin cambios.

## 3. Mapa de referencia

- **Archivos:** `privado/mapas/zonas_ciudad_piura.png` (4.800 × 3.000 px) y `.pdf`, regenerados con los nombres nuevos.
- **Rótulos de referencia:** buscan la primera de 16 posiciones libres, con línea guía si quedan lejos del punto. «Plaza de Armas» ya no tapa ningún número.
- **Subtítulo:** describe la regla nueva.

## 4. Pruebas y capturas

- `test_pagina.py` pasa completa. El control nuevo «mapaDirecto» revisa:
  - la frase de ayuda;
  - el toque a 22 px o menos;
  - la tarjeta (nombre, dos valores, buscador y gráfico sincronizados);
  - «Ver en el gráfico»;
  - la «×»;
  - la ubicación fuera de la ciudad (Lima) y dentro de una zona.
- **Capturas** en `privado/capturas_tarea27/`:
  - `escritorio_cursor_1280.png`: globo al pasar el mouse;
  - `escritorio_clic_1280.png`: zona seleccionada en el mapa, el gráfico y la tarjeta;
  - `celular_toque_375.png`: toque simulado en pantalla táctil, con la tarjeta fija y sin globo;
  - `celular_grafico_375.png`: después de «Ver en el gráfico»;
  - `celular_ubicacion_fuera_375.png`: ubicación simulada en Lima.

## Pendiente

- Revisar a mano `privado/revision_nombres_zonas.md`, sobre todo las 41 dudosas y estas propuestas:
  - «Avenidas Irazola e Independencia»;
  - «Miraflores Country Club este»;
  - «La Alameda de Miraflores Country»;
  - «Alto Refugio Norte»;
  - «Cuevín y Vía de Evitamiento Este».
- **«El Chipe»** no existe como lugar en OpenStreetMap: no lo agregué a ninguna zona. Si quieres que aparezca, se añade en la tabla de correcciones.
- **Geolocalización real:** solo se probó simulada. En GitHub Pages funciona porque usa https.
- No revisé el modo oscuro ni Safari.
- Sin push.
