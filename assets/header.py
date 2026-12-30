"""ASCII header: name -> galaxy -> faces -> name. Usage: header.py dark|light out_dir [frames]"""
import sys, os, re; import engine as E, numpy as np, cv2
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "points.py")).read(); src = src[:src.index("def frame(k)")]
src = src.replace("W, H, FPS, T = 1200, 420, 20, 10.0", "W, H, FPS, T = 1200, 504, 12, 10.0").replace("N = 60000", "N = 260000").replace("168 * S / (b - t)", "205 * S / (b - t)").replace("for _ in range(18)", "for _ in range(12)").replace("lo, hi = .003, .06", "lo, hi = .001, .03")
exec(src); R, C = H // E.CH, W // E.CW; BG = {"dark": (13, 17, 23), "light": (255, 255, 255)}[mode]; K = 1.14
def frame(k):
    t = k / FPS; w = 2 * np.pi * t / T; sweep = ((t + 1.6) % T) / 3.4; wave = np.exp(-((TEXT[:, 0] / 1100 + .5 - (sweep * 1.5 - .25)) / .11) ** 2)
    Tx = TEXT.copy(); Tx[:, 2] += 40 * wave; Tx = rot(Tx, .20 * np.sin(w), .07 * np.cos(w)); uT = .34 + .10 * np.sin(TEXT[:, 0] / 260 - 2 * w + TEXT[:, 1] / 300) + .58 * wave
    lT = np.clip(.50 + .42 * wave + .012 * np.minimum(TEXT[:, 2], 14) + .10 * np.sin(TEXT[:, 1] / 26 + TEXT[:, 0] / 90 - 3 * w), .2, 1)
    Fr = np.empty_like(FACE); Nr = np.empty_like(NORM); v = np.clip((t - 4.4) / 3.9, 0, 1)
    for cx in np.unique(CX): s = CX == cx; yaw = .62 * np.sin(np.pi * (v - .5) * 1.5 - cx / 520); Fr[s] = rot(FACE[s] * K, yaw, .07); Nr[s] = rot(NORM[s], yaw, .07)
    nz = Nr[:, 2]; lam = np.clip(Nr @ LIGHT, 0, 1); uF = (Fr[:, 2] / KS / K + 85) / 215; Fx = Fr.copy(); Fx[:, 0] += CX * K
    th = _th - (t - 3) * (1.1 + 90 / (_r + 60)); Nx = rot(np.c_[_r * np.cos(th), _z, _r * np.sin(th)], 0, 1.0); uN = 1.02 - _r / 430
    a, b, c = ease(t, 2.3, 4.0), ease(t, 3.6, 5.6), ease(t, 7.2, 9.0); m = lambda p, q, u: p * (1 - u[:, None]) + q * u[:, None]
    P = m(m(m(Tx, Nx, a), Fx, b), Tx, c); sw = np.sin(np.pi * c); P[:, 1] += 60 * sw * np.sin(P[:, 0] / 130 + ph[:, 0] * .35)
    l1 = lambda p, q, u: p * (1 - u) + q * u; u = l1(l1(l1(uT, uN, a), uF, b), uT, c)
    shade = (.10 + 1.02 * lam ** 1.25) if mode == "dark" else (.16 + .95 * (1 - lam) ** 1.1); g = l1(l1(l1(lT, .75 + 0 * lT, a), np.where(nz > .03, shade, 0), b), lT, c); hide = np.where(nz > .03, 0, b * (1 - c)) > .6
    persp = 1100 / (1100 - P[:, 2]); X = P[:, 0] * persp + W / 2; Y = -P[:, 1] * persp * (1 + .10 * (1 - np.maximum(a, 0) * (1 - c))) + H / 2; ok = (X >= 0) & (X < W) & (Y >= 0) & (Y < H) & ~hide
    i = (Y[ok] // E.CH).astype(int) * C + (X[ok] // E.CW).astype(int); n0 = np.bincount(i, minlength=R * C); s = lambda q: (np.bincount(i, q[ok], R * C) / np.maximum(n0, 1)).reshape(R, C); n = n0.reshape(R, C)
    L, U = s(g), s(u); solid = 1 - np.exp(-n / 9.); gal = a.mean() * (1 - b.mean()); L = L * (solid * (1 - gal) + gal * 1.25 * (1 - np.exp(-n / 34.)) ** 1.15)
    idx = E.chars(L, .95 + 3 * gal, L); lvl = np.round((.62 + .38 * np.clip(L * 1.3, 0, 1)) * 5) / 5; rgb = color((np.round(U * 14) / 14).ravel()).reshape(R, C, 3)
    rgb = rgb * lvl[..., None] if mode == "dark" else 255 - (255 - rgb) * (.55 + .45 * lvl[..., None])
    E.paint(idx, rgb, BG).save(f"{out}/{k:04d}.png")
for k in only or range(int(FPS * T)): frame(k)
