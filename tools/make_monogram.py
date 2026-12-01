"""
Turn your original TH monogram into a clean transparent PNG for the invitation.

Usage:   python3 make_monogram.py  path/to/your-monogram.(png|jpg)  ../assets/monogram-gold.png

- Already transparent PNG  -> its alpha is kept as-is.
- Dark/black background    -> the dark background is removed (brightness becomes opacity).
- Light/white background   -> the light background is removed (darkness becomes opacity).
The strokes are NOT redrawn or altered. Only the colour changes: the shape is filled with a
refined champagne gold that drifts very gently from #C5A15A to #A98743 (no shine, no shadow).
Needs: pip install pillow numpy
"""
import sys, numpy as np
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
a = np.asarray(im).astype(float)
alpha = a[..., 3]
if alpha.min() > 250:                      # no real transparency -> derive it from the background
    rgb = a[..., :3]
    corners = np.concatenate([rgb[:5, :5].reshape(-1, 3), rgb[-5:, -5:].reshape(-1, 3)])
    bg = corners.mean()
    lum = rgb.mean(2)
    alpha = np.clip((lum - bg) / (255 - bg + 1e-6), 0, 1) * 255 if bg < 128 else np.clip((bg - lum) / (bg + 1e-6), 0, 1) * 255
    alpha = np.clip(alpha * 1.15, 0, 255)  # slight lift keeps hairline strokes
h, w = alpha.shape
t_ = (np.add.outer(np.linspace(0, 1, h), np.linspace(0, 1, w)) / 2)[..., None]   # diagonal 0..1
c1, c2 = np.array([0xC5, 0xA1, 0x5A], float), np.array([0xA9, 0x87, 0x43], float)
gold = np.zeros_like(a); gold[..., :3] = c1 + (c2 - c1) * t_; gold[..., 3] = alpha
out = Image.fromarray(gold.astype("uint8"), "RGBA")
bb = out.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
if bb: out = out.crop(bb)
out.save(dst, optimize=True)
print("saved", dst, out.size)
