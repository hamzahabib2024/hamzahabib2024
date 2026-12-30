"""One picture per project, each showing the thing that project does.

Loka Olive uses real screenshots of the live shop. Composed Image Retrieval uses
a real result from the model. The other three are drawings of how the code works.
"""

from svgkit import photo, rect, save, text, text_width, urdu

W, H = 400, 250


def tile(name, title, background, body, css="", defs=""):
    clip = f'<clipPath id="card"><rect width="{W}" height="{H}" rx="10"/></clipPath>'
    save(name, W, H, title, f'<g clip-path="url(#card)">{rect(0, 0, W, H, background)}{body}</g>', css, clip + defs, gap=16)


# --- Loka Olive: the same shop in English and Urdu -------------------------

BAR = 20   # height of the browser's address bar


def browser(x, y, w, h, addresses, content, clip):
    """A browser window. addresses is ready-made SVG, content is clipped to the page area."""
    dots = "".join(f'<circle cx="{x + 12 + i * 10}" cy="{y + 10}" r="2.800" fill="#8d8a6c"/>' for i in range(3))
    top = y + BAR
    shape = (f'<clipPath id="{clip}"><path d="M{x} {top}h{w}v{h - 8}a8 8 0 0 1-8 8h-{w - 16}a8 8 0 0 1-8-8Z"/></clipPath>')
    window = (f'<path d="M{x} {y + 8}a8 8 0 0 1 8-8h{w - 16}a8 8 0 0 1 8 8v{BAR - 8}H{x}Z" fill="#3b4020"/>{dots}{addresses}'
              f'<g clip-path="url(#{clip})">{content}</g>')
    return shape, window


def address(value, centre, y, css_class=""):
    label = text(value, centre, y + 14, 11.5, "#d9d2b4", 400, "middle")
    return f'<g class="{css_class}">{label}</g>' if css_class else label


def loka():
    olive = "#262b12"
    title = "Loka Olive home page in English, scrolling to the bottles, and the same page in Urdu laid out right to left"

    # Wide: both languages side by side
    w, h, y = 384, 213, 36
    top = y + BAR
    english = f'<g class="scroll">{photo("loka-en.jpg", 26, top, w, h)}{photo("loka-shop.jpg", 26, top + h, w, h)}</g>'
    clip_en, left = browser(26, y, w, h, address("lokaolives.com/en", 26 + w / 2, y), english, "en")
    clip_ur, right = browser(436, y, w, h, address("lokaolives.com/ur", 436 + w / 2, y),
                             photo("loka-ur.jpg", 436, top, w, h), "ur")
    css = (".scroll{animation:scroll 12s cubic-bezier(.6,0,.3,1) infinite}"
           f"@keyframes scroll{{0%,30%{{transform:none}}42%,84%{{transform:translateY(-{h}px)}}96%,100%{{transform:none}}}}")
    save("loka-olive.svg", 846, 306, title, rect(0, 0, 846, 306, olive, 14) + left + right,
         css, clip_en + clip_ur, gap=4)

    # Phone: one window that switches language
    w, h, y = 368, 204, 14
    top = y + BAR
    pages = (f'<g class="scroll">{photo("loka-en.jpg", 16, top, w, h)}{photo("loka-shop.jpg", 16, top + h, w, h)}</g>'
             f'<g class="urdu">{photo("loka-ur.jpg", 16, top, w, h)}</g>')
    bar = address("lokaolives.com/en", 200, y, "english") + address("lokaolives.com/ur", 200, y, "urdu")
    clip, window = browser(16, y, w, h, bar, pages, "page")
    css = (".scroll,.urdu,.english{animation:14s ease-in-out infinite}.english{opacity:0;animation-name:english}"
           ".scroll{animation-name:scroll}.urdu{animation-name:urdu}"
           f"@keyframes scroll{{0%,24%{{transform:none}}34%,66%{{transform:translateY(-{h}px)}}72%,100%{{transform:none}}}}"
           "@keyframes urdu{0%,62%{opacity:0}65%,96%{opacity:1}100%{opacity:0}}"
           "@keyframes english{0%,62%{opacity:1}65%,96%{opacity:0}100%{opacity:1}}")
    save("loka-olive-mobile.svg", W, H, title, rect(0, 0, W, H, olive, 10) + window, css, clip, gap=4)


# --- AutiMate: two taps become a sentence ----------------------------------

ICONS = {
    "want": '<path d="M-7-3V-12a3 3 0 0 1 6 0v7l8 2q4 1 3 5l-2 9q-1 3-4 3H-2q-2 0-4-2l-8-9q1-3 4-2l3 1.500Z"/>',
    "apple": '<path d="M0-6C-5-12-15-9-15 1S-7 17-2 15q2-.8 4 0C7 17 15 11 15 1S5-12 0-6Z"/>'
             '<path d="M0-7q0-7 7-10" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>',
    "water": '<path d="M0-17C8-5 12 0 12 5A12 12 0 0 1-12 5C-12 0-8-5 0-17Z"/>',
    "banana": '<path d="M-15-9q1 21 25 21 5 0 6-4-20-1-25-20-6-2-6 3Z"/>',
}


