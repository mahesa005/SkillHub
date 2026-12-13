#!/usr/bin/env python3
"""Build a highlight-ready study note page from an article HTML fragment.

Usage:
  python build_note.py --content article.html --title "My note" \
      --description "Two to four plain sentences about the page" \
      --prefix my-note --out index.html

--content  file with the article body only (h1, h2, p, table, figure ...), no <html>, no <script>
--prefix   short kebab-case name used for the browser-storage keys
"""
import argparse, html, pathlib, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("--content", required=True)
ap.add_argument("--title", required=True)
ap.add_argument("--description", required=True)
ap.add_argument("--prefix", required=True)
ap.add_argument("--out", required=True)
a = ap.parse_args()

if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.prefix):
    sys.exit("prefix must be kebab-case (letters, digits, hyphens)")
if len(a.description) > 600:
    sys.exit("description must be under 600 characters")

tpl = (pathlib.Path(__file__).parent.parent / "assets" / "note-template.html").read_text(encoding="utf-8")
body = pathlib.Path(a.content).read_text(encoding="utf-8")

if re.search(r"<script|<html|<body|</article", body, re.I):
    sys.exit("content must be a plain fragment: no <script>, <html>, <body> or </article>")
if "{{" in body:
    sys.exit("content contains '{{', which collides with the template placeholders")

out = (tpl.replace("{{TITLE}}", html.escape(a.title))
          .replace("{{DESCRIPTION}}", html.escape(a.description, quote=True))
          .replace("{{PREFIX}}", a.prefix)
          .replace("{{ARTICLE_HTML}}", body))
pathlib.Path(a.out).write_text(out, encoding="utf-8")
print(f"wrote {a.out} ({len(out)//1024} KB)")
