"""The link buttons and the labelled technology badges."""

import json

from svgkit import DUSK, HERE, INK, LAMP, LINE, rect, save, text, text_width

ICONS = json.loads((HERE / "data/icons.json").read_text(encoding="utf-8"))  # Simple Icons, CC0

# Brand colours, lightened where the original is too dark to see on DUSK
BRANDS = {
    "Next.js": "#ffffff", "React": "#61dafb", "TypeScript": "#5a9fe0", "Node.js": "#6cc04a",
    "Express": "#ffffff", "MongoDB": "#5cb85c", "Supabase": "#3fcf8e",
    "Python": "#6aa9dc", "PyTorch": "#f2684c", "OpenCV": "#8f7cf5", "Flutter": "#54c5f8",
}

# Drawn here because these have no logo
DRAWN = {
    "LLMs": '<path d="M4 4h16v12H11l-5 4v-4H4Z"/><path d="M8 8.500h8M8 12h5"/>',
    "RAG": '<path d="M5 3h9l4 4v5M5 3v18h6M14 3v4h4"/><circle cx="16" cy="16" r="3.500"/><path d="m18.700 18.700 2.800 2.800"/>',
    "Agentic AI": '<circle cx="12" cy="5" r="2.500"/><circle cx="5" cy="18" r="2.500"/><circle cx="19" cy="18" r="2.500"/><path d="M10.800 7.300 6.200 15.700M13.200 7.300l4.600 8.400M7.500 18h9"/>',
    "Oracle SQL": '<ellipse cx="12" cy="5.500" rx="8" ry="3"/><path d="M4 5.500v13c0 1.700 3.600 3 8 3s8-1.300 8-3v-13M4 12c0 1.700 3.600 3 8 3s8-1.300 8-3"/>',
}


def slug(name):
    return name.lower().replace(".", "").replace(" ", "-")


def badge(name):
    if name in ICONS:
        icon = f'<path fill="{BRANDS[name]}" d="{ICONS[name]}"/>'
    else:
        icon = f'<g fill="none" stroke="{LAMP}" stroke-width="1.800" stroke-linejoin="round" stroke-linecap="round">{DRAWN[name]}</g>'
    width = round(text_width(name, 16, 400) + 52)
    body = (rect(.5, .5, width - 1, 35, DUSK, 8, f'stroke="{LINE}"')
            + f'<g transform="translate(12 9) scale(.75)">{icon}</g>' + text(name, 39, 23.500, 16, INK))
    save(f"tech/{slug(name)}.svg", width, 36, name, body)


def button(filename, label, primary=False):
    width = round(text_width(label, 17, 500) + 44)
    if primary:
        body = rect(0, 0, width, 42, LAMP, 21) + text(label, width / 2, 27, 17, DUSK, 500, "middle")
    else:
        body = rect(.5, .5, width - 1, 41, DUSK, 20.5, f'stroke="{LINE}"') + text(label, width / 2, 27, 17, INK, 500, "middle")
    save(f"links/{filename}.svg", width, 42, label, body)


def build():
    for name in [*BRANDS, *DRAWN]:
        badge(name)
    button("email", "Email me", primary=True)
    button("portfolio", "Portfolio")
    button("cv", "View CV")
    button("linkedin", "LinkedIn")


if __name__ == "__main__":
    build()
