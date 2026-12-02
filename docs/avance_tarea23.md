# Tarea 23: punto buscado más visible, transparencia y «zonas a mirar» con cortes fijos

## 1. Gráfico de puntos por sector

- **Corrimiento, no beeswarm:** se mantiene el corrimiento fijo de ±1 % y se quitó la opción temporal `?separar=enjambre`.
- **Transparencia:** todos los puntos de la vista por sector tienen opacidad 0,5, así que en las columnas apiladas se nota la densidad. Con una búsqueda activa, los demás bajan a 0,3 sin cambiar de color. La vista por localidad (26 puntos) no cambia.
- **Sector buscado:**
  - **Punto:** color propio, 1,5 veces el tamaño normal, borde blanco y dibujado encima de todo.
  - **Rótulo:** al costado, con una línea guía corta, sin tapar puntos ni salirse del área. Prueba 18 posiciones a 14, 26 y 44 px. Con varios resultados rotula hasta 3.
  - **Leyenda:** «● [nombre] (buscado)», o «● N sectores con «texto» (se rotulan 3 y N más)», con el color del punto.
- **Dos colores para elegir** (el ámbar se ve con `?buscado=ambar`, que es temporal):

| Color | Sobre blanco | Sobre el rosado del cuadrante (#f7eae8) | Frente al rojo del cuadrante | Frente al gris | Modo oscuro |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Marino** #002856 (recomendado) | 14,6:1 | 12,4:1 | 1,9:1 | 4,8:1 | #9ec5f4: 9,7:1 |
| Ámbar #b45309 | 5,0:1 | **4,3:1** (rótulo por debajo del AA de 4,5:1) | 1,5:1 | 1,6:1 | #f59e0b: 8,1:1 |

- **Recomendado, marino:** cumple WCAG con holgura y se distingue del rojo del cuadrante por tono y luminosidad.
- **En contra del ámbar:** su rótulo no llega al AA sobre el rosado, y la escala del mapa de vivienda ya usa ámbar y naranja (`--v2`, `--v3`).
- **En contra del marino:** en el eje de terreno los puntos van en azules (lluvia), así que se apoya en el tamaño, el borde y la baja opacidad del resto. En las capturas se distingue igual.
- **Colores para modo oscuro:** tokens nuevos `--pt-buscado` y `--pt-buscado-ambar`, porque `--marino` no se redefine en modo oscuro y desaparecería sobre fondo oscuro.

**Capturas** (`privado/capturas_tarea23/`), con «Quinta Ana María» buscado: `b_{lluvia,rel}_{marino,ambar}_{1280,375}.png`.

**Prueba de la página:** revisa el color propio dibujado al final, la línea guía, el rótulo, la opacidad de 0,3 del resto y el ítem de la leyenda. Pasa completa.

## 2. «Zonas a mirar» (no se publica)

- **Cortes fijos:** sin desagüe por encima de 50 % (regla de «sector crítico» del mapa), altura relativa por debajo de 0 y lluvia de 2017 en el tercil alto.
- **Tercil de lluvia:** se calcula sobre los 599 sectores de la Ciudad de Piura; el corte es 748 mm.
- **Conteo:** cada sector guarda cuántas condiciones cumple (de 0 a 3). Sobre 101 sectores con terreno y al menos 30 viviendas en la base, **3 de 3: 2** (Fundo La Victoria y La Providencia); 2: 34; 1: 43; 0: 22.
- **Cuidado con los de 2 de 3:** de los 34, solo 13 tienen más de 50 % sin desagüe. Los demás son barrios con desagüe, más bajos que su entorno y en la celda de lluvia alta. La nota lo advierte.
- **Archivos:**
  - `privado/terreno/zonas_a_mirar.py` (reproducible);
  - `zonas_a_mirar_cortes_fijos.md` (tabla de los que cumplen 2 o 3 condiciones y limitaciones: cobertura de 126 de 599 sectores, poca variación de CHIRPS, relación débil entre altura relativa y desagüe, terreno piloto, no es un índice de riesgo);
  - `zonas_a_mirar_cortes_fijos.csv` (los 101 sectores evaluados).
- Se borró la tabla anterior con terciles.

## Pendiente

- Color elegido: marino. Se quitó `?buscado=ambar` y el token del ámbar; en el eje de altura relativa el punto marino se distingue sin anillo extra (opaco frente a los azules a 0,3).
- Después de la revisión: Tarea B (agro). Su resumen irá en `docs/avance_tarea24.md`.
- Sin push.
