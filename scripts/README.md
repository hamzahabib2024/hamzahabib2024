# How the pictures are made

Every picture on the profile page is an SVG written by a Python script. There is nothing to install.

```bash
python scripts/build.py
```

| File | What it draws |
|---|---|
| `hero.py` | The banner, where a pencil sketch turns into a finished product |
| `projects.py` | One picture per project |
| `badges.py` | The link buttons and technology badges |
| `skyline.py` | The year of GitHub activity, redrawn daily by `.github/workflows/skyline.yml` |
| `svgkit.py` | Shared colours and helpers for text, photos and saving |

`data/` holds letter outlines, because GitHub does not load web fonts inside images. `source/` holds the screenshots of Loka Olive and the photos from the image retrieval demo.

Animations stop for anyone whose device is set to reduce motion.

Credits: [Jost](https://github.com/indestructible-type/Jost) and [Noto Nastaliq Urdu](https://github.com/notofonts/nastaliq) (SIL OFL 1.1), [Simple Icons](https://simpleicons.org) (CC0), photos from [COCO](https://cocodataset.org).
