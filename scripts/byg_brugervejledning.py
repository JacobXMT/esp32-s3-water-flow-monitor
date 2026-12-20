"""Byg docs/brugervejledning.html af docs/brugervejledning.kilde.html.

Kilden har tegningerne som Mermaid-tekst og henter tegneprogrammet fra internettet.
Den byggede fil har tegningerne tegnet ind som SVG og henter intet. Den kan derfor
åbnes på en telefon uden internet og uden at køre et program.

Kør: python scripts/byg_brugervejledning.py   (kræver playwright med chromium)
"""
import html
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROD = Path(__file__).resolve().parent.parent
KILDE = ROD / "docs" / "brugervejledning.kilde.html"
MAAL = ROD / "docs" / "brugervejledning.html"

tekst = KILDE.read_text(encoding="utf-8")
kilder = re.findall(r'<pre class="mermaid">\n(.*?)</pre>', tekst, flags=re.S)

with sync_playwright() as p:
    browser = p.chromium.launch()
    side = browser.new_page(viewport={"width": 760, "height": 1000}, color_scheme="light")
    side.goto(KILDE.as_uri())
    side.wait_for_function(
        "n => document.querySelectorAll('pre.mermaid svg').length === n", arg=len(kilder), timeout=60000
    )
    svger = side.eval_on_selector_all("pre.mermaid svg", "els => els.map(e => e.outerHTML)")
    browser.close()

assert len(svger) == len(kilder) > 0, (len(svger), len(kilder))
dele = iter(zip(svger, kilder))


def erstat(_match: re.Match) -> str:
    svg, kilde = next(dele)
    bred = " bred" if kilde.lstrip().startswith("sequenceDiagram") else ""
    return (
        f'<div class="tegning{bred}">{svg}</div>\n{_match.group(2)}\n'
        f"<details><summary>Tegningen som tekst (Mermaid), til at sætte ind i en chat</summary>"
        f"<pre>{html.escape(kilde)}</pre></details>"
    )


ud = re.sub(r'<pre class="mermaid">\n(.*?)</pre>\n(<figcaption>.*?</figcaption>)', erstat, tekst, flags=re.S)
ud = re.sub(r'<script type="module">.*?</script>\n', "", ud, flags=re.S)
ud = ud.replace(
    "<p>Tegningerne er skrevet som tekst (Mermaid). Siden henter tegneprogrammet fra internettet. "
    "Uden internet står tegningerne som tekst, der stadig kan læses.</p>",
    "<p>Filen henter intet fra internettet. Tegningerne er tegnet ind i filen.</p>",
)
ud = ud.replace(
    "</style>",
    "  .tegning { background: #fff; padding: .5rem; overflow-x: auto; border: 1px solid #cfd8dc; }\n"
    "  .tegning svg { display: block; margin: 0 auto; height: auto; }\n"
    "  .tegning.bred svg { min-width: 34rem; }\n"
    "  details { font-size: .85rem; margin-top: .3rem; } details pre { overflow-x: auto; }\n</style>",
)
assert "<script" not in ud and "cdn.jsdelivr" not in ud and 'class="mermaid"' not in ud
MAAL.write_text(ud, encoding="utf-8")
print(f"skrev {MAAL.relative_to(ROD)}: {len(svger)} tegninger, {len(ud) // 1024} kB")