def autimate():
    cards = [("want", "I want", "#9A4265"), ("apple", "apple", "#A8551F"),
             ("water", "water", "#A8551F"), ("banana", "banana", "#A8551F")]
    body = rect(16, 16, 368, 84, "#fff", 12, 'stroke="#d5dad7" stroke-width="1.500"')
    body += '<g class="word1">' + text("I want", 34, 66, 23, "#0F1A19", 500) + "</g>"
    body += ('<g class="sentence">' + rect(26, 40, 150, 38, "#fff")
             + text("I want an apple.", 34, 66, 23, "#0F1A19", 500)
             + urdu("apple_boy", 368, 60, 19, "#0F766E") + "</g>")
    for i, (icon, label, colour) in enumerate(cards):
        x, y = 16 + i * 94, 116
        tap = f' class="tap{i + 1}" style="transform-origin:{x + 43}px {y + 59}px"' if i < 2 else ""
        body += (
            f"<g{tap}>" + rect(x, y, 86, 118, "#fff", 12, f'stroke="{colour}" stroke-width="2"')
            + f'<path d="M{x} {y + 12}a12 12 0 0 1 12-12h62a12 12 0 0 1 12 12v4H{x}Z" fill="{colour}"/>'
            + f'<g color="{colour}" fill="{colour}" transform="translate({x + 43} {y + 57})">{ICONS[icon]}</g>'
            + text(label, x + 43, y + 104, 16.5, "#0F1A19", 500, "middle") + "</g>"
        )
        if i < 2:
            body += f'<circle class="touch{i + 1}" cx="{x + 50}" cy="{y + 64}" r="22" fill="{colour}" fill-opacity="0"/>'
    css = """
.word1,.sentence,.tap1,.tap2,.touch1,.touch2{animation:9s ease-in-out infinite}
.word1{animation-name:w1}@keyframes w1{0%,11%{opacity:0}13%,97%{opacity:1}100%{opacity:0}}
.sentence{animation-name:st}@keyframes st{0%,30%{opacity:0}33%,97%{opacity:1}100%{opacity:0}}
.tap1{animation-name:t1}@keyframes t1{0%,7%,14%,100%{transform:none}10%{transform:scale(.92)}}
.tap2{animation-name:t2}@keyframes t2{0%,23%,30%,100%{transform:none}26%{transform:scale(.92)}}
.touch1{animation-name:o1}@keyframes o1{0%,6%,15%,100%{fill-opacity:0}10%{fill-opacity:.32}}
.touch2{animation-name:o2}@keyframes o2{0%,22%,31%,100%{fill-opacity:0}26%{fill-opacity:.32}}
"""
    tile("autimate.svg", "Drawing of AutiMate: tapping the I want card and the apple card makes the sentence I want an apple, in English and Urdu",
         "#eef2f0", body, css)


# --- Composed Image Retrieval: a real query and its real top four ----------

def retrieval():
    dark = "#23262b"
    body = '<g>' + photo("cir-ref.jpg", 18, 16, 74, 100, 'clip-path="url(#q)"') + "</g>"
    body += f'<path d="M112 58v16M104 66h16" stroke="{dark}" stroke-width="2.500" stroke-linecap="round"/>'
    for i, line in enumerate(("“a church building", "with a tall narrow", "clock tower”")):
        body += text(line, 136, 46 + i * 25, 20.5, dark, 400)
    clips = '<clipPath id="q"><rect x="18" y="16" width="74" height="100" rx="5"/></clipPath>'
    for i, score in enumerate(("0.569", "0.558", "0.514", "0.513")):
        x, y, w, h = 18 + i * 93, 130, 85, 84
        clips += f'<clipPath id="r{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/></clipPath>'
        body += (f'<g class="hit" style="animation-delay:{0.5 + i * 0.35:.2f}s">'
                 + photo(f"cir-{i + 1}.jpg", x, y, w, h, f'clip-path="url(#r{i})"')
                 + text(score, x + w / 2, 234, 14.5, dark, 500, "middle") + "</g>")
    css = (".hit{animation:hit .5s ease-out both}"
           "@keyframes hit{from{opacity:0}to{opacity:1}}")
    tile("image-retrieval.svg", "A real query: a church photo plus the words a church building with a tall narrow clock tower, with the top four matches and their similarity scores",
         "#f1efe9", body, css, clips)


# --- Class Recording Automation: match by time, then file --------------------

