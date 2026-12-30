# Aplicación Pelican

Esta carpeta contiene la configuración y el tema de Entrypoint, el blog personal de
Gustavo Mejía. Pelican lee el contenido Markdown de `../content/` y genera un sitio
estático en `../output/`.

## Requisitos

- Python 3.14 o posterior.
- [uv](https://docs.astral.sh/uv/) para gestionar el entorno y las dependencias.

Desde esta carpeta, puedes instalar las versiones fijadas en `uv.lock` con:

```sh
uv sync --locked
```

El entorno virtual se crea en `pelican_app/.venv/`. Los comandos de `run.sh` utilizan
`uv` para preparar y ejecutar el entorno cuando sea necesario.

## Comandos

Ejecuta estos comandos desde la raíz del repositorio:

```sh
./run.sh serve  # Vista previa con recarga automática en http://localhost:8000
./run.sh test   # Pruebas de contenido y generación
./run.sh build  # Genera una salida limpia para publicación
./run.sh clean  # Elimina output/
```

`serve` utiliza `pelicanconf.py` e incluye los borradores para revisarlos localmente.
`build` utiliza `publishconf.py`, regenera `output/` y excluye los borradores y las
entradas descartadas. No publiques la salida de la vista previa.

## Archivos principales

- `pelicanconf.py`: ajustes compartidos, rutas, feeds, zona horaria y formato de fecha.
- `publishconf.py`: exclusiones adicionales para la publicación.
- `pyproject.toml` y `uv.lock`: dependencias y configuración de Python y Pyright.
- `themes/shared/`: plantillas Jinja, estilos comunes y selector de temas.
- `themes/paper-ink/`: diseño editorial y sus variantes de color.
- `themes/pixel-field/`: diseño retro, animaciones e ilustraciones.

Pelican usa `themes/` como colección y copia los recursos de cada módulo a
`output/theme/`. Los módulos tienen un subdirectorio estático con su propio nombre
para que sus archivos CSS e imágenes no se mezclen. El selector aplica el tema
elegido en el navegador y conserva la preferencia local.

El contenido se mantiene fuera de esta carpeta: las entradas están en
`content/articles/`, las páginas permanentes en `content/pages/` y los recursos
públicos en `content/static/`. Las convenciones de creación y publicación de entradas
están documentadas en `AGENTS.md`, en la raíz.

Las imágenes de los temas de Vim están excluidas de la salida de producción mientras su
entrada sea borrador. Al publicarla, retira esa exclusión de `publishconf.py`.

## Publicación

El flujo de GitHub Actions ejecuta las pruebas y la compilación de producción. Los
cambios en `main` se despliegan en GitHub Pages; las solicitudes de cambios se prueban
sin desplegarse.
