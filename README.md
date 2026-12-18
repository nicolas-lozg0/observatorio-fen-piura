# Observatorio FEN Piura

Página que reúne, en un solo lugar, indicadores públicos para saber cómo está Piura frente al Fenómeno El Niño 2026-2027: clima, dengue y salud, gasto público, obras, precios, vulnerabilidad y agro. No genera datos: los recoge de fuentes públicas, se actualiza sola cada día y cada cifra indica su fuente y su fecha. Prototipo, no oficial, de la Facultad de Ciencias Económicas y Empresariales de la Universidad de Piura para el comité de comunicación sobre El Niño.

- **Página:** https://nicolas-lozg0.github.io/observatorio-fen-piura/
- **Para continuar el proyecto:** [`mantenimiento/TRANSFERENCIA.md`](mantenimiento/TRANSFERENCIA.md) (estado, fuentes, instalación, automatización, pendientes)
- **Scripts, entorno y pruebas:** [`mantenimiento/scripts.md`](mantenimiento/scripts.md)
- **Actualización a mano y desde una computadora en Perú:** [`mantenimiento/actualizacion_local.md`](mantenimiento/actualizacion_local.md)

## Estructura

```
docs/             la página (GitHub Pages publica esta carpeta)
scripts/          descarga, procesamiento y pruebas (Python)
data/             tablas de trabajo que se versionan; data/raw/ no se sube
mantenimiento/    guías, inventario de fuentes, sistema de diseño e informes de cada ronda
.github/workflows actualizar.yml, dengue.yml, imerg.yml
```

## Créditos

El portal fue desarrollado por Rodrigo Lozano como asistente de investigación del Prof. Germán Vega (Facultad de Ciencias Económicas y Empresariales, Universidad de Piura).
