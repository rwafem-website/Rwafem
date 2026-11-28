"""Brand photo treatment: black & white first, then one Rwafem colour as a flat
'halo' circle that sits only on the background (keyed by brightness), like the
reference collage."""
import sys
import numpy as np
from PIL import Image, ImageOps, ImageEnhance

SRC, OUT = sys.argv[1], sys.argv[2]
HEX = {"yellow": "#FFD400", "red": "#FF2E2E", "purple": "#7B3FE4", "green": "#1ED760"}

def mono(im):
    g = ImageOps.grayscale(im)
    g = ImageOps.autocontrast(g, cutoff=1)
    return ImageEnhance.Contrast(g).enhance(1.08)

def halo(gray, circles, color, key, protect=()):
    L = np.asarray(gray).astype(float)
    h, w = L.shape
    yy, xx = np.mgrid[0:h, 0:w]
    inside = np.zeros_like(L)
    for cx, cy, r in circles:
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
        inside = np.maximum(inside, np.clip(r - d + 1, 0, 1))  # antialiased edge
    if key == "light":
        k = np.clip((L - 150) / 35, 0, 1)
    else:
        k = np.clip((24 - L) / 12, 0, 1)
    for ex, ey, rx, ry in protect:  # keep faces and hands untouched
        e = ((xx - ex) / rx) ** 2 + ((yy - ey) / ry) ** 2
        k = k * np.clip(e - 1, 0, 1) ** 0.5 * (e > 1)
    a = (inside * k)[..., None]
    c = np.array([int(HEX[color][i:i + 2], 16) for i in (1, 3, 5)], float)
    rgb = np.repeat(L[..., None], 3, axis=2)
    out = rgb * (1 - a) + c * a
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))

def fit(im, maxw):
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    return im

jobs = {
    # file: (crop box or None, circles in source pixels, colour, key, max width)
    "1-gbv.jpg": ((61, 37, 1138, 1384), [(540, 330, 250)], "red", "dark", 1000, [(548, 470, 190, 225)]),
    "2-dance.jpg": (None, [(195, 345, 100), (326, 528, 62)], "yellow", "light", 640, []),
    "3-sisters.jpg": (None, [(70, 45, 105)], "purple", "light", 768, []),
}
name = SRC.split("/")[-1]
im = Image.open(SRC).convert("RGB")
if name in jobs:
    box, circles, color, key, mw, protect = jobs[name]
    if box: im = im.crop(box)
    out = halo(mono(im), circles, color, key, protect)
else:  # the reference collage is already in the house style
    out = im
fit(out, jobs.get(name, (0, 0, 0, 0, 1000, []))[4]).save(OUT, "JPEG", quality=82, optimize=True, progressive=True)
print("saved", OUT, out.size)
