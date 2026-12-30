"""Animated point-cloud header: name -> noise -> 3D face -> name. Usage: hero.py dark|light out_dir"""
import sys, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
mode, out = sys.argv[1], sys.argv[2]; only = [int(x) for x in sys.argv[3:]]
os.makedirs(out, exist_ok=True)
W, H, FPS, T = 1200, 420, 20, 10.0
N = 60000; rng = np.random.default_rng(7)
FONT = "/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf"

def loop_subdivide(v, f):
    import trimesh
    m = trimesh.Trimesh(v, f, process=True).subdivide().subdivide_loop(iterations=2)
    return np.asarray(m.vertices), np.asarray(m.faces), np.asarray(m.vertex_normals)

def face_points(n):
    v, f = [], []
    for l in open("in/face.obj"):
        p = l.split()
        if p and p[0] == "v": v.append([float(x) for x in p[1:4]])
        elif p and p[0] == "f": f.append([int(x.split("/")[0]) - 1 for x in p[1:4]])
    v, f, nr = loop_subdivide(np.array(v), np.array(f))
    a = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1)
    c = (v.max(0) + v.min(0)) / 2; s = 1 / (v[:, 1].max() - v[:, 1].min()); Ps, Qs, Cs, Ks = [], [], [], []
    # five faces: same topology-free idea as FORMA, different size and different proportions (height px, x, y, z scale)
    for q, (h, sx, sz, cx) in enumerate([(222, .92, 1.08, -424), (272, 1.05, .92, -240), (350, 1.0, 1.0, 0), (270, .88, 1.14, 238), (226, 1.08, 1.0, 420)]):
        k = n // 5; t = rng.choice(len(f), k * 5, p=a / a.sum()); b = rng.dirichlet([1, 1, 1], k * 5)
        P = ((v[f[t]] * b[..., None]).sum(1) - c) * s; Q = (nr[f[t]] * b[..., None]).sum(1)
        lo, hi = .003, .06                                          # even spacing: one point per voxel, bisect voxel size
        for _ in range(18):
            mid = (lo + hi) / 2; _, ix = np.unique(np.floor(P / mid).astype(int), axis=0, return_index=True)
            lo, hi = (mid, hi) if len(ix) > k else (lo, mid)
        _, ix = np.unique(np.floor(P / lo).astype(int), axis=0, return_index=True); ix = rng.permutation(ix)[:k]
        g = np.array([sx, 1, sz]); Q = Q[ix] / g
        Ps.append(P[ix] * g * h); Qs.append(Q / np.linalg.norm(Q, axis=1, keepdims=True)); Cs.append(np.full(k, float(cx))); Ks.append(np.full(k, h / 352))
    return np.concatenate(Ps), np.concatenate(Qs), np.concatenate(Cs), np.concatenate(Ks)