def recordings():
    pale, blue, amber = "#dbe7f3", "#7fb2e5", "#f3c277"
    centre = 200
    body = text("One Meet link, three recordings", 20, 36, 18.5, pale, 500)
    body += (f'<rect class="window" x="{centre - 62}" y="52" width="124" height="106" rx="8" fill="{amber}" '
             f'fill-opacity=".13" stroke="{amber}" stroke-dasharray="4 4"/>')
    body += text("class at 10:00", centre, 71, 14.5, amber, 500, "middle")
    body += f'<path d="M20 146H380" stroke="{blue}" stroke-opacity=".5" stroke-width="1.500"/>'
    for i, (x, label) in enumerate(((78, "Mon 10:02"), (centre, "Wed 10:03"), (322, "Fri 10:01"))):
        chosen = i == 1
        clip = (rect(x - 32, 82, 64, 40, amber if chosen else "#2b4a68", 6)
                + f'<path d="M{x - 6} 93v18l15-9Z" fill="{"#17324d" if chosen else blue}"/>')
        if chosen:
            body += rect(x - 32, 82, 64, 40, "none", 6, f'stroke="{amber}" stroke-opacity=".5"')
            clip = f'<g class="file">{clip}</g>'
        body += clip + f'<circle cx="{x}" cy="146" r="3.500" fill="{amber if chosen else blue}"/>'
        body += text(label, x, 138, 13.5, pale if chosen else blue, 400, "middle")
    folder = (f'<path d="M20 182a6 6 0 0 1 6-6h26l7 8h43a6 6 0 0 1 6 6v36a6 6 0 0 1-6 6H26a6 6 0 0 1-6-6Z" fill="{blue}"/>'
              f'<path d="M20 194h88v32a6 6 0 0 1-6 6H26a6 6 0 0 1-6-6Z" fill="#9cc7ef"/>')
    name = (text("Recordings / Batch 1", 122, 200, 15, blue)
            + '<g class="name">' + text("2026-08-12 - Python.mp4", 122, 223, 18.5, "#fff", 500) + "</g>")
    css = f"""
.file{{animation:file 9s cubic-bezier(.5,0,.3,1) infinite}}
@keyframes file{{0%,28%{{transform:none;opacity:1}}46%{{transform:translate(-136px,92px);opacity:1}}50%,90%{{transform:translate(-136px,112px);opacity:0}}91%{{transform:none;opacity:0}}97%,100%{{transform:none;opacity:1}}}}
.name{{animation:name 9s linear infinite}}
@keyframes name{{0%,47%{{opacity:0}}52%,92%{{opacity:1}}96%,100%{{opacity:0}}}}
.window{{animation:window 9s linear infinite}}
@keyframes window{{0%,6%{{opacity:0}}14%,92%{{opacity:1}}97%,100%{{opacity:0}}}}
"""
    # The clip slides down behind the folder front, so draw it before the folder.
    tile("class-recordings.svg", "Drawing of the recording matcher: of three recordings on one Meet link, only the one that started near the scheduled class is filed in Google Drive",
         "#17324d", body + folder + name, css)


# --- RAG assistant: question, page, answer ---------------------------------

def rag():
    ink, green, mark = "#1f2a24", "#2f6b4f", "#f6d37a"
    question = "What is overfitting?"
    w = text_width(question, 19, 500) + 30
    body = rect(round(384 - w), 18, round(w), 38, green, 12) + text(question, 384 - w / 2, 43, 19, "#fff", 500, "middle")
    # Page 27 of the source PDF, with the passage the answer came from
    body += rect(26, 34, 122, 176, "#c9d3cc", 4) + rect(21, 39, 122, 176, "#dde4df", 4) + rect(16, 44, 122, 176, "#fff", 4)
    widths = (74, 98, 94, 90, 98, 62, 98, 86, 96, 98, 70, 92)
    for i, line in enumerate(widths):
        y = 60 + i * 12
        if 5 < i < 9:
            body += f'<rect class="mark" x="25" y="{y - 4}" width="{line + 6}" height="12" fill="{mark}" style="animation-delay:{0.9 + (i - 6) * 0.35:.2f}s"/>'
        body += rect(28, y, line, 4, "#5c6b62" if 5 < i < 9 else "#c3ccc6", 2)
    body += text("27", 77, 212, 11, "#7b8a81", 500, "middle")
    # Answer
    body += '<g class="answer">' + rect(160, 74, 224, 146, "#fff", 12)
    for i, line in enumerate(("Learning patterns that", "fit only the training data", "and do not transfer to", "new observations.")):
        body += text(line, 175, 102 + i * 22, 17, ink)
    body += rect(160, 178, 224, 1, "#dde4df") + rect(175, 190, 10, 20, mark, 2)
    body += text("Source: page 27", 193, 206, 16.5, green, 500) + "</g>"
    css = (".mark{transform-origin:25px 0;animation:mark .5s ease-out both}@keyframes mark{from{transform:scaleX(0)}to{transform:none}}"
           ".answer{animation:answer .6s ease-out 2.100s both}@keyframes answer{from{opacity:0}to{opacity:1}}")
    tile("rag-assistant.svg", "Drawing of the RAG assistant: it answers What is overfitting from a highlighted passage and names page 27 as the source",
         "#e6ece8", body, css)


def build():
    loka()
    autimate()
    retrieval()
    recordings()
    rag()


if __name__ == "__main__":
    build()
