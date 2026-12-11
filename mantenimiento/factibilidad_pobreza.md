# Factibilidad: predecir la pobreza por manzana con la ENAHO 2025 y el Censo 2025

Nota de factibilidad para el Prof. Germán Vega (Tarea 12, 10/12/2026). No se programa ningún modelo nuevo. Las cifras salen
del estudio de noviembre de 2026, que se puede reproducir con un script (en `privado/`, fuera del repositorio), con la ENAHO 2025
anual de metodología actualizada (código 1031 del portal de microdatos del INEI).

## Resumen

- **La idea:** estimar en la ENAHO un modelo de pobreza solo con variables que existan igual en el censo y aplicarlo a cada
  manzana. Es el método de Elbers, Lanjouw y Lanjouw (ELL) o de estimación en áreas pequeñas (SAE).
- **El obstáculo principal:** lo que tenemos del Censo 2025 por manzana son **tabulados** (conteos por manzana), no
  microdatos por hogar. El ELL clásico aplica el modelo a cada hogar del censo y después agrega. Con tabulados solo se puede
  aplicar el modelo a los promedios de la manzana, y eso tiene un sesgo (punto b).
- **Veredicto:** es técnicamente posible (23 de las 24 variables del censo existen en la ENAHO), pero con los datos de hoy
  el resultado sería débil y sesgado. **No conviene publicar pobreza por manzana** hasta tener microdatos censales.

## a) Emparejamiento de variables: Censo 2025 por manzana y ENAHO 2025

«Coincide»: la pregunta y las categorías son las mismas. «Con ajuste»: se puede armar, pero la definición o el formato difiere
(rangos frente a valores exactos, respuesta múltiple, otra población de referencia).

| Indicador del censo | ENAHO 2025 (módulo y variable) | ¿Coincide? | Nota |
| --- | --- | --- | --- |
| Sin desagüe por red pública | Mód. 1 Vivienda, p111a | Sí | p111a ∉ {1, 2} |
| Sin agua por red pública | Mód. 1, p110 | Sí | p110 ∉ {1, 2} |
| Sin agua todos los días (red o pilón) | Mód. 1, p110c | Sí | entre p110 ∈ {1, 2, 3} |
| Sin agua las 24 horas | Mód. 1, p110c1 (horas exactas) | Con ajuste | el censo da rangos de 3 horas |
| Días sin agua por semana | Mód. 1, p110c2 (días exactos) | Con ajuste | el censo da rangos (1, 2, 3, 4 a 6) |
| Horas sin agua por semana | Mód. 1, p110c1, p110c2 y p110c3 | Con ajuste | el censo publica días y horas en cuadros separados |
| Paredes de material precario | Mód. 1, p102 | Sí | p102 ∈ {5, 6, 7, 8} |
| Paredes de adobe o tapia | Mód. 1, p102 | Sí | p102 ∈ {3, 4} |
| Piso de tierra | Mód. 1, p103 | Sí | p103 = 6 |
| Techos de caña, estera, triplay o paja | Mód. 1, p103a | Sí | p103a ∈ {5, 6, 7} |
| Techos de calamina o fibrocemento | Mód. 1, p103a | Sí | p103a = 4 (no está en la página) |
| Propia sin título | Mód. 1, p105a y p106a | Con ajuste | la ENAHO incluye «en trámite» |
| Sin refrigeradora | Mód. 18 Equipamiento (612), p612n = 12 | Sí | |
| Sin teléfono celular | Mód. 1, p1142 | Sí | |
| Sin internet fijo | Mód. 1, p1144 y p114b1 | Con ajuste | la ENAHO separa fijo y móvil en una pregunta de seguimiento |
| Cocinan con leña, carbón o bosta | Mód. 1, p1131 a p1139 | Con ajuste | respuesta múltiple; el censo da un rango |
| Basura sin recolector municipal | — | No | la ENAHO 2025 no lo pregunta |
| Menores de 15 años | Mód. 2 Miembros, p208a | Sí | edad exacta |
| 65 años o más | Mód. 2, p208a | Sí | |
| Sin EsSalud ni seguro privado | Mód. 4 Salud, p4191 a p4198 | Con ajuste | respuesta múltiple; el censo da el mínimo |
| Con alguna discapacidad (5+) | Mód. 4, p401h1 a p401h6 | Con ajuste | 6 limitaciones frente a 7 en el censo |
| Dificultad de movimiento (5+) | Mód. 4, p401h1 | Con ajuste | la ENAHO junta caminar y brazos; el censo los separa |
| Sin superior completa (15+) | Mód. 3 Educación, p301a | Con ajuste | el censo no cruza educación con edad |
| No sabe leer ni escribir (15+) | Mód. 3, p302 | Sí | la ENAHO solo lo pregunta a quien tiene primaria incompleta o menos; al resto se le cuenta como que sabe |

Resultado: 13 coinciden, 10 se arman con ajuste y 1 no existe en la ENAHO.

**Variables que predicen bien la pobreza en la ENAHO y que el censo por manzana no trae:**
- hacinamiento (personas por habitación);
- ocupados por persona en edad de trabajar;
- perceptores de ingreso por miembro;
- educación del jefe de hogar.

Del tamaño del hogar solo hay una aproximación: población entre hogares de la manzana. **No hay ninguna variable de ingreso
ni de gasto en el censo**: el modelo predice la pobreza solo con condiciones de la vivienda, servicios y demografía.

