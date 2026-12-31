"""Comprueba la salida de vista previa y publicación de Pelican."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "pelican_app"


class BuildTests(unittest.TestCase):
    def build(self, output, settings, *extra_args):
        return subprocess.run(
            [sys.executable, "-m", "pelican", "../content", "-s", settings,
             "-o", str(output), "--delete-output-directory", *extra_args],
            cwd=APP, capture_output=True, text=True, check=True,
        )

    def test_production_is_clean_and_excludes_unpublished_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            output.mkdir()
            (output / "old.html").write_text("antiguo", encoding="utf-8")
            self.build(output, "publishconf.py")
            self.assertFalse((output / "old.html").exists())
            self.assertFalse((output / "drafts").exists())
            self.assertFalse((output / "static/vim-color-schemes").exists())
            self.assertTrue((output / "post/rust-princess/index.html").exists())
            self.assertTrue((output / "static/comics/rust-princess.png").exists())
            index = (output / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("Temas de color incluidos en Vim", index)
            self.assertIn("18 de agosto de 2026", index)
            self.assertIn('theme/shared/base.css', index)
            self.assertIn('theme/paper-ink/theme.css', index)
            self.assertIn('theme/pixel-field/theme.css', index)
            for resource in (
                "shared/theme.js",
                "shared/wallpaper.js",
                "shared/base.css",
                "paper-ink/layout.css",
                "paper-ink/theme.css",
                "pixel-field/layout.css",
                "pixel-field/theme.css",
                "pixel-field/animations.css",
                "pixel-field/assets/landscape.webp",
                "pixel-field/assets/workshop.webp",
            ):
                self.assertTrue((output / "theme" / resource).is_file(), resource)
            article = (output / "post/rust-princess/index.html").read_text(encoding="utf-8")
            self.assertIn('href="../../tag/comic.html"', article)
            site = "https://athesto.github.io"
            for meta in (
                f'<link rel="canonical" href="{site}/post/rust-princess/">',
                '<meta property="og:type" content="article">',
                f'<meta property="og:url" content="{site}/post/rust-princess/">',
                '<meta property="og:title" content="Como salvar a una princesa, versión Rust">',
                f'<meta property="og:image" content="{site}/static/comics/rust-princess.png">',
                '<meta property="article:tag" content="comic">',
                '<meta name="twitter:card" content="summary_large_image">',
            ):
                self.assertIn(meta, article)
            wide = f'<meta property="og:image" content="{site}/static/img/preview-wide.png">'
            square = f'<meta property="og:image" content="{site}/static/img/preview-square.png">'
            default_images = (
                index,
                (output / "acerca-de/index.html").read_text(encoding="utf-8"),
                (output / "post/hello-world/index.html").read_text(encoding="utf-8"),
            )
            for page in default_images:
                self.assertLess(page.index(square), page.index(wide))
                for meta in (
                    '<meta property="og:image:width" content="1200">',
                    '<meta property="og:image:height" content="630">',
                    '<meta property="og:image:height" content="1200">',
                    '<meta property="og:image:type" content="image/png">',
                    '<meta property="og:image:alt" content="Terminal translúcida',
                    f'<meta name="twitter:image" content="{site}/static/img/preview-wide.png">',
                    '<meta name="twitter:image:alt" content="Terminal translúcida',
                    '<meta name="twitter:title" content=',
                    '<meta name="twitter:description" content=',
                ):
                    self.assertIn(meta, page)
                self.assertEqual(page.count('<meta property="og:image:type"'), 2)
            for filename, height in (("preview-wide.png", 630), ("preview-square.png", 1200)):
                asset = output / "static/img" / filename
                png = asset.read_bytes()
                self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(int.from_bytes(png[16:20], "big"), 1200)
                self.assertEqual(int.from_bytes(png[20:24], "big"), height)
                self.assertLessEqual(len(png), 300 * 1024)
            self.assertNotIn(wide, article)
            self.assertNotIn(square, article)
            self.assertNotIn('property="og:image:height"', article)
            overridden = (output / "post/el-which-que-necesita-powershell/index.html").read_text(
                encoding="utf-8"
            )
            override_url = "https://github.com/user-attachments/assets/f9642eeb-4adb-4502-bd5d-b0ac8722244c"
            self.assertIn(f'<meta property="og:image" content="{override_url}">', overridden)
            self.assertIn(f'<meta name="twitter:image" content="{override_url}">', overridden)
            self.assertNotIn(wide, overridden)
            self.assertNotIn(square, overridden)
            for filename in ("wallpaper-2.webp", "social-card.svg", "social-card.png"):
                self.assertTrue((output / "static/img" / filename).is_file(), filename)
            for filename in (
                "normal/dawn.webp", "normal/day.webp", "normal/dusk.webp",
                "normal/night.webp", "christmas/night.webp",
            ):
                asset = output / "static/img/wallpapers-simon-bolivar" / filename
                self.assertTrue(asset.is_file(), filename)
                self.assertLessEqual(asset.stat().st_size, 200 * 1024)
            self.assertIn('<meta property="og:image:width" content="1200">', index)
            self.assertIn('<meta property="og:image:height" content="630">', index)
            self.assertIn(
                f'<meta name="twitter:image" content="{site}/static/comics/rust-princess.png">',
                article,
            )
            tag_page = (output / "tag/comic.html").read_text(encoding="utf-8")
            self.assertIn("Entradas: comic", tag_page)
            tags_page = (output / "tags.html").read_text(encoding="utf-8")
            self.assertIn("<h1>Etiquetas</h1>", tags_page)
            self.assertIn('id="contenido"', tags_page)
            self.assertTrue((output / "acerca-de/index.html").exists())

    def test_fuzzy_parallax_is_opt_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            script = 'theme/shared/fuzzy-parallax.js'
            for enabled in (False, True, False):
                self.build(output, "publishconf.py", "--extra-settings",
                           "FEATURE_FLAGS=" + json.dumps({"fuzzy_parallax": enabled}))
                index = (output / "index.html").read_text(encoding="utf-8")
                article = (output / "post/rust-princess/index.html").read_text(
                    encoding="utf-8"
                )
                for page in (index, article):
                    self.assertEqual(script in page, enabled)
                    self.assertIn('class="wallpaper"', page)
                    self.assertIn('class="wallpaper-layer"', page)

    def test_preview_contains_draft_and_its_images(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            self.build(output, "pelicanconf.py")
            self.assertTrue((output / "drafts/temas-de-color-de-vim.html").exists())
            self.assertTrue((output / "static/vim-color-schemes/01-delek.png").exists())
            self.assertFalse((output / "drafts/proyecto-lambda.html").exists())


if __name__ == "__main__":
    unittest.main()
