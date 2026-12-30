"""ASCII project cards and terminal. Usage: cards.py out_dir (inputs in in/)"""
import sys, os, math; import engine as E, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1]; FPS = 10; COL = 128; BGC = (13, 19, 29); INK, DIM, ICE, BLUE, AMB, SAND = (230, 237, 243), (110, 124, 143), (180, 220, 255), (90, 162, 238), (255, 154, 60), (255, 199, 107)
FT = {}
class Canvas:
    def __init__(s, cols, rows, cw, ch): s.c, s.r, s.cw, s.ch = cols, rows, cw, ch; s.im = Image.new("RGB", (cols * cw, rows * ch), BGC); s.d = ImageDraw.Draw(s.im)
    def text(s, x, y, t, col, k=1):                                 # k: size multiple, position in base cells, fixed advance
        w = s.cw * k
        if w not in FT: f = ImageFont.truetype(E.FONT, 100); FT[w] = ImageFont.truetype(E.FONT, int(100 * w / f.getlength("M")))
        for i, q in enumerate(t):
            if q != " ": s.d.text((x * s.cw + i * w, y * s.ch + s.ch * k / 2), q, font=FT[w], fill=col, anchor="lm")
    def grid(s, x, y, idx, rgb):
        g = GL[(s.cw, s.ch)][idx][..., None]; r, c = idx.shape; a = np.asarray(BGC, np.float32) * (1 - g) + rgb[:, :, None, None, :] * g
        s.im.paste(Image.fromarray(np.clip(a.transpose(0, 2, 1, 3, 4).reshape(r * s.ch, c * s.cw, 3), 0, 255).astype(np.uint8)), (int(x * s.cw), int(y * s.ch)))
    def frame(s, title):
        h = "+" + "-" * (s.c - 2) + "+"; s.text(0, 0, h, DIM); s.text(0, s.r - 1, h, DIM)
        for y in range(1, s.r - 1): s.text(0, y, "|", DIM); s.text(s.c - 1, y, "|", DIM)
        s.d.rectangle((3 * s.cw, 0, (5 + len(title)) * s.cw, s.ch - 1), fill=BGC); s.text(4, 0, title, SAND)