## b) Qué tan bien podría predecir, riesgos y validación

### Precisión esperada

| Prueba (siempre fuera de muestra) | Resultado |
| --- | --- |
| Por hogar: logit de «pobre», solo variables del censo, estimado con la costa norte urbana | AUC 0,78 (0,81 si se agregan las variables que el censo no trae) |
| Por conglomerado de la ENAHO (lo más parecido a una manzana): % de pobres sobre los promedios del conglomerado, estimado con la costa norte urbana | R² 0,14; error típico de 21 puntos |
| El mismo modelo estimado solo con Piura urbano | R² 0,05 (muestra muy chica) |
| Corrigiendo el ruido de muestreo del conglomerado (unos 6 hogares cada uno) | el modelo explicaría alrededor del 30 % de las diferencias reales entre zonas |

Agregar las variables que el censo no trae mejora la predicción por hogar, pero **no** la de promedios por zona. Pedir más
tabulados por manzana ayuda poco. Lo que cambia la precisión es tener microdatos del censo.

### Riesgos

1. **Sesgo por agregación (no hay microdatos):** si un modelo de hogar se aplica a los promedios de la zona, subestima la
   pobreza. En los conglomerados de Piura urbano da 18,1 % frente a 22,0 % si se predice hogar por hogar. El sesgo medio es de
   −3,8 puntos y el error típico por conglomerado, de 5 puntos.
2. **Definiciones distintas:** 13 de las 23 variables difieren en más de 5 puntos entre la ENAHO (Piura urbano) y el censo (26
   localidades urbanas). Algunas diferencias se explican por el ámbito: la ENAHO urbana incluye pueblos desde 2000 habitantes.
   En otras no: agua, internet, combustible, seguro y educación. Eso obligaría a recalibrar el modelo antes de aplicarlo al
   censo.
3. **Muestra de la ENAHO en Piura:** hay 1228 hogares urbanos en 207 conglomerados, con unos 6 hogares por conglomerado. Es
   muy poco para estimar solo con Piura. Por eso se recomienda la costa norte urbana: 4090 hogares en 685 conglomerados, con
   casi la misma precisión y menos sesgo en el total de Piura (+0,5 puntos frente a +2,4 con Perú urbano).
4. **Sin ingreso:** el modelo solo ve la vivienda. Hogares pobres en viviendas buenas (y al revés) quedan mal clasificados,
   y en la ciudad la vivienda cambia más lento que el ingreso.
5. **Ámbito:** las manzanas del censo cubren solo las 26 localidades urbanas de la página. La pobreza distrital del INEI
   incluye la población rural.
6. **Método simple:** el estudio usó una regresión lineal. Un SAE completo (Fay-Herriot, o ELL con efectos de área) daría
   intervalos más honestos, pero no cambia el veredicto: los cuellos de botella son los datos.

### Validación propuesta (cuando haya microdatos censales)

1. **Interna:** validación cruzada por conglomerado en la ENAHO (como en el estudio), con AUC por hogar y error por
   conglomerado.
2. **Externa, por distrito:**
   - agregar las predicciones por manzana al distrito y compararlas con el mapa de pobreza distrital del INEI, con su
     intervalo de confianza;
   - comparar solo la parte urbana, o ajustar por la población rural, que el censo por manzana no cubre.
3. **Total departamental:** la suma ponderada de las manzanas debe caer dentro del intervalo de la ENAHO para Piura urbano
   (25,4 % de personas pobres en 2025).
4. **Coherencia espacial:** revisar a mano los extremos (manzanas con pobreza predicha muy alta o muy baja) frente a lo que
   se sabe de cada barrio.

Con los tabulados de hoy no se hizo la validación externa: con un R² de 0,15 y un sesgo de 4 puntos, comparar con el mapa
distrital mezclaría todos los errores.

## c) Datos que faltan

| Dato | Para qué | Estado |
| --- | --- | --- |
| **Microdatos del Censo 2025** (muestra anonimizada por hogar y persona, con código de manzana o de zona censal, o acceso en el laboratorio de datos del INEI) | Aplicar el modelo hogar por hogar (ELL estándar), sin el sesgo por agregación | **Pedir al INEI** (es lo que más cambia el resultado) |
| Cruces por manzana que hoy faltan: hogares por número de habitaciones y de miembros (hacinamiento), nivel educativo del jefe de hogar y educación por grupos de edad | Mejorar la comparabilidad si no hay microdatos | Pedir al INEI; según el estudio, mejoran poco la predicción por zona |
| Mapa de pobreza distrital más reciente **en formato de datos** (el último publicado es de 2018, en PDF) | Validación externa | Pendiente: no se ha descargado. Verificar si hay una edición más nueva |
| ENAHO de años anteriores (por ejemplo 2023 y 2024) | Juntar años para tener más hogares de Piura | Opcional; no descargado. Hay que revisar que la metodología sea la misma |
| ENAHO 2025: módulos 1, 2, 3, 4, 5, 18 y sumaria | Modelo y armonización | Ya descargados (`data/raw/enaho2025/`, fuera del repositorio) |
| Censo 2025 por manzana (tabulados y cartografía) | Variables por manzana | Ya disponibles (entrega del INEI) |

No hace falta pedir más variables de vivienda o equipamiento por manzana: ya están y no son el cuello de botella.
