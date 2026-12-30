"""The banner: a pencil sketch draws itself, then turns into a live product."""

import math
import random

from svgkit import BRONZE, DUSK, INK, LAMP, NIGHT, SOFT, rect, save, text

LOOP = 16          # seconds for one full cycle
SCREEN_W, SCREEN_H = 344, 226
rng = random.Random(7)


# --- Pencil sketch ---------------------------------------------------------

def _wobble(points, amount):
    return [(x + rng.uniform(-amount, amount), y + rng.uniform(-amount, amount)) for x, y in points]


def pencil_line(x1, y1, x2, y2):
    """A straight line the way a hand draws it: slightly bowed, slightly too long."""
    length = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    over = min(5, length * 0.05)
    bow = rng.uniform(-1, 1) * min(2.4, length * 0.015)
    (ax, ay), (bx, by) = _wobble(
        [(x1 - ux * over, y1 - uy * over), (x2 + ux * over, y2 + uy * over)], 0.9)
    mx, my = (ax + bx) / 2 - uy * bow, (ay + by) / 2 + ux * bow
    return f"M{ax:.1f} {ay:.1f}Q{mx:.1f} {my:.1f} {bx:.1f} {by:.1f}"


def pencil_box(x, y, w, h):
    corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
    return [pencil_line(*a, *b) for a, b in zip(corners, corners[1:])]


def pencil_circle(cx, cy, r):
    points = _wobble([(cx + r * math.cos(a / 10 * math.tau), cy + r * math.sin(a / 10 * math.tau))
                      for a in range(12)], r * 0.05)
    d = f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for (x1, y1), (x2, y2) in zip(points[1:], points[2:]):
        d += f"Q{x1:.1f} {y1:.1f} {(x1 + x2) / 2:.1f} {(y1 + y2) / 2:.1f}"
    return d


def sketch():
    """The same screen as product(), but in pencil. Strokes appear in drawing order."""
    strokes = []
    strokes += pencil_box(0, 8, 276, 184)
    strokes += [pencil_line(0, 28, 276, 28)]
    strokes += [pencil_circle(cx, 18, 3.4) for cx in (12, 23, 34)]
    strokes += [pencil_line(20, 66, 116, 66), pencil_line(20, 82, 92, 82)]
    strokes += [pencil_line(20, 104, 108, 104), pencil_line(20, 114, 100, 114)]
    strokes += pencil_box(20, 134, 66, 24)
    strokes += pencil_box(134, 46, 124, 128)
    strokes += [pencil_circle(212, 88, 15),
                "M134 146Q160 112 186 132T258 122", "M134 164Q176 140 212 154T258 148"]
    strokes += pencil_box(244, 36, 96, 184)
    strokes += pencil_box(252, 52, 80, 30)
    for row in range(3):
        for col in range(2):
            strokes += pencil_box(252 + col * 42, 92 + row * 40, 38, 34)
    strokes += [pencil_circle(271, 110, 8), pencil_circle(313, 110, 8)]

    step = 3.6 / len(strokes)
    paths = "".join(
        f'<path pathLength="1" class="pencil" style="animation-delay:{i * step:.2f}s" d="{d}"/>'
        for i, d in enumerate(strokes))
    return f'<g class="sketch" fill="none" stroke="{INK}" stroke-width="1.4">{paths}</g>'


# --- Finished product ------------------------------------------------------

ICONS = {
    "apple": '<path d="M0-4C-3-8-9-6-9 0S-4 10-1 9q1-.5 2 0C4 10 9 6 9 0S3-8 0-4Z"/>'
             '<path d="M0-5q0-4 4-6" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>',
    "drop": '<path d="M0-10C5-3 7 0 7 3.500A7 7 0 0 1-7 3.500C-7 0-5-3 0-10Z"/>',
    "house": '<path d="M-9 0 0-9 9 0H6V8H-6V0Z"/>',
    "heart": '<path d="M0 8C-12-1-8-9-3-8 0-7 0-4 0-4S0-7 3-8C8-9 12-1 0 8Z"/>',
    "ball": '<circle r="8"/>',
    "star": '<path d="M0-9 2.600-3 9-2.600 4 1.700 5.700 8 0 4.500-5.700 8-4 1.700-9-2.600-2.600-3Z"/>',
}


