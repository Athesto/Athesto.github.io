---
slug: local-catalog-jellyfin
title: Local Catalog, metadatos portables para Jellyfin
authors: gustavo
tags: tutorial
created: 2027-01-01
---

Hace un tiempo empecé a organizar mi colección de Detective Conan en Jellyfin.
Entre el orden de emisión japonés, las temporadas de TVDB, las versiones dobladas
y subtituladas y los capítulos de relleno, acabé dándole bastante importancia a
cómo identificaba cada video.

El problema apareció cuando algunos títulos y descripciones de Jellyfin no
coincidían con el contenido de los archivos. Ya tenía una lista con los metadatos
que quería utilizar y pensé que sería práctico conservarla junto a los videos.

De ahí surgió [Local Catalog][repo], un plugin para Jellyfin que lee los
metadatos de los episodios desde un único archivo JSON por serie.

<!-- truncate -->

## Los metadatos viajan con la colección

Jellyfin descarga información de proveedores como TheTVDB y TMDB y admite
metadatos locales en archivos NFO. Estos últimos son especialmente interesantes
cuando queremos trasladar una colección entre instalaciones y conservar nuestros
cambios.

En mi caso quería evitar tener que administrar cientos de archivos NFO. Prefería
un catálogo central, fácil de consultar, editar y respaldar.

Con Local Catalog puedo guardar un archivo `catalog.json` en la raíz de la
serie. Si mañana traslado esa carpeta a otro servidor que tenga el plugin,
puedo volver a utilizar los mismos metadatos. También puedo mantener el JSON en
un repositorio Git y revisar cómo han cambiado los títulos o las clasificaciones
con el tiempo.

## La estructura de los archivos

El catálogo vive junto a las temporadas. Esta es una versión reducida de la
estructura que estoy utilizando.

```text
detective-conan/
├── catalog.json
├── Season-01/
│   ├── dc-0001-s01e01-canon - Dub ES 480p.mkv
│   ├── dc-0001-s01e01-canon - Sub ES 576p.mp4
│   ├── ...
│   └── dc-0022-0023-s01e22-e23-canon - Sub ES 576p.mp4
├── Season-02/
│   └── ...
└── Season-03/
    └── ...
```

El código de temporada y episodio permite localizar la entrada correspondiente.
En el caso de un archivo con dos episodios, el plugin puede combinar sus títulos
y descripciones. Esto me permite mantener los videos tal como los recibí.

## El catálogo

Un ejemplo sencillo sería el siguiente.

```json
{
  "preferred_order": "aired",
  "episodes": [
    {
      "aired": "s01e01",
      "title": "El primer caso",
      "overview": "Una descripción personalizada.",
      "type": "canon"
    }
  ]
}
```

Puedo incluir títulos, descripciones, fechas de emisión, identificadores de TVDB
y una clasificación de los episodios. Para mi colección utilizo etiquetas como
`canon` y `extra`.

Los campos definidos en el catálogo tienen prioridad sobre los metadatos
remotos. Los demás proveedores pueden completar la información que falte.
Si quiero excluir un episodio del catálogo, puedo añadir `"skip": true` o
eliminar su entrada.

Hay un [catálogo de ejemplo][example] en el repositorio que se puede descargar
y adaptar a cualquier serie.

## Instalación

El plugin está desarrollado para Jellyfin 12.4. Para instalarlo, hay que añadir
la siguiente URL en los repositorios de plugins de Jellyfin.

```text
https://raw.githubusercontent.com/Athesto/jellyfin-plugin-local-catalog/main/manifest.json
```

Después se instala Local Catalog, se reinicia Jellyfin y se actualizan los
metadatos de la serie que contiene el catálogo.

La gestión de las imágenes continúa a cargo de Jellyfin y sus proveedores de
imágenes.

## Desarrollo y comunidad

Local Catalog nació como una solución para mi propia biblioteca y todavía se
encuentra en una etapa inicial. Utilicé GPT-6.2 Sol a través de Codex como
asistente de desarrollo, mientras definía los requisitos y probaba el plugin en
mi servidor.

He abierto un [hilo oficial en el foro de Jellyfin][forum] para compartir
actualizaciones y recibir comentarios. El código del plugin está disponible en
[GitHub][repo], donde también se pueden reportar errores y proponer mejoras.

[repo]: https://github.com/Athesto/jellyfin-plugin-local-catalog
[example]:
  https://github.com/Athesto/jellyfin-plugin-local-catalog/blob/main/examples/catalog.json
[forum]:
  https://forum.jellyfin.org/t-plugin-local-catalog-%E2%80%93-json-based-episode-metadata
