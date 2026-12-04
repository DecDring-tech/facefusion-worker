"""Glowing-figure motivation explainer renderer (silent).

Dark warm background, dashed ground line, a glowing yellow "hero" figure,
grey crowd figures, white line icons and wide-spaced uppercase labels that
pop in on the spoken keyword. Voice-over is added afterwards by the user, so
timing comes from an estimated speaking pace; a script with timestamps is
written next to each video.
"""
import math
import random
import subprocess
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1920, 1080, 30
GY = int(H * 0.68)          # ground line y
WPS = 2.55                  # speaking pace, words per second
GAP = 0.32                  # pause between lines
FONT_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
WHITE = (242, 236, 226, 255)
LINE = (236, 230, 220, 255)


# ---------------------------------------------------------------- sprites
def glowify(img, radius=14, strength=0.9):
    a = img.split()[-1].filter(ImageFilter.GaussianBlur(radius))
    a = a.point(lambda v: int(v * strength))
    glow = Image.new("RGBA", img.size, img.getpixel((0, 0))[:3] + (0,))
    glow = Image.merge("RGBA", (*Image.new("RGB", img.size, (255, 236, 200)).split(), a))
    out = Image.alpha_composite(glow, img)
    return out


def pad(img, p):
    out = Image.new("RGBA", (img.width + 2 * p, img.height + 2 * p), (0, 0, 0, 0))
    out.paste(img, (p, p))
    return out


@lru_cache(None)
def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
    t = np.clip(d / 0.75, 0, 1)
    c0, c1 = np.array([40, 32, 22]), np.array([10, 8, 6])
    img = (c0 * (1 - t[..., None]) + c1 * t[..., None])
    rng = np.random.default_rng(1)
    img += rng.normal(0, 1.6, img.shape)
    img = np.clip(img, 0, 255).astype(np.uint8)
    bg = Image.fromarray(img, "RGB").convert("RGBA")
    d = ImageDraw.Draw(bg)
    for x in range(0, W, 26):
        d.line([(x, GY), (x + 12, GY)], fill=(120, 110, 96, 255), width=2)
    return bg


@lru_cache(None)
def figure(kind="hero", scale=1.0):
    s = scale
    w, h = int(120 * s), int(200 * s)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if kind == "hero":
        top, bot = (255, 222, 120), (246, 160, 20)
    else:
        top, bot = (214, 212, 208), (150, 148, 144)
    # body: rounded bell
    bw, bh = int(92 * s), int(118 * s)
    body = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    x0 = (w - bw) // 2
    bd.rounded_rectangle([x0, h - bh, x0 + bw, h + int(30 * s)], radius=int(44 * s), fill=(255, 255, 255, 255))
    head_r = int(27 * s)
    cx, cy = w // 2, h - bh - head_r - int(8 * s)
    bd.ellipse([cx - head_r, cy - head_r, cx + head_r, cy + head_r], fill=(255, 255, 255, 255))
    # vertical gradient
    grad = np.zeros((h, w, 3), np.float32)
    t = np.linspace(0, 1, h)[:, None]
    grad[:] = (np.array(top) * (1 - t) + np.array(bot) * t)[:, None, :]
    g = Image.fromarray(grad.astype(np.uint8), "RGB")
    mask = body.split()[-1]
    im = Image.merge("RGBA", (*g.split(), mask))
    im = pad(im, int(90 * s))
    if kind == "hero":
        a = im.split()[-1].filter(ImageFilter.GaussianBlur(40 * s)).point(lambda v: int(min(255, v * 1.1)))
        halo = Image.merge("RGBA", (*Image.new("RGB", im.size, (255, 190, 60)).split(), a))
        return halo, im
    return None, im


