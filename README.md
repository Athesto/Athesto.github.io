# Entrypoint

Blog personal de Gustavo Mejía sobre programación, herramientas y proyectos. Está
construido con Pelican y se publica como un sitio estático.

## Requisitos

- Python 3.14 o posterior.
- [uv](https://docs.astral.sh/uv/), para gestionar el entorno y las dependencias.

## Trabajar en el sitio

```sh
./run.sh serve  # Vista previa local con borradores en http://localhost:8000
./run.sh test   # Pruebas del contenido y de la generación
./run.sh build  # Genera una salida limpia para publicación en output/
./run.sh clean  # Elimina la salida generada del repositorio
```

En la primera ejecución, `uv` prepara el entorno de `pelican_app` a partir de `uv.lock`.
La compilación de publicación excluye borradores y entradas descartadas. La vista previa
puede generar borradores accesibles localmente; no publiques su salida.

## Organización

- `content/articles/`: entradas publicadas, ordenadas por año y fecha.
- `content/articles/drafts/`: entradas en preparación.
- `content/articles/descartadas/`: ideas que no se van a continuar.
- `content/pages/`: páginas permanentes, como «Acerca de».
- `content/static/`: imágenes y recursos públicos.
- `pelican_app/`: configuración de Pelican, dependencias y temas visuales.
- `tests/`: pruebas automatizadas.
- `output/`: resultado generado; no se edita ni se registra en Git.

Los nombres de las entradas comienzan con su fecha. En los borradores corresponde a la
creación; al publicar se cambia por la fecha de publicación. Consulta `AGENTS.md` para
las convenciones completas.

Las capturas de Vim están excluidas de la publicación mientras su artículo sea
borrador.
Al publicar esa entrada, retira su exclusión de `pelican_app/publishconf.py`.

## Publicación

GitHub Actions ejecuta las pruebas y genera el sitio. Los cambios en `main` se despliegan
en GitHub Pages; las solicitudes de cambios solo se comprueban y generan el artefacto.