def text_points(n):
    S = 4; img = Image.new("L", (W * S, H * S)); d = ImageDraw.Draw(img); width = 1010 * S; y = 34 * S
    for line, trk in (("LEONARDO", 0), ("PAMPALONI", 0)):
        ft = ImageFont.truetype(FONT, 400); ft.set_variation_by_axes([100, 800] if ft.get_variation_axes()[0]["maximum"] <= 200 else [800, 100])
        l, t, r, b = d.textbbox((0, 0), line, font=ft); k = 400 * width / (r - l)
        k = min(k, 400 * 168 * S / (b - t)); ft = ImageFont.truetype(FONT, int(k)); ft.set_variation_by_axes([100, 800] if ft.get_variation_axes()[0]["maximum"] <= 200 else [800, 100])
        l, t, r, b = d.textbbox((0, 0), line, font=ft)
        d.text(((W * S - (r - l)) / 2 - l, y - t), line, 255, font=ft); y += (b - t) + 26 * S
    m = np.array(img); off = (H * S - (y - 26 * S) - 34 * S) / 2
    edge = cv2.morphologyEx(m, cv2.MORPH_GRADIENT, np.ones((9, 9), np.uint8)) > 100
    ys, xs = np.nonzero(m > 128); ye, xe = np.nonzero(edge)
    ne = int(n * .30); j = rng.choice(len(xe), ne)
    lo, hi = 1., 40.                                                # hex-ish jittered grid inside the glyphs
    for _ in range(20):
        g = (lo + hi) / 2; gy, gx = np.mgrid[0:H * S:g, 0:W * S:g]; gx = gx + (np.arange(gx.shape[0]) % 2)[:, None] * g / 2
        gx = np.clip(gx + rng.uniform(-.28, .28, gx.shape) * g, 0, W * S - 1).ravel(); gy = np.clip(gy + rng.uniform(-.28, .28, gy.shape) * g, 0, H * S - 1).ravel()
        ins = m[gy.astype(int), gx.astype(int)] > 128; lo, hi = (g, hi) if ins.sum() > n - ne else (lo, g)
    xs, ys = gx[ins], gy[ins]; i = rng.choice(len(xs), n - ne, replace=len(xs) < n - ne)
    x = np.r_[xs[i], xe[j]] / S - W / 2; yy = -((np.r_[ys[i], ye[j]] + off) / S - H / 2)
    z = np.r_[np.full(n - ne, 14.) + rng.normal(0, 1, n - ne), rng.uniform(-16, 15, ne)]
    P = np.c_[x, yy, z]; return P[rng.permutation(n)]

FACE, NORM, CX, KS = face_points(N); TEXT = text_points(N)
_r = 620 * rng.beta(1.25, 2.3, N) + 6; _arm = rng.integers(0, 3, N) * 2 * np.pi / 3            # three-armed spiral galaxy
_th = _arm + 2.6 * np.log1p(_r / 60) + rng.normal(0, .26, N); _z = rng.normal(0, 1, N) * (9 + 46 * np.exp(-(_r / 90) ** 2))
# keep travel short: sort loosely by x so clouds shear rather than cross everywhere
o = np.argsort(TEXT[:, 0] + rng.normal(0, 160, N)); TEXT = TEXT[o]
o = np.argsort(FACE[:, 0] + CX + rng.normal(0, 60, N)); FACE, NORM, CX, KS = FACE[o], NORM[o], CX[o], KS[o]
LIGHT = np.array([-.55, .5, .67])
delay = rng.uniform(0, 1, N) * .8 + .2 * np.abs(TEXT[:, 0]) / 520; ph = rng.uniform(0, 2 * np.pi, (N, 3)); size = rng.uniform(.55, 1.25, N)

ramp = {"dark": ["#16347a", "#2a62c4", "#5aa2ee", "#b4dcff", "#fff3dc", "#ffc76b", "#ff9a3c"],
        "light": ["#7fa6de", "#3f78c8", "#1f55a6", "#143a78", "#5a4a3a", "#b5651d", "#d9730d"]}[mode]
ramp = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in ramp], float)
def color(u):
    u = np.clip(u, 0, 1) * (len(ramp) - 1); i = np.minimum(u.astype(int), len(ramp) - 2); f = (u - i)[:, None]
    return ramp[i] * (1 - f) + ramp[i + 1] * f
def rot(P, yaw, pitch=0):
    c, s, a, b = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
    return P @ (np.array([[1, 0, 0], [0, a, -b], [0, b, a]]) @ np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])).T
def ease(t, a, b, spread=.45):
    u = np.clip(((t - a) / (b - a) - delay * spread) / (1 - spread), 0, 1); return u * u * u * (u * (6 * u - 15) + 10)

