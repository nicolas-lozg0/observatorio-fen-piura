# Avance de la ronda 15 (11/12/2026)

Commits locales, sin push: `aa5718c` (punto 1), `8789187` (2d), `0b25c52` (2e y documentos) y el de este archivo. Se suman a los
5 commits de la ronda 14, que tampoco se subieron.
Pruebas al cierre: `test_pagina.py` (9 pestañas a 1280 y 375 px), `test_contrato.py` (31 archivos), `test_dengue.py`,
`test_dengue_cdc.py` y la prueba de `vacunacion_dengue.py`: todas OK. `revisar_plazos.py`: CDC y vacunación al día; el SISAP
figura vencido (18 días), pero no tiene que ver con esta ronda: su exportación semanal es manual.
Capturas en `privado/capturas_tarea15/` (no se suben): `p1_vulnerabilidad_*`, `p2_dengue_*` y `p2e_dengue_*`, en 1280 y 375 px.

| Punto | Estado | Qué se hizo y por qué |
| --- | --- | --- |
| 1a. Encuadre del mapa | Resuelto | El mapa abre con toda la Ciudad de Piura y la zona resaltada. Elegir otra zona, también con «Usar mi ubicación», no mueve el mapa. Botones «Acercar a mi zona» y «Ver toda la ciudad» dentro del mapa. Tiene prueba automática. |
| 1b. Contraste | Resuelto | Mismo fondo de Esri al 45 % sobre blanco, así los edificios casi desaparecen. El resto de zonas va en gris claro opaco con borde fino; las destacadas y la elegida (marino, contorno de 3 px), a primera vista. CARTO Positron se descartó: desde 2026 pide clave de API. |
| 1c. Tamaño | Resuelto | Gráfico y mapa mitad y mitad, con la misma altura. En el celular, los dos a todo el ancho y el mapa primero. |
| 1d. Nombre una sola vez | Resuelto | Rótulo pequeño sin caja al costado de la zona, hacia el lado con más espacio; el globo no se abre sobre la zona elegida. En el celular pasa a dos líneas. |
| 2a–2b. Investigación de fuentes | Resuelto | `mantenimiento/fuentes_salud_recientes.md`: por fuente, qué trae, nivel, frecuencia, rezago medido, formato, URL, si se automatiza, si usa la misma definición y el veredicto. Incluye la comparación CDC–DIRESA por departamento, provincia, distrito y semana, y la lista de lo no verificado. |
| 2c. Criterios | Resuelto | Cumple los criterios solo la **sala diaria del CDC**: 8 días más reciente que la DIRESA, 59 distritos en lugar de 20, página pública con los datos dentro del HTML, y sin los importados difiere −0,6 % del total de la DIRESA. Camas al día y hospitalizados por dengue solo existen en tableros (Tableau, Power BI) sin descarga, y cubren de 3 a 9 hospitales sin EsSalud. |
| 2d. Incorporar el CDC | Resuelto | `scripts/dengue_cdc.py` con su prueba; corre a diario en `dengue.yml` (paso opcional que avisa si falla) y en `actualizar_local.sh`. Aviso a los 4 días. En la página el CDC alimenta el mapa 2026, el top 5 y los casos del año. La DIRESA queda para la curva semanal, los fallecidos, los hospitalizados y como respaldo del total, sin sumarlas. Se actualizaron Fuentes y método y el contador. **Pendiente de verificar:** si el servidor del CDC acepta conexiones desde GitHub; se sabrá en la primera corrida después del push. Si no, hay que moverlo al script diario local (`actualizar_senamhi.sh`), porque `actualizar_local.sh` es mensual. |
| 2d. Camas y hospitalizados al día | Descartado por ahora | Solo existen en tableros sin descarga. Por lo acordado, no hay captura manual: se pidieron los datos (borradores en `mantenimiento/pedidos_datos_salud.md`, para presentar). Siguen SUSALUD (mensual) y los hospitalizados de la DIRESA. |
| 2e. Vacunación | Parcial | Tarjeta con la cobertura de la 1.ª y la 2.ª dosis en los 15 distritos priorizados, con corte al 10/12/2026; reemplaza «En trámite». Datos en `docs/data/vacunacion_dengue.csv`, revisados por `scripts/vacunacion_dengue.py`: las 30 coberturas cuadran con dosis / meta. **Parcial porque las cifras las copió la investigación de la pantalla y no las pude comparar yo con el tablero.** En Chrome el tablero se dibuja más ancho que la ventana: se corta la fecha de corte y «Ver avance regional» no respondió. Hay que verificarlas antes del push. La captura semanal está descrita en `mantenimiento/actualizacion_local.md`. |

## Para revisar antes del push

1. Comparar las 15 filas de `docs/data/vacunacion_dengue.csv` con el tablero de REUNIS y su fecha de corte (instrucciones en
   `actualizacion_local.md`). Guardar la captura de respaldo en `privado/vacunacion/`.
2. Presentar los pedidos de `mantenimiento/pedidos_datos_salud.md` y anotar los expedientes en su tabla de seguimiento.
3. Después del push, mirar la primera corrida de «Actualizar dengue» para confirmar que GitHub llega al CDC.
