# Observatorio FEN Piura

Página estática que reúne indicadores públicos para saber cómo está Piura frente al Fenómeno El Niño (FEN) 2026-2027: clima, dengue, gasto público, obras, salud, precios, vulnerabilidad y agro. No genera datos: los recoge de fuentes públicas, y cada cifra indica su fuente y su fecha. Prototipo de la Facultad de Ciencias Económicas y Empresariales de la Universidad de Piura, para el comité de comunicación sobre El Niño.

## Estructura

```
docs/             la página (GitHub Pages publica esta carpeta): index.html, data/ (JSON livianos), fuentes/, infografia/
scripts/          descarga y procesamiento (Python) y pruebas (test_*.py)
data/             datos de trabajo que se versionan (por ejemplo, el historial del SISAP); data/raw/ no se sube
mantenimiento/    guía de actualización local, inventario de fuentes, informes de avance y auditorías
.github/workflows actualizar.yml, dengue.yml, imerg.yml
```

Todo lo que está en `docs/` se publica. Las notas para el equipo van en `mantenimiento/`.

## Cómo se actualiza

- **Automático (GitHub Actions):** tres workflows, de a uno, suben a `main` con `scripts/guardar_y_subir.sh`. El diario también revisa los archivos (`test_contrato.py`) y la vigencia de todas las fuentes (`revisar_plazos.py`), y falla si alguna pasó su plazo, para que GitHub avise por correo.
- **Desde una computadora en Perú:** `scripts/actualizar_senamhi.sh` (diario) y `scripts/actualizar_local.sh` (mensual). Pasos, plazos, secretos y accesos: [`mantenimiento/actualizacion_local.md`](mantenimiento/actualizacion_local.md).
- **A mano, cuando hay datos nuevos:** los scripts de la última sección de la tabla.

Los plazos de «Dato no actualizado» están en un solo lugar: `PLAZOS` en `docs/index.html`.

## Scripts

| Script | Archivo que produce (`docs/data/`) | Cómo corre | Frecuencia | Prueba |
| --- | --- | --- | --- | --- |
| `gasto_mef.py` | `gasto_piura.json` | `actualizar.yml` | 2 al día (solo lee si el MEF publicó) | `test_gasto_mef.py` |
| `inversiones_mef.py` | `inversiones_piura.json` | `actualizar.yml` | 2 al día | `test_inversiones.py` |
| `fen_mef.py` | `fen_piura.json` | `actualizar.yml` | 2 al día | — |
| `ipc_inei.py` | `ipc_piura.json` | `actualizar.yml` | mensual (revisa a diario) | — |
| `diesel_osinergmin.py`, `precios_mensual.py` | `diesel_piura.json`, `precios_mensual.json`, `canasta_estimada.json`, `sisap_historial.json` | `actualizar.yml` (y `precios_sisap.py`) | mensual | — |
| `tsm_paita.py`, `nino12_cpc.py`, `temperatura_piura.py` | `tsm_paita.json`, `nino12.json`, `temperatura_piura.json` | `actualizar.yml` | diaria / semanal | `test_clima.py` |
| `enfen.py` | no escribe: avisa si hay comunicado nuevo | `actualizar.yml` | diaria | `test_clima.py` |
| `dengue_diresa.py` | `dengue_2026.json` | `dengue.yml` | semanal (revisa a diario) | `test_dengue.py` |
| `imerg_piura.py` | `imerg_piura.json` | `imerg.yml` (secreto `EARTHDATA_TOKEN`) | diaria | `test_clima.py` |
| `lluvia_senamhi.py`, `rios_senamhi.py` | `lluvia_piura.json`, `rios_piura.json` | `actualizar_senamhi.sh` (local) | **diaria** | — |
| `infobras.py` | `infobras_piura.json`, `infobras_departamentos.json` | `actualizar_local.sh` | mensual | asserts propios |
| `camas_susalud.py`, `camas_serie.py`, `renipress.py` | `camas_piura.json`, `camas_serie.json`, `ipress_piura.json` | `actualizar_local.sh` | mensual | `test_camas.py` |
| `precios_sisap.py` | `precios_sisap.json` (y `data/sisap_piura.json`) | `actualizar_local.sh`, tras exportar el SISAP a mano | semanal | `test_precios_sisap.py` |
| `docs/data/enfen_comunicado.json` | (se edita a mano) | a mano | cada comunicado (unos 15 días) | `test_clima.py` |
| **A mano** (entorno local, ver abajo) | | | | |
| `dengue_historico.py` | `dengue_historico.json` | a mano (el portal bloquea scripts) | una vez | — |
| `lineas_pobreza.py` | `lineas_pobreza.json` | a mano | anual | — |
| `agro_midagri.py` | `agro_campanas.json`, `agro_distritos.json` | a mano | mensual | `test_agro.py` |
| `mapa_distritos.py` | `piura_distritos.json` | a mano | una vez | — |
| `chirps_meses.py` | meses de CHIRPS v3.0 que faltan para la ventana de diciembre a junio, recortados a la grilla de la UDEP (`data/raw/chirps/v3_global/`, no se publica) | a mano | una vez (antes de `lluvia_manzanas.py`) | compara un mes con la entrega de la UDEP (`--control`) |
| `censo_inei.py`, `lluvia_manzanas.py`, `sectores_puntos.py`, `terreno_curvas.py`, `zonas_censales.py` | `censo_*.json`, `lluvia_*.json`, `sectores_puntos.json`, `terreno_sectores.json`, `zonas_censales.json` (pestaña Vulnerabilidad) | a mano | cuando cambian sus fuentes | `test_censo_inei.py` |
| `hand_manzanas.py` | solo `data/procesado/` (análisis, no se publica) | a mano | — | — |

Funciones compartidas: `comun.py` (descarga con reintentos, fechas, `guardar()` que no reescribe un archivo igual y escribe de forma atómica).

## Entorno

- **GitHub Actions:** Python 3.12 y `requirements.txt`.
- **Computadora:** `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt -r requirements-local.txt`. Los scripts de la pestaña Vulnerabilidad y `test_pagina.py` necesitan `requirements-local.txt` (geopandas, h3, scipy, playwright…).

## Pruebas

```
python3 scripts/test_contrato.py   # cada JSON que carga la página existe y trae fuente y fecha (sin dependencias)
python3 scripts/revisar_plazos.py  # vigencia de cada fuente según PLAZOS
python3 scripts/test_pagina.py     # la página en un navegador, a 1280 y 375 px (solo local)
```

## Reglas

Español en todo. No inventar datos ni columnas. Cada número con fuente y fecha. Nada que dependa de un servidor. No subir archivos grandes ni datos personales.
