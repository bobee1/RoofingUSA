import os
from PIL import Image

ROOT = os.path.join(os.path.dirname(__file__), "..")
MISSING = []


def img(name, alt, eager=False):
    path = os.path.join(ROOT, "assets", "img", name + ".webp")
    if not os.path.exists(path):
        MISSING.append(name)
        return ""
    w, h = Image.open(path).size
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="/assets/img/{name}.webp" alt="{alt}" width="{w}" height="{h}" {load}>'
