"""Configuración para generar únicamente contenido listo para publicar."""

from pelicanconf import *  # noqa: F403

ARTICLE_EXCLUDES = ["articles/descartadas", "articles/drafts"]
# Estas imágenes pertenecen al borrador de Vim; quitarlas al publicar esa entrada.
STATIC_EXCLUDES = ["static/vim-color-schemes"]
