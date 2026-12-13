"""Render a post image: white 1080x566, two black lines (Amiri Bold), small gray handle.
Usage: python3 tools/render.py "line one" "line two" out.jpg
Fonts are fetched once into ~/fonts from github.com/google/fonts (OFL)."""
import os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont
FD = os.path.expanduser('~/fonts/'); os.makedirs(FD, exist_ok=True)
SRC = {'Amiri-Bold.ttf': 'amiri/Amiri-Bold.ttf', 'Tajawal-Medium.ttf': 'tajawal/Tajawal-Medium.ttf'}
for n, p in SRC.items():
    if not os.path.exists(FD + n):
        urllib.request.urlretrieve('https://raw.githubusercontent.com/google/fonts/main/ofl/' + p, FD + n)
W, H = 1080, 566
def font(n, s): return ImageFont.truetype(FD + n, s, layout_engine=ImageFont.Layout.RAQM)
a, b, out = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
def fit(t):
    for sz in range(84, 40, -2):
        f = font('Amiri-Bold.ttf', sz)
        if d.textlength(t, font=f, direction='rtl') <= W - 160: return sz
sz = min(fit(a), fit(b)); f = font('Amiri-Bold.ttf', sz)
for t, y in ((a, H/2 - 150), (b, H/2 - 10)):
    d.text(((W - d.textlength(t, font=f, direction='rtl')) / 2, y), t, font=f, fill=(0, 0, 0), direction='rtl')
sm = font('Tajawal-Medium.ttf', 26); h = '@zaidkhaledabu'
d.text(((W - d.textlength(h, font=sm)) / 2, H - 60), h, font=sm, fill=(140, 140, 140))
im.save(out, quality=92); print(out)
