# Reporte final de la ronda 16 (17 y 18/12/2026)

Página pública: https://nicolas-lozg0.github.io/observatorio-fen-piura/

Commit publicado: **a914816** (integración de la ronda 16, push del 18/12/2026). Este reporte va en un commit posterior,
sin cambios en la página.

## 1. Qué se hizo

**Datos actualizados** (fuente y fecha del dato):

- Dengue, sala diaria del CDC: al 18/12/2026. La sala pasó a una aplicación Shiny el 13/12 y `dengue_cdc.py` se reescribió
  para leerla con Playwright.
- Vacunación contra el dengue (REUNIS): al 16/12/2026, copiada a mano del tablero y verificada.
- Comunicado ENFEN N.° 22-2026 (14/12/2026): alerta de El Niño costero, de magnitud extraordinaria hasta marzo de 2027.
- Infobras: archivo del 17/12/2026, pero sigue sin avances posteriores a marzo de 2026.
- Lluvia por satélite (IMERG): al 17/12/2026. Volvió a funcionar el 18/12, cuando se renovó el token de NASA Earthdata.
- Gasto, inversiones y emergencia FEN (MEF), temperatura del mar y del aire, ríos y lluvia (Senamhi): al día, por los
  workflows y por el script diario.
- SISAP: **no se pudo**. El portal da error 500.

**Transferencia del portal:**

- `mantenimiento/TRANSFERENCIA.md`: estado, mapa del repositorio, instalación, automatización, cómo renovar el token,
  pendientes en orden y accesos.
- Un solo `CLAUDE.md` versionado.
- README corto con el crédito.
- Tabla de scripts en `mantenimiento/scripts.md`.
- El repositorio no tiene claves, tokens, datos personales ni los nombres de quienes continúan, tampoco en su historial.

**Mapa de Pobreza 2018 (INEI):**

- **Réplica:** con las 300 simulaciones del INEI se recalculó la pobreza de Piura. Las 74 unidades (departamento, 8
  provincias y 65 distritos) coinciden con lo publicado. Piura tuvo 27,2 % de pobreza (24,7 a 29,8 %): 21,3 % urbana y
  49,6 % rural.
- **Pobreza 2018 frente a carencias 2025:** en las 26 localidades urbanas, la correlación de rangos con un índice de 10
  carencias del Censo 2025 es +0,77 (de 0,50 a 0,91). De las 9 localidades más pobres en 2018, 8 están también entre las 9
  con más piso de tierra.
- **Localidades que se apartan:**
  - con más carencias que su pobreza: Nuevo Sullana, Huancabamba y Los Órganos;
  - con menos carencias que su pobreza: Tambogrande y Chulucanas.
- **Pobreza de 2025:** no se puede estimar con el modelo del INEI, porque no publica sus coeficientes.
- **En la página:** panel «Pobreza monetaria 2018» en Vulnerabilidad. Detalle en `analisis_mapa_pobreza_2018.md`.

**Transferencia general (fuera del repositorio):** `FEC2026-RA/TRANSFERENCIA_GENERAL.md`.

- Describe cada carpeta.
- Marca los archivos con datos personales: Polvorines, Bután y la base LSSE 2027. Ninguno se comparte sin autorización del
  Prof. Vega.
- Incluye la tabla de solicitudes de información, armada con el correo de la UDEP. El MIDAGRI respondió el 17/12 con
  superficie sembrada mensual por distrito de 2020 a 2026.

**CLAUDE.md:** se partió del nuevo y se agregó del viejo la regla «no hacer push a ninguna rama ni cambiar la visibilidad
del repositorio sin autorización explícita». Las instrucciones del inicio del proyecto y lo del Censo 2017 se descartaron. Las
URL de fuentes ya estaban en `inventario.md`; solo se agregó la página del conjunto de datos de dengue del CDC.
`CLAUDE_viejo.md` se borró.

**Integración y push (18/12/2026):** antes del push se comprobó lo siguiente:

- todas las pruebas pasan, incluida `test_pagina.py` a 375 y 1280 px;
- no hay nombres, datos personales ni claves en el repositorio;
- no hay archivos de `data/raw/`, `privado/` ni `data/procesado/` en los commits.

Después se hizo `merge --ff-only` y push, sin `--force`. GitHub Pages desplegó bien y la página pública muestra el panel de
pobreza 2018, el comunicado N.° 22 en el Resumen y «15 de 17 fuentes al día · última: 18 dic. 2026». Los tres workflows
corrieron bien sobre el `main` nuevo. `actualizar.yml` marca falla solo en «Revisar plazos», por el SISAP.

## 2. Estado de cada fuente (18/12/2026)

| Fuente | Fecha del dato | Estado |
| --- | --- | --- |
| Gasto e inversiones (MEF) | 18/12/2026 | Al día |
| Emergencia FEN (MEF) | 17/12/2026 | Al día |
| Dengue, sala del CDC | 18/12/2026 | Al día |
| Dengue, sala de la DIRESA | 07/12/2026 | Al día (es la última sala publicada) |
| Vacunación (REUNIS) | 16/12/2026 | Al día (a mano, cada lunes) |
| Camas (SUSALUD) | 17/11/2026 (octubre) | Al día |
| IPC (INEI) | 01/12/2026 (noviembre) | Al día |
| ENFEN | 14/12/2026 | Al día |
| Lluvia y ríos (Senamhi) | 17 y 18/12/2026 | Al día |
| Lluvia por satélite (IMERG) | 17/12/2026 | Al día |
| Temperatura del mar (Paita) | 17/12/2026 | Al día |
| Temperatura del aire | 17/12/2026 | Al día |
| Niño 1+2 | 09/12/2026 | Al día (semanal) |
| Infobras | 31/03/2026 | La fuente no publica avances nuevos |
| SISAP (precios) | 23/11/2026 | **Vencida**: el portal da error 500 (último intento: 18/12/2026, 17:18) |
| Pobreza 2018 (INEI) | 2018 | Fija (dato histórico) |

## 3. Pendientes y quién los hace

**Rodrigo:**

- Dar acceso en GitHub a quienes continúan (Settings → Collaborators).
- Compartir por el Drive de la UDEP los datos que no están en el repositorio. La lista está en el §9 de `TRANSFERENCIA.md` y
  el §7 de `TRANSFERENCIA_GENERAL.md`.
- Preguntarle al Prof. Vega por la solicitud a la DIRESA (no hay correo de envío ni de respuesta) y por el complemento a la
  Contraloría (borrador sin enviar).
- Decidir, con el Prof. Vega, si el repositorio pasa a una organización de GitHub de la UDEP antes de incrustarlo en
  udep.edu.pe/fen. Al transferirlo cambia la dirección de la página.
- Pasar el script diario del Senamhi a una computadora del equipo. Hoy corre en su Mac.

**Quien continúe:**

- Exportar el SISAP cuando el portal vuelva (pasos en el §7 de `TRANSFERENCIA.md`).
- Revisar el Excel del MIDAGRI y decidir si mejora la pestaña Agro (prioritario).
- Vacunación cada lunes; próximo comunicado del ENFEN el 30/12/2026; `actualizar_local.sh` a inicios de enero.
- Renovar el token de NASA Earthdata antes de que venza (unos 60 días desde el 18/12/2026).
- Volver a consultar al INEI en enero por la base por centro poblado y la base por manzana del Censo 2025.

**Prof. Vega:** autorizar qué se comparte de Polvorines, Bután y la base LSSE 2027, y decidir los pendientes de la
auditoría del 10/12/2026 (§7 de `TRANSFERENCIA.md`).