def product():
    browser = (
        rect(0, 8, 276, 184, "#f7efe2", 7)
        + f'<path d="M0 15a7 7 0 0 1 7-7h262a7 7 0 0 1 7 7v13H0Z" fill="#e6d8c2"/>'
        + "".join(f'<circle cx="{cx}" cy="18" r="3.200" fill="{c}"/>'
                  for cx, c in ((12, "#c0603f"), (23, "#d9a441"), (34, "#7d8f4e")))
        + rect(20, 61, 96, 10, "#2c2a1d", 2) + rect(20, 77, 72, 10, "#2c2a1d", 2)
        + rect(20, 102, 88, 4, "#a89a83", 2) + rect(20, 112, 80, 4, "#a89a83", 2)
        + rect(20, 134, 66, 24, "#4b5a2a", 12) + rect(36, 144, 34, 4, "#f7efe2", 2)
        + '<g clip-path="url(#pic)">' + rect(134, 46, 124, 128, "url(#sky)")
        + f'<circle cx="212" cy="88" r="15" fill="{LAMP}"/>'
        + '<path d="M134 146Q160 112 186 132T258 122V174H134Z" fill="#8a4f2c"/>'
        + '<path d="M134 164Q176 140 212 154T258 148V174H134Z" fill="#4b5a2a"/></g>'
    )
    cards = [("#9A4265", "heart"), ("#A8551F", "apple"), ("#0F766E", "drop"),
             ("#3F7A46", "ball"), ("#8A6E10", "house"), ("#5b4a8a", "star")]
    phone = rect(241, 33, 102, 190, NIGHT, 14) + rect(244, 36, 96, 184, "#fbfaf6", 11)
    phone += rect(252, 52, 80, 30, "#fff", 6, 'stroke="#d8d3c6"')
    phone += text("I want an apple", 292, 71, 10.5, "#2c2a1d", 500, "middle")
    for i, (colour, icon) in enumerate(cards):
        x, y = 252 + i % 2 * 42, 92 + i // 2 * 40
        phone += rect(x, y, 38, 34, colour, 7)
        phone += f'<g fill="#fff" transform="translate({x + 19} {y + 17})">{ICONS[icon]}</g>'
    return browser + phone


# --- Scene -----------------------------------------------------------------

def scene(x, y, scale):
    """Orbit ring, sketch, and the light that turns the sketch into the product."""
    cx, cy, r = SCREEN_W / 2, SCREEN_H / 2, 154
    return f"""<g transform="translate({x} {y}) scale({scale})">
<circle cx="{cx}" cy="{cy}" r="230" fill="url(#glow)"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LAMP}" stroke-opacity=".35"/>
<g class="orbit" style="transform-origin:{cx}px {cy}px"><circle cx="{cx + 108.9}" cy="{cy - 108.9}" r="18" fill="url(#dot)"/>
<circle cx="{cx + 108.9}" cy="{cy - 108.9}" r="5.500" fill="{LAMP}"/></g>
{sketch()}
<g class="live"><g class="wipe" clip-path="url(#screen)"><g class="hold">{product()}</g></g></g>
<g class="beam"><rect x="-26" y="0" width="28" height="{SCREEN_H}" fill="url(#beam)"/>
<rect x="0" y="0" width="1.600" height="{SCREEN_H}" fill="{LAMP}"/></g></g>"""


