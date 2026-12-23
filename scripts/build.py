"""Build the website: python3 scripts/build.py <output folder>

Copies site/ (styles, images, legal pages) and adds the pages of every language,
made from pages/layout.html, pages/<language>/text.json (menu, footer) and
pages/<language>/<page>.html (content). {root} stands for the path to the top folder.
"""
import html
import json
import pathlib
import re
import shutil
import string
import sys

BASE = "https://consultancies.cloud/"
LANGUAGES = ["en-us", "en-gb", "de", "sr", "hr"]  # order in the menu, the first is the default
PAGES = ["index", "engineering", "demoota", "kubernetes", "experience", "contact"]
PROJECTS = ["demoota", "kubernetes"]

repo = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1])
if out.exists():
    sys.exit(f"{out} already exists.")
shutil.copytree(repo / "site", out)

layout = string.Template((repo / "pages/layout.html").read_text(encoding="utf-8"))
texts = {key: json.loads((repo / "pages" / key / "text.json").read_text(encoding="utf-8")) for key in LANGUAGES}


def plain(fragment):
    """The text of an HTML fragment, safe inside an attribute or a title."""
    return html.escape(html.unescape(re.sub(r"<[^>]+>", "", fragment)))


for key, text in texts.items():
    folder = repo / "pages" / key
    root = "../" if text["folder"] else ""
    for page in PAGES:
        content = (folder / f"{page}.html").read_text(encoding="utf-8")
        hero = ""
        title, description = "CLOUD CONSULTANCIES", text["description"]
        if page == "index":
            hero = (folder / "index.hero.html").read_text(encoding="utf-8")
        else:
            title = f"{text.get(page, 'demoOTA')} – {title}"
            after_heading = content.split("</h1>", 1)[1]
            description = plain(re.search(r"<p[^>]*>(.*?)</p>", after_heading, re.S)[1])

        address = "" if page == "index" else f"{page}.html"
        alternates = [f'<link rel="alternate" hreflang="{t["lang"]}" href="{BASE}{t["folder"]}{address}">' for t in texts.values()]
        alternates.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}{address}">')
        languages = [
            f'          <li><a href="{root}{t["folder"]}{page}.html" lang="{t["lang"]}" hreflang="{t["lang"]}"'
            + (' aria-current="true"' if t is text else "")
            + f'><img src="{root}flags/{t["flag"]}" alt="" width="24" height="18">{t["name"]}</a></li>'
            for t in texts.values()
        ]
        result = layout.substitute(
            text,
            title=title,
            description=description,
            alternates="\n".join(alternates),
            languages="\n".join(languages),
            in_projects=' class="here"' if page in PROJECTS else "",
            hero=hero,
            content=content,
        )
        # Mark the current page in the menu.
        menu_end = result.index("</nav>")
        menu = result[:menu_end].replace(f'<a href="{page}.html">', f'<a href="{page}.html" aria-current="page">')
        target = out / text["folder"] / f"{page}.html"
        target.parent.mkdir(exist_ok=True)
        target.write_text((menu + result[menu_end:]).replace("{root}", root), encoding="utf-8")
