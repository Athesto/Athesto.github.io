
SITENAME = "Entrypoint"
SITEDESCRIPTION = (
    "Una bitácora de Gustavo Mejía sobre programación, herramientas y proyectos personales."
)
SITEURL = 'https://athesto.github.io'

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


JINJA_FILTERS = {"fecha_espanol": fecha_espanol}