W = SCREEN_W + 4
CSS = f"""
.pencil{{stroke-dasharray:1 1.2;animation:draw {LOOP}s linear both}}
@keyframes draw{{0%{{stroke-dashoffset:1.100}}4%,72%{{stroke-dashoffset:0}}72.1%,100%{{stroke-dashoffset:1.100}}}}
.sketch{{opacity:0;animation:sketch {LOOP}s linear infinite}}
@keyframes sketch{{0%,38%{{opacity:.85}}42%,100%{{opacity:0}}}}
.pencil{{animation-iteration-count:infinite}}
.wipe,.hold,.beam{{animation-duration:{LOOP}s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.45,0,.3,1)}}
.wipe{{animation-name:wipe}}.hold{{animation-name:hold}}.beam{{animation-name:beam;opacity:0}}
@keyframes wipe{{0%,27%{{transform:translateX(-{W}px)}}42%,100%{{transform:none}}}}
@keyframes hold{{0%,27%{{transform:translateX({W}px)}}42%,100%{{transform:none}}}}
@keyframes beam{{0%,27%{{transform:none;opacity:0}}28%{{opacity:1}}41%{{opacity:1}}42%,100%{{transform:translateX({W}px);opacity:0}}}}
.live{{animation:live {LOOP}s linear infinite}}
@keyframes live{{0%,96%{{opacity:1}}100%{{opacity:0}}}}
.orbit{{animation:orbit {LOOP}s linear infinite}}
@keyframes orbit{{from{{transform:rotate(-135deg)}}to{{transform:rotate(225deg)}}}}
"""

DEFS = f"""
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{DUSK}"/><stop offset="1" stop-color="{NIGHT}"/></linearGradient>
<radialGradient id="glow"><stop stop-color="{BRONZE}" stop-opacity=".75"/><stop offset=".55" stop-color="{BRONZE}" stop-opacity=".22"/><stop offset="1" stop-color="{BRONZE}" stop-opacity="0"/></radialGradient>
<radialGradient id="dot"><stop stop-color="{LAMP}" stop-opacity=".7"/><stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#2b3350"/><stop offset=".7" stop-color="#c0744a"/></linearGradient>
<linearGradient id="beam"><stop stop-color="{LAMP}" stop-opacity="0"/><stop offset="1" stop-color="{LAMP}" stop-opacity=".45"/></linearGradient>
<clipPath id="pic"><rect x="134" y="46" width="124" height="128" rx="5"/></clipPath>
<clipPath id="screen"><rect x="-2" y="0" width="{W}" height="{SCREEN_H}"/></clipPath>
"""

TITLE = "Muhammad Hamza Habib. Full-stack developer and AI student. A pencil sketch of an app turns into the finished product."


def frame(w, h):
    return (f'<clipPath id="card"><rect width="{w}" height="{h}" rx="14"/></clipPath>',
            rect(0, 0, w, h, "url(#bg)"))


def build():
    clip, bg = frame(846, 330)
    left = (
        text("Muhammad", 40, 100, 50, INK, 300)
        + text("Hamza Habib", 40, 154, 54, INK, 500)
        + text("Full-stack developer and AI student.", 42, 200, 19.5, SOFT)
        + text("I take ideas from first sketch to live product.", 42, 227, 19.5, SOFT)
        + f'<circle cx="48" cy="268" r="11" fill="url(#dot)"/><circle cx="48" cy="268" r="4.500" fill="{LAMP}"/>'
        + text("Open to remote work", 64, 274, 18.5, LAMP, 500)
    )
    save("hero.svg", 846, 330, TITLE,
         f'<g clip-path="url(#card)">{bg}{scene(470, 58, 0.97)}{left}</g>', CSS, DEFS + clip, gap=14)

    clip, bg = frame(400, 520)
    top = (
        text("Muhammad", 26, 66, 44, INK, 300)
        + text("Hamza Habib", 26, 116, 49, INK, 500)
        + text("Full-stack developer and AI student.", 28, 156, 19, SOFT)
        + text("I take ideas from first sketch to live product.", 28, 182, 17.5, SOFT)
        + f'<circle cx="34" cy="212" r="11" fill="url(#dot)"/><circle cx="34" cy="212" r="4.500" fill="{LAMP}"/>'
        + text("Open to remote work", 50, 218, 18.5, LAMP, 500)
    )
    save("hero-mobile.svg", 400, 520, TITLE,
         f'<g clip-path="url(#card)">{bg}{scene(37, 262, 0.95)}{top}</g>', CSS, DEFS + clip, gap=14)


if __name__ == "__main__":
    build()
