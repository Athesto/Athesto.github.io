---
slug: temas-de-color-de-vim
title: Temas de color incluidos en Vim
authors: gustavo
tags: tutorial
status: draft
created: 2026-12-10
---

Vim incluye varios temas de color que puedes probar sin instalar plugins. Cada uno cambia
la apariencia del código, los comentarios y otros elementos del editor.

Para probar un tema, escribe dentro de Vim:

```vim
:colorscheme delek
```

Sustituye `delek` por el nombre del tema que quieras probar. Para dejarlo configurado,
añade a tu archivo `~/.vimrc`:

```vim
syntax on
colorscheme delek
```

A continuación puedes comparar los temas con el mismo ejemplo de código Python. Las
capturas están organizadas de tonos claros a oscuros.

<!-- truncate -->

## Temas claros

### Delek

![Código Python con el tema Delek](/static/vim-color-schemes/01-delek.png)

### Zellner

![Código Python con el tema Zellner](/static/vim-color-schemes/02-zellner.png)

### Morning

![Código Python con el tema Morning](/static/vim-color-schemes/03-morning.png)

### Shine

![Código Python con el tema Shine](/static/vim-color-schemes/04-shine.png)

### Quiet

![Código Python con el tema Quiet](/static/vim-color-schemes/05-quiet.png)

### Peachpuff

![Código Python con el tema Peachpuff](/static/vim-color-schemes/06-peachpuff.png)

## Temas azules

### Blue

![Código Python con el tema Blue](/static/vim-color-schemes/07-blue.png)

### Darkblue

![Código Python con el tema Darkblue](/static/vim-color-schemes/08-darkblue.png)

## Temas oscuros

### Evening

![Código Python con el tema Evening](/static/vim-color-schemes/09-evening.png)

### Desert

![Código Python con el tema Desert](/static/vim-color-schemes/10-desert.png)

### Slate

![Código Python con el tema Slate](/static/vim-color-schemes/11-slate.png)

### Habamax

![Código Python con el tema Habamax](/static/vim-color-schemes/12-habamax.png)

### Murphy

![Código Python con el tema Murphy](/static/vim-color-schemes/13-murphy.png)

### Elflord

![Código Python con el tema Elflord](/static/vim-color-schemes/14-elflord.png)

### Default

![Código Python con el tema Default](/static/vim-color-schemes/15-default.png)

### Koehler

![Código Python con el tema Koehler](/static/vim-color-schemes/16-koehler.png)

### Industry

![Código Python con el tema Industry](/static/vim-color-schemes/17-industry.png)

### Pablo

![Código Python con el tema Pablo](/static/vim-color-schemes/18-pablo.png)

### Ron

![Código Python con el tema Ron](/static/vim-color-schemes/19-ron.png)

### Torte

![Código Python con el tema Torte](/static/vim-color-schemes/20-torte.png)

### Lunaperche

![Código Python con el tema Lunaperche](/static/vim-color-schemes/21-lunaperche.png)

## ¿Cuál elegir?

La mejor forma de decidir es abrir un archivo que uses a menudo y probar varios temas.
Busca uno que te resulte cómodo de leer y que te permita distinguir con facilidad los
elementos del código.

Las capturas son de Justin Joyce y provienen de
[Every Built-In Vim Color Scheme (with screenshots)][vim-screenshots].
La apariencia puede variar según la terminal, la configuración y la versión de Vim.

[vim-screenshots]:
    https://justinjoyce.dev/every-built-in-vim-color-scheme-with-screenshots/
