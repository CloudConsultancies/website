"""Write the postal address into the legal pages of a copy of the site.

The address is kept in the repository secret IMPRESSUM_ADDRESS (one line per
address line), so it never appears in the public repository.
Usage: IMPRESSUM_ADDRESS=... python3 scripts/fill_address.py <site folder>
"""
import html
import os
import pathlib
import sys

PLACEHOLDER = '<span class="blank">Anschrift: wird beim Veröffentlichen eingetragen</span>'

lines = [l.strip() for l in os.environ.get("IMPRESSUM_ADDRESS", "").splitlines() if l.strip()]
if len(lines) < 2:
    sys.exit("IMPRESSUM_ADDRESS is missing or incomplete: use one line for the street and one for postcode and city.")

for name in ("impressum.html", "datenschutz.html"):
    page = pathlib.Path(sys.argv[1], name)
    text = page.read_text(encoding="utf-8")
    if text.count(PLACEHOLDER) != 1:
        sys.exit(f"{name}: expected the address placeholder exactly once.")
    page.write_text(text.replace(PLACEHOLDER, "<br>".join(map(html.escape, lines))), encoding="utf-8")
