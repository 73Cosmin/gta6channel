#!/usr/bin/env python3
"""Clean other creators' branding off X slide images before they go into our card slideshows (2026-12-08).
  fillrow(im, y0, y1)   paint a horizontal band with the (interpolated) background colour at its left/right edge
  blurbox(im, box)      heavy blur of a small box (counters, handles on photos)
Used for: garages (@GTA6NewsHub handle row), quests (@dailyclippers footer + counters)."""
from PIL import Image, ImageFilter
import numpy as np

def fillrow(im, y0, y1, xl=24, xr=None):
    xr = xr or im.width - 24; a = np.array(im.convert("RGB")).astype(float)
    for y in range(max(0, y0), min(im.height, y1)):
        l, r = a[y, xl], a[y, xr]; t = np.linspace(0, 1, im.width)[:, None]
        a[y] = l * (1 - t) + r * t
    return Image.fromarray(a.astype("uint8"))

def blurbox(im, box, r=14):
    reg = im.crop(box).filter(ImageFilter.GaussianBlur(r)); im = im.copy(); im.paste(reg, box[:2]); return im

def find_handle_row(im):
    """garage slides: row with the IG icon ~x 205-250 (bright pixels) between y 560 and 1050; returns (y0,y1) or None"""
    g = np.array(im.convert("L"))[:, 205:250]; rows = [y for y in range(560, 1050) if (g[y] > 110).sum() > 6]
    if not rows: return None
    # take the contiguous run nearest the first hit
    y0 = rows[0]; y1 = y0
    for y in rows[1:]:
        if y - y1 <= 3: y1 = y
        else: break
    return y0, y1
