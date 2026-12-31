import html
import re
from urllib.parse import urljoin

SITENAME = "Entrypoint"
SITEDESCRIPTION = (
    "Una bitácora de Gustavo Mejía sobre programación, herramientas y proyectos personales."
)
SITEURL = 'https://athesto.github.io'
# URL absoluta para Open Graph: RELATIVE_URLS reescribe SITEURL en cada plantilla.
SOCIAL_SITEURL = SITEURL
SOCIAL_IMAGE = '/static/img/preview-wide.png'
SOCIAL_IMAGE_SQUARE = '/static/img/preview-square.png'
SOCIAL_IMAGE_TYPE = 'image/png'
SOCIAL_IMAGE_ALT = (
    'Terminal translúcida sobre un paisaje de montañas al atardecer, con los comandos '
    'whoami y hostname: Entrypoint, athesto.github.io'
)
SOCIAL_IMAGE_WIDTH = 1200
SOCIAL_IMAGE_HEIGHT = 630
SOCIAL_IMAGE_SQUARE_SIZE = 1200
SOCIAL_LOCALE = 'es_CO'
TWITTER_USERNAME = 'im_tavo'

FEATURE_FLAGS = {
    'fuzzy_parallax': False,
}

ARTICLE_PATHS = ['articles']
ARTICLE_EXCLUDES = ['articles/descartadas']
ARTICLE_SAVE_AS = "post/{slug}/index.html"
ARTICLE_URL = "post/{slug}/"
FEED_ALL_ATOM = 'atom.xml'
FEED_ALL_RSS = 'feed.xml'
OUTPUT_PATH = '../output'
PATH = '../content'
RELATIVE_URLS = True
STATIC_PATHS = ['static']
TIMEZONE = 'America/Bogota'
EXTRA_PATH_METADATA = {'static/img/favicon.ico': {'path': 'favicon.ico'}}
# Pelican watches the whole theme collection and copies each module's static files.
THEME = 'themes'
THEME_TEMPLATES_OVERRIDES = ['themes/shared/templates', 'themes/pixel-field/templates']
THEME_STATIC_PATHS = ['shared/static', 'paper-ink/static', 'pixel-field/static']


def fecha_espanol(value):
    """Formatea fechas sin depender de los locales instalados en el sistema."""
    meses = (
        "enero", "febrero", "marzo", "abril", "mayo", "junio",
        "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
    )
    return f"{value.day} de {meses[value.month - 1]} de {value.year}"


IMG_TAG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)


def _atributo(tag, nombre):
    match = re.search(rf'\b{nombre}\s*=\s*("[^"]*"|\'[^\']*\')', tag, re.IGNORECASE)
    return html.unescape(match.group(1)[1:-1]) if match else ""


def imagen_social(content):
    """Elige la imagen para compartir: metadato `image` o primera imagen del texto."""
    image = getattr(content, "image", "") or ""
    alt = getattr(content, "image_alt", "") or ""
    if not image:
        tag = IMG_TAG.search(content.content or "")
        if tag:
            image, alt = _atributo(tag.group(0), "src"), alt or _atributo(tag.group(0), "alt")
    if not image:
        return None
    return {"url": urljoin(f"{SOCIAL_SITEURL}/{content.url}", image), "alt": alt}


JINJA_FILTERS = {"fecha_espanol": fecha_espanol, "imagen_social": imagen_social}
