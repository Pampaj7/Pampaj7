"""Autostereogram hiding a 3D face, plus what a stereo matcher recovers from it. Usage: stereogram.py out_dir (needs in/face.obj)"""
import sys, numpy as np, cv2, trimesh
from PIL import Image
out = sys.argv[1]; W, H, P, D = 1200, 420, 132, 28      # size, pattern period, largest disparity (px)
v, f = [], []
for l in open("in/face.obj"):
    p = l.split()
    if p and p[0] == "v": v.append([float(x) for x in p[1:4]])
    elif p and p[0] == "f": f.append([int(x.split("/")[0]) - 1 for x in p[1:4]])
m = trimesh.Trimesh(np.array(v), np.array(f)).subdivide().subdivide_loop(iterations=3); v = np.asarray(m.vertices); tri = v[np.asarray(m.faces)]
v0 = v.min(0); v1 = v.max(0); s = 372 / (v1[1] - v0[1]); c = (v0 + v1) / 2
rng = np.random.default_rng(3); z = np.full((H, W), -1.)
b = rng.dirichlet([1, 1, 1], (len(tri), 60)); q = np.einsum("nkc,ncd->nkd", b, tri).reshape(-1, 3)
x = ((q[:, 0] - c[0]) * s + W / 2).astype(int); y = (H / 2 - (q[:, 1] - c[1]) * s).astype(int); d = (q[:, 2] - v0[2]) / (v1[2] - v0[2])
np.maximum.at(z, (y, x), d); hole = cv2.morphologyEx((z >= 0).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7)))
z = cv2.dilate(z, np.ones((3, 3))); z = np.where(hole > 0, .30 + .70 * np.clip(z, 0, 1), 0); z = cv2.GaussianBlur(z, (0, 0), 1.2)
# texture tile: soft dots at several scales, blue and amber
tile = np.zeros((H, P, 3)); tile[:] = (17, 26, 46); pal = np.array([(28, 58, 130), (42, 98, 196), (90, 162, 238), (180, 220, 255), (255, 243, 220), (255, 184, 88), (255, 154, 60)], float)
for n, r0, r1 in ((900, 4, 8), (2600, 2, 4), (4200, 1, 2)):
    for _ in range(n):
        cx, cy, r = rng.integers(0, P), rng.integers(0, H), int(rng.integers(r0, r1 + 1)); col = pal[rng.choice(7, p=[.2, .22, .2, .14, .06, .1, .08])] * rng.uniform(.7, 1)
        for o in (-P, 0, P): cv2.circle(tile, (int(cx + o), int(cy)), r, col.tolist(), -1, cv2.LINE_AA)
img = np.zeros((H, W, 3)); img[:, :P] = tile; r = np.arange(H)
for i in range(P, W):                                           # each pixel copies the one a period (minus disparity) to its left: nearer = shorter period
    u = np.minimum(i - P + D * z[:, i - P // 2], i - 1); a = u.astype(int); k = (u - a)[:, None]
    img[:, i] = img[r, a] * (1 - k) + img[r, np.minimum(a + 1, i - 1)] * k
for e in (-1, 1): cv2.circle(img, (W // 2 + e * P // 2, 16), 8, (13, 17, 23), -1, cv2.LINE_AA); cv2.circle(img, (W // 2 + e * P // 2, 16), 6, (255, 255, 255), -1, cv2.LINE_AA)
img = np.clip(img, 0, 255).astype(np.uint8); Image.fromarray(img).save(out + "/stereogram.webp", quality=82, method=6)
# solve it back from the published file with plain block matching
g = np.asarray(Image.open(out + "/stereogram.webp").convert("RGB")).astype(np.float32); cost = []
for dd in range(0, D + 3):
    s_ = P - dd; e = np.full((H, W), 1e4, np.float32); e[:, s_:] = np.abs(g[:, s_:] - g[:, :W - s_]).mean(2); cost.append(cv2.boxFilter(e, -1, (13, 9)))
disp = np.argmin(cost, 0).astype(np.float32); disp = cv2.medianBlur(disp, 5); disp = np.roll(disp, -P // 2, 1); disp[:, :P] = 0; disp[:, -P:] = 0
true = D * z; ok = z > 0; print("median error inside the face: %.2f px, share within 2 px: %.0f%%" % (np.median(np.abs(disp - true)[ok]), 100 * np.mean(np.abs(disp - true)[ok] < 2)))
Image.fromarray(cv2.cvtColor(cv2.applyColorMap(np.uint8(np.clip(disp / D, 0, 1) * 255), cv2.COLORMAP_INFERNO), cv2.COLOR_BGR2RGB)).save(out + "/stereogram-solved.webp", quality=80)