def text_spaced(txt, size=40, font=FONT_B, spacing=0.28, color=WHITE):
    f = ImageFont.truetype(font, size)
    chars = list(txt)
    widths = [f.getlength(c) for c in chars]
    tw = int(sum(widths) + spacing * size * (len(chars) - 1))
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (tw + 4, asc + desc + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 2
    for c, wd in zip(chars, widths):
        d.text((x, 2), c, font=f, fill=color)
        x += wd + spacing * size
    return im


@lru_cache(None)
def label(txt, size=40, style="plain", font=FONT_B):
    t = text_spaced(txt, size, font)
    if style == "pill":
        p = int(size * 0.7)
        im = Image.new("RGBA", (t.width + 2 * p, t.height + p), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([1, 1, im.width - 2, im.height - 2], radius=im.height // 2, outline=LINE, width=3)
        im.alpha_composite(t, (p, p // 2))
        t = im
    elif style == "big":
        t = text_spaced(txt, size, FONT_X, 0.22)
    return glowify(pad(t, 30), radius=10, strength=0.55)


def icon(name, s=220, text=None):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lw = max(3, s // 55)
    c = LINE
    m = s * 0.12
    L, T, R, B = m, m, s - m, s - m
    cx, cy = s / 2, s / 2
    if name == "school":
        d.polygon([(L, cy - s * .12), (cx, T), (R, cy - s * .12)], outline=c, width=lw)
        d.rectangle([L + s * .05, cy - s * .12, R - s * .05, B], outline=c, width=lw)
        for i in range(4):
            for j in range(2):
                x = L + s * .12 + i * s * .15
                y = cy - s * .02 + j * s * .13
                d.rectangle([x, y, x + s * .09, y + s * .07], fill=(150, 145, 138, 255))
        d.rectangle([cx - s * .05, B - s * .14, cx + s * .05, B], outline=c, width=lw)
    elif name == "office":  # desk + monitor
        d.rectangle([L + s * .05, cy - s * .25, R - s * .05, cy + s * .08], outline=c, width=lw)
        d.line([(cx, cy + s * .08), (cx, cy + s * .2)], fill=c, width=lw)
        d.line([(L, cy + s * .2), (R, cy + s * .2)], fill=c, width=lw)
        d.line([(L + s * .08, cy + s * .2), (L + s * .08, B)], fill=c, width=lw)
        d.line([(R - s * .08, cy + s * .2), (R - s * .08, B)], fill=c, width=lw)
    elif name == "phone":
        d.rounded_rectangle([cx - s * .2, T, cx + s * .2, B], radius=s * .06, outline=c, width=lw)
        d.line([(cx - s * .05, T + s * .06), (cx + s * .05, T + s * .06)], fill=c, width=lw)
        if text:
            f = ImageFont.truetype(FONT_X, int(s * .1))
            d.text((cx, cy), text, font=f, fill=(255, 210, 90, 255), anchor="mm")
    elif name == "parcel":
        d.rectangle([L, cy - s * .2, R, B - s * .05], outline=c, width=lw)
        d.line([(L, cy - s * .02), (R, cy - s * .02)], fill=c, width=lw)
        d.line([(cx, cy - s * .2), (cx, B - s * .05)], fill=c, width=lw)
        d.polygon([(L, cy - s * .2), (L + s * .08, cy - s * .32), (R + -s * .08, cy - s * .32), (R, cy - s * .2)], outline=c, width=lw)
    elif name == "hanger":
        d.arc([cx - s * .08, T, cx + s * .08, T + s * .16], 180, 90, fill=c, width=lw)
        d.line([(cx, T + s * .16), (cx, T + s * .24)], fill=c, width=lw)
        d.polygon([(cx, T + s * .24), (L, cy + s * .15), (R, cy + s * .15)], outline=c, width=lw)
        d.polygon([(L + s * .1, cy + s * .15), (R - s * .1, cy + s * .15), (R - s * .04, B), (L + s * .04, B)], outline=c, width=lw)
    elif name == "tag":
        d.polygon([(L + s * .25, T + s * .1), (R, T + s * .1), (R, B - s * .1), (L + s * .25, B - s * .1), (L, cy)], outline=c, width=lw)
        d.ellipse([L + s * .17, cy - s * .04, L + s * .25, cy + s * .04], outline=c, width=lw)
        if text:
            f = ImageFont.truetype(FONT_X, int(s * .2))
            d.text((cx + s * .1, cy), text, font=f, fill=(255, 210, 90, 255), anchor="mm")
    elif name == "cash":
        for i in range(3):
            o = i * s * .07
            d.rectangle([L + o, cy - s * .12 - o, R - s * .14 + o, cy + s * .16 - o], outline=c, width=lw, fill=(26, 22, 16, 255))
        d.ellipse([cx - s * .08 + s * .07, cy - s * .08 - s * .07, cx + s * .08 + s * .07, cy + s * .08 - s * .07], outline=c, width=lw)
    elif name == "chart":
        d.line([(L, T), (L, B), (R, B)], fill=c, width=lw)
        pts = [(L + s * .05, B - s * .1), (L + s * .25, B - s * .25), (L + s * .42, B - s * .2), (L + s * .6, B - s * .45), (R - s * .05, T + s * .1)]
        d.line(pts, fill=(255, 210, 90, 255), width=lw + 2)
        d.polygon([(R - s * .02, T + s * .05), (R - s * .17, T + s * .1), (R - s * .07, T + s * .22)], fill=(255, 210, 90, 255))
    elif name == "clock":
        d.ellipse([L, T, R, B], outline=c, width=lw)
        d.line([(cx, cy), (cx, T + s * .15)], fill=c, width=lw)
        d.line([(cx, cy), (cx + s * .2, cy + s * .05)], fill=c, width=lw)
    elif name == "ladder":
        d.line([(L + s * .2, T), (L + s * .2, B)], fill=c, width=lw)
        d.line([(R - s * .2, T), (R - s * .2, B)], fill=c, width=lw)
        for i in range(7):
            y = T + (B - T) * (i + .5) / 7
            d.line([(L + s * .2, y), (R - s * .2, y)], fill=c, width=lw)
    elif name == "question":
        d.rectangle([L, T, R, B], outline=c, width=lw)
        f = ImageFont.truetype(FONT_X, int(s * .45))
        d.text((cx, cy), "?", font=f, fill=c, anchor="mm")
    elif name == "grade":
        d.rectangle([L, T, R, B], outline=c, width=lw)
        f = ImageFont.truetype(FONT_X, int(s * .38))
        d.text((cx, cy), text or "C-", font=f, fill=c, anchor="mm")
    elif name == "lock":
        d.arc([cx - s * .18, T, cx + s * .18, cy + s * .05], 180, 360, fill=c, width=lw)
        d.line([(cx - s * .18, cy - s * .08), (cx - s * .18, cy)], fill=c, width=lw)
        d.line([(cx + s * .18, cy - s * .08), (cx + s * .18, cy)], fill=c, width=lw)
        d.rectangle([L + s * .05, cy, R - s * .05, B], outline=c, width=lw)
        d.ellipse([cx - s * .04, cy + s * .12, cx + s * .04, cy + s * .2], fill=c)
    elif name == "bag":
        d.rectangle([L + s * .05, cy - s * .15, R - s * .05, B], outline=c, width=lw)
        d.arc([cx - s * .15, T + s * .05, cx + s * .15, cy + s * .1], 180, 360, fill=c, width=lw)
    elif name == "house":
        d.polygon([(L, cy - s * .05), (cx, T), (R, cy - s * .05)], outline=c, width=lw)
        d.rectangle([L + s * .07, cy - s * .05, R - s * .07, B], outline=c, width=lw)
        d.rectangle([cx - s * .07, B - s * .2, cx + s * .07, B], outline=c, width=lw)
        d.rectangle([L + s * .14, cy + s * .05, L + s * .28, cy + s * .17], outline=c, width=lw)
        d.rectangle([R - s * .28, cy + s * .05, R - s * .14, cy + s * .17], outline=c, width=lw)
    elif name == "car":
        d.rounded_rectangle([L, cy, R, cy + s * .2], radius=s * .05, outline=c, width=lw)
        d.polygon([(L + s * .15, cy), (L + s * .28, cy - s * .16), (R - s * .25, cy - s * .16), (R - s * .1, cy)], outline=c, width=lw)
        for x in (L + s * .18, R - s * .18):
            d.ellipse([x - s * .08, cy + s * .12, x + s * .08, cy + s * .28], outline=c, width=lw, fill=(26, 22, 16, 255))
    elif name == "door":
        d.rectangle([L + s * .15, T, R - s * .15, B], outline=c, width=lw)
        d.ellipse([R - s * .3, cy, R - s * .24, cy + s * .06], fill=c)
    elif name == "checklist":
        for i in range(4):
            y = T + s * .05 + i * s * .19
            d.rectangle([L, y, L + s * .12, y + s * .12], outline=c, width=lw)
            d.line([(L + s * .2, y + s * .06), (R, y + s * .06)], fill=c, width=lw)
    elif name == "crown":
        d.polygon([(L, B - s * .15), (L, cy - s * .1), (L + s * .2, cy + s * .05), (cx, T + s * .1), (R - s * .2, cy + s * .05), (R, cy - s * .1), (R, B - s * .15)], outline=(255, 210, 90, 255), width=lw)
    elif name == "bed":
        d.rectangle([L, cy, R, cy + s * .14], outline=c, width=lw)
        d.line([(L, T + s * .15), (L, B)], fill=c, width=lw)
        d.ellipse([L + s * .05, cy - s * .12, L + s * .25, cy], outline=c, width=lw)
        d.line([(R, cy + s * .14), (R, B)], fill=c, width=lw)
    elif name == "coin":
        d.ellipse([L, T, R, B], outline=(255, 210, 90, 255), width=lw)
        f = ImageFont.truetype(FONT_X, int(s * .4))
        d.text((cx, cy), "£", font=f, fill=(255, 210, 90, 255), anchor="mm")
    return glowify(pad(im, 30), radius=9, strength=0.6)


@lru_cache(None)
def icon_c(name, s=220, text=None):
    return icon(name, s, text)


@lru_cache(None)
def room(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rectangle([1, 1, w - 2, h - 2], outline=LINE, width=4)
    return glowify(pad(im, 30), 9, 0.5)


@lru_cache(None)
def spotlight(width=520):
    h = GY + 60
    im = Image.new("L", (width * 2, h), 0)
    d = ImageDraw.Draw(im)
    top = width * 0.35
    d.polygon([(width - top / 2, 0), (width + top / 2, 0), (width + width * .55, h), (width - width * .55, h)], fill=70)
    im = im.filter(ImageFilter.GaussianBlur(28))
    return Image.merge("RGBA", (*Image.new("RGB", im.size, (255, 220, 150)).split(), im))


@lru_cache(None)
def faded(key_img_id, a_q):
    return None


_fade_cache = {}


def with_alpha(img, a):
    a = max(0.0, min(1.0, a))
    q = int(round(a * 20))
    if q >= 20:
        return img
    k = (id(img), q)
    if k not in _fade_cache:
        r, g, b, al = img.split()
        al = al.point(lambda v: v * q // 20)
        _fade_cache[k] = Image.merge("RGBA", (r, g, b, al))
    return _fade_cache[k]


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


# ---------------------------------------------------------------- scene model
class El:
    def __init__(self, kind, at=0.0, **kw):
        self.kind, self.at, self.kw = kind, at, kw


def hero(x=0.3, at=0.0, move=None):
    return El("hero", at, x=x, move=move)


def pawns(xs, at=0.0, scale=1.0):
    return El("pawns", at, xs=xs, scale=scale)


def ic(name, x, y, s=220, at=0.0, text=None):
    return El("icon", at, name=name, x=x, y=y, s=s, text=text)


def lab(text, x, y, at=0.0, size=46, style="plain", strike=None):
    return El("label", at, text=text, x=x, y=y, size=size, style=style, strike=strike)


def rm(x, y, w, h, at=0.0):
    return El("room", at, x=x, y=y, w=w, h=h)


def spot(x, at=0.0):
    return El("spot", at, x=x)


def counter(x, y, frm, to, at=0.0, dur=1.2, prefix="£", size=96):
    return El("counter", at, x=x, y=y, frm=frm, to=to, dur=dur, prefix=prefix, size=size)


def blit_center(frame, img, cx, cy):
    frame.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


def resolve_at(at, words, t0):
    """at: seconds (float) or a keyword (str) spoken in this line."""
    if isinstance(at, (int, float)):
        return float(at)
    key = at.lower()
    clean = [w.lower().strip(".,!?'\"") for w in words]
    for i, w in enumerate(clean):
        if key in w:
            return i / WPS
    return 0.0


def draw_el(frame, e, lt, words):
    at = resolve_at(e.at, words, 0)
    if lt < at:
        return
    k = (lt - at) / 0.35
    a = ease(k)
    if e.kind == "hero" and e.at == 0.0:
        a = 1.0  # main figure stays on screen between lines
    kw = e.kw
    if e.kind == "hero":
        x = kw["x"]
        if kw.get("move"):
            tx, mt, md = kw["move"]
            mt = resolve_at(mt, words, 0)
            p = ease((lt - mt) / md) if lt > mt else 0
            x = x + (tx - x) * p
        halo, body = figure("hero")
        pulse = 0.85 + 0.15 * math.sin(lt * 2.2)
        cx = x * W
        cy = GY - body.height / 2 + 90
        blit_center(frame, with_alpha(halo, a * pulse), cx, cy)
        blit_center(frame, with_alpha(body, a), cx, cy)
    elif e.kind == "pawns":
        _, body = figure("pawn", kw["scale"])
        for i, x in enumerate(kw["xs"]):
            ai = ease((lt - at - i * 0.12) / 0.3)
            blit_center(frame, with_alpha(body, ai), x * W, GY - body.height / 2 + 90 * kw["scale"])
    elif e.kind == "icon":
        img = icon_c(kw["name"], kw["s"], kw["text"])
        rise = (1 - a) * 18
        blit_center(frame, with_alpha(img, a), kw["x"] * W, kw["y"] * H + rise)
    elif e.kind == "label":
        img = label(kw["text"], kw["size"], kw["style"])
        rise = (1 - a) * 14
        cx, cy = kw["x"] * W, kw["y"] * H + rise
        blit_center(frame, with_alpha(img, a), cx, cy)
        if kw["strike"] is not None:
            st = resolve_at(kw["strike"], words, 0)
            if lt > st:
                p = ease((lt - st) / 0.3)
                d = ImageDraw.Draw(frame)
                w = (img.width - 60) * p
                x0 = cx - (img.width - 60) / 2
                d.line([(x0, cy), (x0 + w, cy)], fill=(242, 236, 226, 255), width=5)
    elif e.kind == "room":
        img = room(int(kw["w"] * W), int(kw["h"] * H))
        blit_center(frame, with_alpha(img, a), kw["x"] * W, kw["y"] * H)
    elif e.kind == "spot":
        img = spotlight()
        frame.alpha_composite(with_alpha(img, a), (int(kw["x"] * W - img.width / 2), 0))
    elif e.kind == "counter":
        p = ease((lt - at) / kw["dur"])
        v = int(round(kw["frm"] + (kw["to"] - kw["frm"]) * p))
        txt = f"{kw['prefix']}{v:,}"
        img = label(txt, kw["size"], "big")
        blit_center(frame, with_alpha(img, a), kw["x"] * W, kw["y"] * H)


def line_dur(text):
    return len(text.split()) / WPS + GAP


def render(script, out_path, title_follow="HIT THE FOLLOW"):
    """script: list of (spoken_line, [elements]). Writes mp4 + returns timings."""
    beats = []
    t = 0.0
    for text, els in script:
        d = line_dur(text)
        beats.append((t, d, text, els))
        t += d
    total = t + 0.4
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                             "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-an",
                             "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    bg = background()
    nframes = int(total * FPS)
    bi = 0
    for fi in range(nframes):
        ft = fi / FPS
        while bi + 1 < len(beats) and ft >= beats[bi + 1][0]:
            bi += 1
        b0, bd, text, els = beats[bi]
        lt = ft - b0
        words = text.split()
        frame = bg.copy()
        for e in els:
            draw_el(frame, e, lt, words)
        # slow push-in per beat
        z = 1.0 + 0.025 * min(1.0, lt / max(bd, 0.1))
        if z > 1.001:
            cw, ch = int(W / z), int(H / z)
            frame = frame.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    proc.wait()
    return [(round(b0, 2), round(b0 + bd, 2), text) for b0, bd, text, _ in beats], total
