"""A year of GitHub activity as a street at night.

Each building is a month and each window is a day. A window is lit if there was
activity that day, and brighter on busier days. Busier months are taller.

    GITHUB_TOKEN=... python scripts/skyline.py --user hamzahabib2024 --out dist

The workflow in .github/workflows/skyline.yml runs this once a day.
"""

import argparse
import datetime as dt
import json
import math
import os
import random
import urllib.request
from pathlib import Path

import svgkit
from svgkit import DIM, INK, LAMP, LINE, NIGHT, rect, save, text

QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }"""

WINDOW_COLOURS = ("#27303b", "#8a6636", "#c4924f", "#f3c277", "#ffe9bd")
WALLS = ("#18212c", "#1d2430", "#151d28", "#212833")


# --- Data ------------------------------------------------------------------

def fetch(user, token):
    """Return (total, {date: count}) for the past year from the GitHub API."""
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": user}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": user})
    with urllib.request.urlopen(request, timeout=30) as response:
        reply = json.load(response)
    if reply.get("errors") or not reply["data"]["user"]:
        raise SystemExit(f"GitHub API error: {reply.get('errors') or 'user not found'}")
    calendar = reply["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = {d["date"]: d["contributionCount"] for w in calendar["weeks"] for d in w["contributionDays"]}
    return calendar["totalContributions"], days


def by_month(days):
    """Group days into months, oldest first, keeping the latest twelve."""
    months = {}
    for date, count in sorted(days.items()):
        months.setdefault(date[:7], []).append((dt.date.fromisoformat(date), count))
    return list(months.values())[-12:]


def brightness(count):
    """0 is dark. The steps grow quickly because a few days are very busy."""
    return sum(count >= step for step in (1, 3, 10, 30))


# --- Drawing ---------------------------------------------------------------

def roof(kind, x, y, w, wall):
    if kind == 0:   # water tank
        return (rect(round(x + w * .58 + 1, 1), y - 5, 2, 5, LINE) + rect(round(x + w * .58 + 11, 1), y - 5, 2, 5, LINE)
                + rect(round(x + w * .58 - 2, 1), y - 17, 18, 12, "#2c3a49", 3))
    if kind == 1:   # aerial
        return f'<path d="M{x + w * .3:.1f} {y}v-20M{x + w * .3 - 6:.1f} {y - 16}h12M{x + w * .3 - 4:.1f} {y - 11}h8" stroke="{LINE}" stroke-width="1.500"/>'
    if kind == 2:   # stair room
        return rect(round(x + w * .14, 1), y - 11, round(w * .36, 1), 11, wall)
    return rect(x - 2, y - 4, w + 4, 4, "#2c3a49")   # parapet


def building(month, index, x, ground, width, tallest, max_height):
    total = sum(count for _, count in month)
    height = round(62 + (max_height - 62) * math.sqrt(total / tallest))
    top, wall = ground - height, WALLS[index % len(WALLS)]
    out = roof(index % 4, x, top, width, wall) + rect(x, top, width, height, wall)

    first = month[0][0].replace(day=1)
    offset = (first.weekday() + 1) % 7                    # Sunday is the top floor
    columns = (offset + 30) // 7 + 1
    col_w, row_h = (width - 6) / columns, (height - 16) / 7
    for day, count in month:
        cell = offset + day.day - 1
        wx, wy = x + 3 + cell // 7 * col_w + 1, top + 5 + cell % 7 * row_h
        level = brightness(count)
        light = f' class="w" style="animation-delay:{0.2 + (index * 5 + cell // 7) * 0.035:.2f}s"' if level else ""
        out += (f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{col_w - 2:.1f}" height="{row_h - 3:.1f}" rx=".8" '
                f'fill="{WINDOW_COLOURS[level]}"{light}/>')
    out += text(month[0][0].strftime("%b"), x + width / 2, ground + 20, 14, DIM, 400, "middle")
    return out


def street(months, x, ground, width, tallest, max_height, start=0):
    gap = 6
    w = round((width - gap * (len(months) - 1)) / len(months), 1)
    out = "".join(building(m, start + i, round(x + i * (w + gap), 1), ground, w, tallest, max_height)
                  for i, m in enumerate(months))
    return out + rect(x - 8, ground, width + 16, 1.5, LINE)


def sky(width, height, moon):
    rng = random.Random(3)
    stars = "".join(
        f'<circle cx="{rng.uniform(10, width - 10):.0f}" cy="{rng.uniform(8, height * .42):.0f}" r="{rng.choice((.6, .8, 1.1))}" '
        f'fill="{INK}" fill-opacity="{rng.uniform(.25, .7):.2f}"/>' for _ in range(width // 14))
    return (rect(0, 0, width, height, "url(#sky)") + stars
            + f'<circle cx="{moon[0]}" cy="{moon[1]}" r="46" fill="url(#moon)"/><circle cx="{moon[0]}" cy="{moon[1]}" r="10" fill="{LAMP}"/>')


CSS = ".w{animation:lit .5s ease-out both}@keyframes lit{from{opacity:0}to{opacity:1}}"


def draw(name, width, height, moon, body, title):
    defs = (
        f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{NIGHT}"/><stop offset="1" stop-color="#3a2a26"/></linearGradient>'
        f'<radialGradient id="moon"><stop stop-color="{LAMP}" stop-opacity=".45"/><stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient>'
        f'<clipPath id="card"><rect width="{width}" height="{height}" rx="14"/></clipPath>')
    save(name, width, height, title, f'<g clip-path="url(#card)">{sky(width, height, moon)}{body}</g>', CSS, defs, gap=12)


def build(total, days):
    months = by_month(days)
    tallest = max(max(sum(c for _, c in m) for m in months), 1)
    headline = f"{total:,} contributions in the past year"
    title = f"{headline}, drawn as a street at night. Each building is a month and each window is a day."

    body = text(headline, 28, 42, 21, INK, 500) + street(months, 28, 252, 790, tallest, 168)
    draw("skyline.svg", 846, 286, (560, 46), body, title)

    half = (len(months) + 1) // 2
    body = (text(headline, 22, 38, 20, INK, 500)
            + street(months[:half], 22, 212, 356, tallest, 138)
            + street(months[half:], 22, 402, 356, tallest, 138, half))
    draw("skyline-mobile.svg", 400, 436, (368, 66), body, title)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--user", default="hamzahabib2024")
    parser.add_argument("--out", type=Path, default=svgkit.ASSETS)
    parser.add_argument("--data", type=Path, help='offline copy: {"total": 0, "days": {"2026-01-01": 0}}')
    args = parser.parse_args()
    svgkit.ASSETS = args.out.resolve()
    if args.data:
        saved = json.loads(args.data.read_text())
        build(saved["total"], saved["days"])
    else:
        build(*fetch(args.user, os.environ["GITHUB_TOKEN"]))


if __name__ == "__main__":
    main()