GL = {(10, 20): E.atlas(10, 20), (6, 12): E.GLYPH}
def save(fr, n, ms=None, COL=COL):
    mix = Image.new('RGB', (fr[0].width, fr[0].height * 4)); [mix.paste(fr[len(fr) * z // 4], (0, z * fr[0].height)) for z in range(4)]; pal = mix.quantize(COL, method=Image.Quantize.MAXCOVERAGE, dither=Image.Dither.NONE); q = []
    for f in fr: a = np.array(f.quantize(palette=pal, dither=Image.Dither.NONE).convert("RGB")); a[(np.abs(np.asarray(f).astype(int) - BGC).max(2) < 6)] = BGC; q.append(Image.fromarray(a))
    w, h = fr[0].size; m = Image.new("L", (w * 4, h * 4)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), 64, 255); m = m.resize((w, h), Image.LANCZOS)
    for f in q: f.putalpha(m)
    q[0].save(f"{OUT}/{n}.webp", save_all=True, append_images=q[1:], duration=ms or round(1000 / FPS), loop=0, lossless=True, quality=60, method=4); fr[0].save(f"{OUT}/{n}.png"); print(n, os.path.getsize(f"{OUT}/{n}.webp") // 1024, "K", len(q))
ez = lambda u: (lambda v: v * v * (3 - 2 * v))(min(max(u, 0), 1))
def pic(im, cols, rows, gain=1.0, gam=.8, edge=.0):
    """photo -> (chars, colours); alpha becomes empty cells"""
    a = np.asarray(im.convert("RGBA").resize((cols, rows), Image.BOX), np.float32); L = a[..., :3].max(2) / 255; al = a[..., 3] / 255
    L = np.clip(L ** gam * gain, 0, 1); lum = np.where(al > .45, .16 + .84 * L, 0); rgb = a[..., :3] / np.maximum(a[..., :3].max(2, keepdims=True), 1) * (90 + 165 * L[..., None]); return E.chars(lum, edge, lum), rgb
which = sys.argv[2:] or ["tether", "forma", "folio", "terminal"]
if "tether" in which:
    q = Image.open("in/TETHER-drends_qualitative.png").convert("RGB")
    def trim(b):
        im = np.array(q.crop([round(v * 2000 / 1500) for v in b])).astype(int); d = np.abs(im - im[0, 0]).max(2) > 14; ys = np.nonzero(d.mean(1) > .9)[0]; xs = np.nonzero(d.mean(0) > .9)[0]; im = im[ys.min() + 3:ys.max() - 2, xs.min() + 3:xs.max() - 2]
        g = (im.min(2) > 120) & (im.max(2) - im.min(2) < 26); return Image.fromarray(np.dstack([im, np.where(g, 0, 255)]).astype(np.uint8), "RGBA")
    A, B = [pic(trim(b), 60, 23, 1.05, .9) for b in ((951, 57, 1181, 239), (951, 287, 1181, 469))]; fr = []; n = FPS * 6
    for i in range(n):
        t = i / n; u = ez((t - .10) / .32) if t < .55 else 1 - ez((t - .62) / .30); X = round(60 * u); c = Canvas(100, 27, 10, 20); c.frame("tether.py")
        idx, rgb = np.where(np.arange(60) < X, B[0], A[0]), np.where((np.arange(60) < X)[:, None], B[1], A[1]).copy()
        if 0 < X < 60: idx = idx.copy(); idx[:, X - 1:X] = E.SET.index("|"); rgb[:, X - 1:X] = 255
        c.grid(3, 2, idx, rgb); on = lambda z, k: tuple(round(b * (1 - k) + a * k) for a, b in zip(z, BGC)); k0, k1 = 1 - .7 * u, .3 + .7 * u
        for y, v, l, k, col, m in ((3, "25.6", "frozen", k0, AMB, 16), (13, "13.5", "+ TETHER", k1, BLUE, 8)):
            c.text(66, y, v, on(INK, k), 4); c.text(83, y + 2, "mm", on(DIM, k), 2); c.text(66, y + 4, "#" * m, on(col, k), 2); c.text(66 + 2 * m, y + 4, "." * (16 - m), on(DIM, .5), 2); c.text(66, y + 6, l, on(INK, k), 2)
        c.text(66, 23, "error, this frame", DIM, 1.8); fr.append(c.im)
    save(fr, "tether")
if "forma" in which:
    al = Image.open("in/FORMA-alignment.png").convert("RGB")
    def cut(b):
        im = al.crop([round(v * 1758 / 1500) for v in b]); a = np.array(im); m = Image.fromarray(np.where(a.min(2) > 240, 0, 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)); im.putalpha(m); return im
    Rf = cut((44, 385, 252, 641)); A1, B1, A2, B2 = [cut(x) for x in ((594, 148, 850, 468), (600, 572, 844, 860), (925, 163, 1156, 452), (924, 578, 1156, 854))]; fr = []; n = FPS * 7
    for i in range(n):
        t = i / n; u = ez((t - .30) / .16) if t < .7 else 1 - ez((t - .82) / .16); c = Canvas(100, 27, 10, 20); c.frame("forma.py"); still = u < .02 or u > .98; win = "B" if u < .5 else "A"
        da, db = 10.08 - 8 * u, 5.02 - 2.83 * u; xa, xb = 50 - 21.5 - 1.25 * da, 50 + 21.5 + 1.25 * db
        for im, x, h in ((Rf, 50, 16), (A1 if u < .5 else A2, xa, 18 - 2 * u), (B1 if u < .5 else B2, xb, 16)):
            h = round(h); w = round(h * 2 * im.width / im.height); g = pic(im, w, h, 1.1, .75, 0); c.grid(round(x - w / 2), 10 - h // 2, *g)
        c.text(44, 20, "ref", DIM, 2)
        for l, x, v in (("A", xa, da), ("B", xb, db)):
            hot = still and l == win; s_ = f"{l} {v:.2f}" if still else l; c.text(round(x - len(s_)), 20, s_, AMB if hot else INK, 2)
            if hot: c.text(round(x - 6), 22, "closer" if i % 8 < 6 else "      ", AMB, 2)
        z = u > .5; c.text(17, 24, ("[ ]" if z else "[x]") + " keep size", DIM if z else ICE, 2); c.text(55, 24, ("[x]" if z else "[ ]") + " remove size", ICE if z else DIM, 2); fr.append(c.im)
    save(fr, "forma")
if "folio" in which:
    page = [("Where do ideas come from?", ICE, 4), ("~~~~~~~~~~~~~~~~~~~~~~~~~", AMB, 6), ("Start with a question,", INK, 8), ("go out and observe.", INK, 10), ("+-------+   +------+   +---+", BLUE, 13), ("|observe|-->|define|-->|try|", BLUE, 15), ("+-------+   +------+   +---+", BLUE, 17), ("[x] talk to three people", INK, 20), ("[ ] throw the plan away", INK, 22)]
    tot = sum(len(p[0]) for p in page); fr = []; step = 2; hold = 26; seq = [tot] * hold + [0] * 3 + list(range(0, tot + 1, step))
    for i, k in enumerate(seq):
        c = Canvas(100, 27, 10, 20); c.frame("folio"); c.text(3, 2, "NOTES", SAND, 2)
        for j, (a, q) in enumerate((("research", 1), ("lab", 0), ("ideas", 0), ("folio", 0))): c.text(3, 5 + 3 * j, (">" if q else " ") + a, ICE if q else DIM, 2)
        for y in range(1, 26): c.text(24, y, "|", DIM)
        pen = None
        for s_, col, y in page:
            m = min(max(k, 0), len(s_)); c.text(29, y, s_[:m], col, 2)
            if 0 < k < len(s_) + 1 and k < tot: pen = (29 + 2 * m, y)
            k -= len(s_)
        if pen: x, y = pen; [c.text(x + 2 * z, y - z, "/", SAND, 2) for z in range(3)]
        fr.append(c.im)
    save(fr, "folio")
if "terminal" in which:
    L = [("$", " python leonardo.py --mode researcher", INK), ("[init]", " florence, philadelphia, aalborg: ok", ICE), ("[data]", " reading pure noise... found a face", BLUE), ("[train]", " step 1: depth flickers", SAND), ("[train]", " step 2: depth flickers less", SAND), ("[warn]", " donut found in latent space", AMB), ("[eval]", " reviewer 2 is not convinced", AMB), ("[train]", " resuming from checkpoint", SAND)]
    th, ph = np.meshgrid(np.linspace(0, 2 * np.pi, 260), np.linspace(0, 2 * np.pi, 620)); th, ph = th.ravel(), ph.ravel(); fr = []; n = FPS * 11
    P0 = np.c_[(2 + np.cos(th)) * np.cos(ph), (2 + np.cos(th)) * np.sin(ph), np.sin(th)]; N0 = np.c_[np.cos(th) * np.cos(ph), np.cos(th) * np.sin(ph), np.sin(th)]; l = np.array([-.4, .65, .65]); gc, gr = 78, 33
    for i in range(n):
        A_, B_ = 2 * np.pi * i / n * 3, 2 * np.pi * i / n * 2; Rx = np.array([[1, 0, 0], [0, math.cos(A_), -math.sin(A_)], [0, math.sin(A_), math.cos(A_)]]); Rz = np.array([[math.cos(B_), -math.sin(B_), 0], [math.sin(B_), math.cos(B_), 0], [0, 0, 1]])
        M = Rz @ Rx; P, Nn = P0 @ M.T, N0 @ M.T; z = 1 / (7.2 - P[:, 2]); X = (gc / 2 + P[:, 0] * z * 86).astype(int); Y = (gr / 2 - P[:, 1] * z * 43).astype(int); ok = (X >= 0) & (X < gc) & (Y >= 0) & (Y < gr); o = np.argsort(z[ok]); lum = np.zeros((gr, gc)); dep = np.zeros((gr, gc)); sh = .12 + .95 * np.clip(Nn @ l, 0, 1)
        lum[Y[ok][o], X[ok][o]] = sh[ok][o]; dep[Y[ok][o], X[ok][o]] = z[ok][o]; ramp = np.array([(42, 98, 196), (90, 162, 238), (180, 220, 255), (255, 243, 220), (255, 199, 107), (255, 154, 60)], float); u = np.clip(np.round(lum * 10) / 10, 0, 1) * 5; a = np.minimum(u.astype(int), 4); f = (u - a)[..., None]
        c = Canvas(200, 35, 6, 12); c.frame("~/leonardo"); c.grid(118, 1, E.chars(lum), ramp[a] * (1 - f) + ramp[a + 1] * f); k = int((i / FPS - .3) * 34) if i > FPS * .0 else 0; hold = i >= n - 14
        for j, (a_, b_, col) in enumerate(L):
            s_ = a_ + b_; m = len(s_) if False else min(max(k, 0), len(s_)); c.text(5, 4 + 3.4 * j, s_[:min(m, len(a_))], col, 2.05); c.text(5 + len(a_) * 2.05, 4 + 3.4 * j, s_[len(a_):m], INK if j == 0 else (182, 192, 204), 2.05)
            if 0 < k <= len(s_) + 14 and i % 8 < 5: c.text(5 + m * 2.05, 4 + 3.4 * j, "_", INK, 2.05)
            k -= len(s_) + 14
        fr.append(c.im)
    save(fr, "terminal", COL=28)
