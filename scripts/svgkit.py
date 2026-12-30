"""Small helpers shared by every drawing script.

GitHub shows README images in a sandbox where web fonts never load, so text is
drawn as outlines. The outlines come from data/jost.json, which means the
scripts run on a plain Python install with no packages.
"""

import base64
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
ASSETS = HERE.parent / "assets"

# Colours from hamzahabib2024.vercel.app
DUSK = "#1c1518"
NIGHT = "#0b1119"
INK = "#f8efe4"
SOFT = "#cdd0d4"
DIM = "#a3aeb8"
LINE = "#3a4650"
LAMP = "#f3c277"
BRONZE = "#7a4b20"

_FONT = json.loads((HERE / "data/jost.json").read_text(encoding="utf-8"))
_URDU = json.loads((HERE / "data/urdu.json").read_text(encoding="utf-8"))


def text_width(value, size, weight=400):
    """Width of a line of Jost text in pixels."""
    font = _FONT[str(weight)]
    units = sum(font["glyphs"][c][0] for c in value)
    units += sum(font["kern"].get(a + b, 0) for a, b in zip(value, value[1:]))
    return units * size / font["upm"]


def text(value, x, y, size, fill, weight=400, anchor="start", extra=""):
    """Draw one line of Jost text as a path. y is the baseline."""
    font = _FONT[str(weight)]
    scale = size / font["upm"]
    if anchor != "start":
        x -= text_width(value, size, weight) * (0.5 if anchor == "middle" else 1)
    parts, pen = [], 0
    for i, char in enumerate(value):
        advance, outline = font["glyphs"][char]
        if outline:
            parts.append(f'<path transform="translate({pen})" d="{outline}"/>')
        pen += advance + font["kern"].get(value[i:i + 2], 0)
    return (
        f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) '
        f'scale({scale:.4f} {-scale:.4f})" {extra}>{"".join(parts)}</g>'
    )


def urdu(key, right, y, size, fill):
    """Draw a pre-shaped Urdu phrase that ends at the given right edge."""
    phrase = _URDU[key]
    scale = size / phrase["upm"]
    x = right - phrase["width"] * scale
    return (
        f'<path fill="{fill}" transform="translate({x:.1f} {y}) '
        f'scale({scale:.4f} {-scale:.4f})" d="{phrase["d"]}"/>'
    )


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def photo(name, x, y, w, h, extra=""):
    """Embed a picture from scripts/source, cropped to fill the box."""
    data = base64.b64encode((HERE / "source" / name).read_bytes()).decode()
    return (
        f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMin slice" '
        f'href="data:image/jpeg;base64,{data}" {extra}/>'
    )


def save(name, width, height, title, body, css="", defs="", gap=0):
    """Write a complete SVG file. Anyone who asks for less motion gets a still.

    gap adds clear space under the picture, because a README has no margins.
    """
    height += gap
    style = ""
    if css:
        style = f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img"><title>{escape(title)}</title>'
        f"{style}<defs>{defs}</defs>{body}</svg>"
    )
    path = ASSETS / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")
    print(f"{path.relative_to(ASSETS.parent)}  {len(svg) / 1024:.0f} KB")