def frame(k):
    t = k / FPS; w = 2 * np.pi * t / T
    breathe = np.c_[np.sin(3 * w + ph[:, 0]), np.sin(4 * w + ph[:, 1]), np.sin(3 * w + ph[:, 2])]
    sweep = ((t + 1.6) % T) / 3.4                                   # disparity wave crossing the letters
    wave = np.exp(-((TEXT[:, 0] / 1100 + .5 - (sweep * 1.5 - .25)) / .11) ** 2)
    Tx = TEXT.copy(); Tx[:, 2] += 46 * wave; Tx = rot(Tx, .16 * np.sin(w), .05 * np.cos(w)) + .5 * breathe
    uT = .36 + .12 * np.sin(TEXT[:, 0] / 260 - 2 * w + TEXT[:, 1] / 300) + .002 * TEXT[:, 2] + .55 * wave
    Fr = np.empty_like(FACE); Nr = np.empty_like(NORM); v = np.clip((t - 4.4) / 3.9, 0, 1)
    for cx in np.unique(CX):
        s = CX == cx; yaw = .62 * np.sin(np.pi * (v - .5) * 1.5 - cx / 520); Fr[s] = rot(FACE[s], yaw, .07); Nr[s] = rot(NORM[s], yaw, .07)
    nz = Nr[:, 2]; lam = np.clip(Nr @ LIGHT, 0, 1)
    uF = (Fr[:, 2] / KS + 85) / 215; Fx = Fr + .4 * breathe; Fx[:, 0] += CX
    jit = np.random.default_rng(k).normal(0, 5, (N, 3)); th = _th - (t - 3) * (1.1 + 90 / (_r + 60)); Nx = rot(np.c_[_r * np.cos(th), _z, _r * np.sin(th)], 0, 1.08) + 8 * breathe + jit * .25; uN = 1.02 - _r / 430
    a, b, c = ease(t, 2.3, 4.0)[:, None], ease(t, 3.6, 5.6)[:, None], ease(t, 7.2, 9.0)[:, None]
    P = Tx * (1 - a) + Nx * a; P = P * (1 - b) + Fx * b; P = P * (1 - c) + Tx * c
    swirl = (np.sin(np.pi * c))[:, 0]; P[:, 1] += 60 * swirl * np.sin(P[:, 0] / 130 + ph[:, 0] * .35); P[:, 2] += 90 * swirl * np.cos(ph[:, 1])
    a, b, c = a[:, 0], b[:, 0], c[:, 0]
    u = ((uT * (1 - a) + uN * a) * (1 - b) + uF * b) * (1 - c) + uT * c
    vis = np.where(nz > .03, (.22 + 1.75 * lam ** 1.5) if mode == 'dark' else (.30 + 1.5 * (1 - lam) ** 1.3), 0) * np.clip(KS, .75, 1)     # back-facing points of the face vanish
    text_w = 1.0; noise_w = .62
    g = ((text_w * (1 - a) + noise_w * a) * (1 - b) + 1.0 * vis * b) * (1 - c) + text_w * c
    g = g * size; persp = 1100 / (1100 - P[:, 2]); X = P[:, 0] * persp + W / 2; Y = -P[:, 1] * persp + H / 2
    g = g * np.clip(np.minimum(X, W - X) / 90, 0, 1) * np.clip(np.minimum(Y, H - Y) / 40, 0, 1)
    ok = (X > 1) & (X < W - 3) & (Y > 1) & (Y < H - 3); X, Y, g, C = X[ok], Y[ok], g[ok], color(u[ok])
    xi, yi = X.astype(int), Y.astype(int); fx, fy = X - xi, Y - yi; acc = np.zeros((4, H * W))
    for dx, dy, q in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
        idx = (yi + dy) * W + xi + dx; q = q * g; acc[3] += np.bincount(idx, q, H * W)
        for ch in range(3): acc[ch] += np.bincount(idx, q * C[:, ch], H * W)
    acc = acc.reshape(4, H, W).transpose(1, 2, 0)
    core = cv2.GaussianBlur(acc, (0, 0), .62); glow = cv2.GaussianBlur(acc, (0, 0), 7)
    m = core * 2.3 + glow * (.55 if mode == "dark" else .22); d = m[..., 3:]
    rgb = m[..., :3] / np.maximum(d, 1e-6); al = 1 - np.exp(-d * (1.15 if mode == "dark" else 1.35))
    if mode == "dark": rgb = rgb + (255 - rgb) * np.clip(d - 1.6, 0, 1.6) * .22
    al = np.where(al < .025, 0, al)
    Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al[..., 0] * 255]).astype(np.uint8), "RGBA").save(f"{out}/{k:04d}.png")
for k in only or range(int(FPS * T)): frame(k)
