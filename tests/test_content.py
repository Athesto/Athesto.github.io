"""Comprobaciones del contenido Markdown del blog."""

import re
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
EXCLUDED = {".git", ".venv", "node_modules", "output", "__pycache__"}


def markdown_files():
    return sorted(
        path for path in ROOT.rglob("*.md")
        if not EXCLUDED.intersection(path.relative_to(ROOT).parts)
    )


def blog_files():
    articles = CONTENT / "articles"
    return sorted(
        path for folder in (articles, CONTENT / "pages")
        for path in folder.rglob("*.md")
        if "descartadas" not in path.relative_to(CONTENT).parts
    )


class MarkdownTests(unittest.TestCase):
    def test_line_width(self):
        errors = []
        for path in markdown_files():
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                width = len(line.expandtabs(4))
                if width > 90:
                    errors.append(f"{path.relative_to(ROOT)}:{number}: {width} columnas")
        self.assertFalse(errors, "Líneas de más de 90 columnas:\n" + "\n".join(errors))

    def test_front_matter(self):
        for path in blog_files():
            with self.subTest(file=str(path.relative_to(ROOT))):
                lines = path.read_text(encoding="utf-8").splitlines()
                self.assertTrue(lines and lines[0] == "---", "Falta el inicio de metadatos")
                self.assertIn("---", lines[1:], "Falta el cierre de metadatos")
                end = lines.index("---", 1)
                metadata = {}
                for line in lines[1:end]:
                    key, separator, value = line.partition(":")
                    self.assertTrue(separator and key.strip() and value.strip(),
                                    f"Metadato inválido: {line!r}")
                    self.assertNotIn(key.lower(), metadata, f"Metadato duplicado: {key}")
                    metadata[key.lower()] = value.strip()
                for field in ("title", "slug"):
                    self.assertTrue(metadata.get(field), f"Falta {field}")
                self.assertRegex(metadata["slug"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                for field in ("tags", "authors"):
                    if field in metadata:
                        self.assertNotRegex(metadata[field], r"[\[\]]",
                                            f"{field} debe ir sin corchetes")
                if "drafts" in path.relative_to(CONTENT).parts:
                    self.assertEqual(metadata.get("status"), "draft")
                    if "created" in metadata:
                        self.assertEqual(metadata["created"], path.name[:10])
                if path.is_relative_to(CONTENT / "articles"):
                    match = re.fullmatch(r"(\d{4}-\d{2}-\d{2})-(.+)\.md", path.name)
                    self.assertIsNotNone(match, "Nombre esperado: AAAA-MM-DD-slug.md")
                    if match is not None:
                        date.fromisoformat(match.group(1))
                        self.assertEqual(match.group(2), metadata["slug"])

    def test_fenced_code_blocks_are_closed(self):
        for path in blog_files():
            with self.subTest(file=str(path.relative_to(ROOT))):
                opening = None
                for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
                    if not match:
                        continue
                    fence, rest = match.groups()
                    if opening is None:
                        opening = (fence, number)
                    elif (fence[0] == opening[0][0] and len(fence) >= len(opening[0])
                          and not rest.strip()):
                        opening = None
                self.assertIsNone(opening, f"Bloque de código sin cerrar: {opening}")


if __name__ == "__main__":
    unittest.main()
