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

## Tarjeta para redes sociales

Los recursos están en `content/static/img/`. Edita `social-card.svg` para modificar la
tarjeta de 1200 × 630 píxeles. Sus capas `background`, `terminal` y `content` contienen
el paisaje, los efectos de cristal y el contenido editable de la terminal. El bloque
`<style>` del SVG centraliza colores, opacidades y tipografía; el tamaño y la posición
de la ventana están en el rectángulo `window-shape`, dentro de `<defs>`. No usa `var()`
para que también se vea bien fuera del navegador (rsvg, Inkscape, visores).

El paisaje en `wallpaper-2.webp` fue generado con IA y está incrustado como WebP
en el SVG para que pueda renderizarse de forma autónoma. Si cambias el paisaje,
sustituye también
el valor de `href` de la imagen `wallpaper` por los datos Base64 del nuevo WebP.

Para regenerar `social-card.png` desde el SVG, ejecuta desde la raíz del repositorio
(con Google Chrome instalado en macOS):

```sh
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --user-data-dir="$(mktemp -d)" --window-size=1200,630 \
  --screenshot="$PWD/content/static/img/social-card.png" \
  "file://$PWD/content/static/img/social-card.svg"
```

En Linux, usa el ejecutable `google-chrome` o `chromium`. Para mantener la misma
tipografía, comprueba que Menlo o una fuente monoespaciada equivalente esté instalada.
La tarjeta histórica se conserva como recurso gráfico. Las vistas previas activas
se generan a partir de `preview.svg`, que centra la terminal dentro del cuadrado
de 630 × 630 píxeles (de x=285 a x=915) para proteger el contenido al recortar.

- `preview-square.png` (1200 × 1200): imagen principal de Open Graph.
  Se renderiza directamente desde la zona segura del SVG, por lo que su tipografía
  conserva la resolución y ninguna proporción se deforma.
- `preview-wide.png` (1200 × 630): alternativa de Open Graph y principal de Twitter Cards.

La selección de imagen depende de cada plataforma. WhatsApp puede elegir la
panorámica y recortarla, incluso cuando se declara la variante cuadrada.
Las entradas con una imagen propia conservan su imagen y texto alternativo.

Para regenerar ambas variantes, ejecuta desde la raíz (Chrome e ImageMagick):

```sh
preview_tmp="$(mktemp -d)"
preview_src="$PWD/content/static/img/preview.svg"
preview_chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
sed -e 's/height="630" viewBox=/height="1200" viewBox=/' \
    -e 's/viewBox="0 0 1200 630"/viewBox="285 0 630 630"/' \
  "$preview_src" > "$preview_tmp/square.svg"

"$preview_chrome" --headless --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --user-data-dir="$preview_tmp/chrome" \
  --window-size=1200,630 --screenshot="$preview_tmp/wide.png" \
  "file://$preview_src"
"$preview_chrome" --headless --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --user-data-dir="$preview_tmp/chrome" \
  --window-size=1200,1200 --screenshot="$preview_tmp/square.png" \
  "file://$preview_tmp/square.svg"

for variant in wide square; do
  magick "$preview_tmp/$variant.png" -strip +dither -colors 256 \
    -define png:compression-level=9 "PNG8:content/static/img/preview-$variant.png"
done
```

Después del despliegue, comprueba que se pueden abrir las dos imágenes en sus URL
públicas. Puedes actualizar la vista previa de Facebook con el
[Sharing Debugger](https://developers.facebook.com/tools/debug/) y la de LinkedIn
con [Post Inspector](https://www.linkedin.com/post-inspector/).
Para WhatsApp, pega el enlace en un chat propio y espera la miniatura antes de
enviarlo. Si aparece una imagen antigua, prueba una URL con un parámetro nuevo
(por ejemplo, `?preview=2`); la aplicación puede conservar su caché y no garantiza
actualizar vistas previas anteriores.

## Wallpapers dinámicos

El tema Pixel Field utiliza el paisaje del parque Simón Bolívar según la hora local
de Bogotá (`America/Bogota`). Las imágenes se encuentran en
`content/static/img/wallpapers-simon-bolivar/`:

```text
wallpapers-simon-bolivar/
├── normal/
│   ├── dawn.webp
│   ├── day.webp
│   ├── dusk.webp
│   └── night.webp
└── christmas/
    └── night.webp
```

Los periodos empiezan a las 05:30, 08:00, 17:00 y 19:00, respectivamente. La noche
continúa hasta las 05:30 del día siguiente. El script descarga la imagen actual y
anticipa el siguiente cambio cinco minutos antes.

Para añadir una variante, guarda un archivo WebP de hasta 200 KiB con el nombre del
periodo dentro de la carpeta del evento, y registra ese periodo en `assets` de
`themes/shared/static/shared/wallpaper.js`. Para añadir un evento, registra su nombre
y fechas inclusivas en `events`, usando números MMDD. Coloca los eventos específicos
antes de las temporadas más amplias. Un intervalo cuyo inicio supera su fin cruza el
fin de año. Si falta la variante del evento prioritario, se utiliza la imagen normal.

Para probar fechas distintas sin cambiar el reloj del equipo, ejecuta desde la raíz
del repositorio (requiere Node.js 20 o posterior):

```sh
node --test tests/wallpaper.test.cjs
node -e 'const w = require("./pelican_app/themes/shared/static/shared/wallpaper.js");
console.log(w.select(new Date("2026-12-24T22:00:00-05:00")))'
```

La selección recibe una fecha absoluta, por lo que también puedes especificar una
fecha UTC con el sufijo `Z`. Para revisar el resultado visual, ejecuta `./run.sh serve`
y abre el sitio con Pixel Field seleccionado. La capa fija usa una superposición CSS
oscura y respeta la preferencia de movimiento reducido.

### Parallax experimental

La opción `fuzzy_parallax` de `FEATURE_FLAGS` en `pelicanconf.py` está desactivada
por defecto. Para habilitarla, cambia su valor a `True` y reinicia `./run.sh serve`
o vuelve a ejecutar `./run.sh build`. Para desactivarla, cambia el valor a `False`
y vuelve a generar el sitio.

El efecto se aplica a Pixel Field, utiliza inferencia difusa de Sugeno según la
distancia del cursor al centro y limita el desplazamiento total a 12 píxeles.
Respeta la preferencia de movimiento reducido y evita registrar eventos del cursor
cuando está desactivado.

Para comprobar sus funciones de inferencia, ejecuta:

```sh
node --test tests/fuzzy-parallax.test.cjs
```

## Publicación

El flujo de GitHub Actions ejecuta las pruebas y la compilación de producción. Los
cambios en `main` se despliegan en GitHub Pages; las solicitudes de cambios se prueban
sin desplegarse.
