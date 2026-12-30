# Guía de trabajo

## Proyecto

Entrypoint es un blog personal en español generado con Pelican. El contenido y el tema se
mantienen separados:

- `content/articles/`: entradas Markdown, organizadas por año y con fecha en el nombre
  (`AAAA-MM-DD-slug.md`).
- `content/articles/drafts/`: entradas en preparación, con `status: draft` en sus
  metadatos.
- `content/articles/descartadas/`: entradas que no se van a continuar; Pelican las ignora.
- `content/pages/`: páginas permanentes, como «Acerca de».
- `tests/`: pruebas automatizadas del contenido.
- `content/static/`: imágenes y otros recursos públicos; enlazarlos desde `/static/`.
- `pelican_app/pelicanconf.py`: configuración compartida de Pelican.
- `pelican_app/publishconf.py`: exclusiones y ajustes para publicación.
- `pelican_app/themes/shared/`: plantillas, estilos comunes y selector de temas.
- `pelican_app/themes/paper-ink/`: diseño editorial y variantes de color.
- `pelican_app/themes/pixel-field/`: diseño retro, animaciones y recursos gráficos.
- `output/`: sitio generado; no editar sus archivos a mano.

## Contenido

- Mantener el idioma, la voz del autor y los datos originales. No inventar datos ni
  atribuciones.
- Seguir los metadatos de las entradas existentes: `slug`, `title`, `authors` y `tags`
  cuando corresponda. Pelican obtiene la fecha del nombre del archivo. Escribir listas
  como `tags: vim, tutorial` y `authors: gustavo`, sin corchetes.
- Añadir texto alternativo descriptivo a las imágenes y acreditar las fuentes cuando
  corresponda.
- Guardar los borradores en `content/articles/drafts/` con `status: draft` y un nombre
  `AAAA-MM-DD-slug.md`, usando la fecha de creación en la zona horaria de Bogotá.
- Registrar esa misma fecha como `created: AAAA-MM-DD` en los metadatos para conservarla
  cuando se publique la entrada. No inventar la fecha de borradores existentes si se
  desconoce.
- Al publicar, mover el archivo a `content/articles/AAAA/`, sustituir la fecha del nombre
  por la fecha de publicación, quitar `status: draft` y conservar `created`. Si existe
  un campo `date`, actualizarlo también: Pelican lo usa antes que la fecha del nombre.

## Desarrollo y diseño

- Respetar los cambios existentes del usuario y limitar cada modificación a la tarea
  solicitada.
- Priorizar la lectura: diseño adaptable, contraste suficiente, navegación por teclado,
  enlaces descriptivos y respeto por movimiento reducido.
- Mantener el selector de temas y la apariencia coherente entre el índice y las entradas.
- Preferir HTML semántico y CSS sencillo; evitar dependencias y recursos externos
  innecesarios.
- Mantener los recursos compartidos en el tema de Pelican; no duplicar plantillas sin
  necesidad.

## Comprobación

- Mantener todos los archivos Markdown en un máximo de 90 columnas.
- Ejecutar `./run.sh test` para comprobar el contenido y sus metadatos.

- Ejecutar `./run.sh build` después de cambiar plantillas, configuración o contenido.
  Este comando regenera `output/` y excluye borradores y sus recursos indicados.
- Usar `./run.sh serve` para revisar el sitio localmente y comprobar el índice y una
  entrada en escritorio y móvil.
- Verificar que los enlaces, las imágenes y el selector de temas funcionen. No incluir
  cambios generados en `output/` salvo que se solicite.
