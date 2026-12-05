"""ros2_why_amr.py - Minh hoạ "Tại sao dùng ROS 2 cho robot tự hành" (1080x1920, 30 fps, bản đầu không lời).

Bài: 09_03 Service và action (nhúng chính), 09_02 Node, topic và message (nhúng lại); liên kết 09_05, 11_01, 11_02.
Lời dẫn tiếng Việt + mốc từng cảnh: vo_scripts_ros2_why_amr.py.

Mọi hình là hàm của thời gian T (giây), dựng lại từng khung từ dữ liệu tính thật:
  - tia LiDAR: dò tia (ray casting) trên bản đồ kho 16 m x 12 m;
  - bản đồ ô lưới (0,5 m/ô): tô từ các lần quét dọc quỹ đạo robot;
  - đường đi: A* trên lưới 0,25 m có nới vật cản (inflation), rút gọn theo tầm nhìn rồi làm mượt Chaikin;
  - v, omega: lấy vi phân quỹ đạo; action: quãng đường còn lại tính từ vị trí robot;
  - cảnh TF: LiDAR lắp quay 180 độ mà TF khai yaw 0 -> điểm quét = ảnh đối xứng qua tâm LiDAR (nhòe khi robot quay).
Chỉ dùng Text (không MathTex). FX_T=giây: dựng một khung (manim -s). FX_RANGE=a,b: chỉ render đoạn [a,b].
"""
import os
import math
import heapq
import numpy as np
from manim import *
from fx_glow import PathFollower, smooth

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 30

TOTAL = 236.0

INK = "#e8eefc"
DIM = "#8a96b0"
CYAN = "#8cfff7"
BLUE = "#8fc4ff"
MINT = "#8dffbd"
LIME = "#dbff9a"
GOLD = "#ffe08a"
AMBER = "#ffb36b"
MAG = "#f08cff"
ROSE = "#ec738f"
RED = "#ff5a6a"
PANEL = "#0d1626"
SANS = "Arial"
SERIF = "Times New Roman"
MONO = "Menlo"


# ------------------------------------------------------------------ tiện ích thời gian
def clamp(x, a=0.0, b=1.0):
    return min(max(x, a), b)


def ramp(T, t0, d=0.5):
    return smooth((T - t0) / d) if d > 0 else float(T >= t0)


def lin(T, t0, d):
    return clamp((T - t0) / d)


def env(T, t0, t1, d=0.5):
    if T <= t0 or T >= t1:
        return 0.0
    return smooth(min(1.0, (T - t0) / d, (t1 - T) / d))


def lerp(a, b, u):
    return a + (b - a) * u


def P3(x, y):
    return np.array([x, y, 0.0])


# ------------------------------------------------------------------ chữ (có bộ nhớ đệm)
_TX = {}


def tx(s, size=28, color=INK, font=SANS, weight=NORMAL, key=None):
    k = (key, s, size, str(color), font, weight)
    m = _TX.get(k)
    if m is None:
        m = Text(s, font=font, font_size=size, color=color, weight=weight)
        _TX[k] = m
    return m


def place(m, pos, alpha=1.0, maxw=None):
    if maxw is not None and m.width > maxw:
        m.scale_to_fit_width(maxw)
    m.move_to(np.array([pos[0], pos[1], 0.0]))
    m.set_opacity(clamp(alpha))
    return m


def text(g, s, pos, alpha=1.0, size=28, color=INK, font=SANS, weight=NORMAL, maxw=8.4, key=None):
    if alpha > 0.01:
        g.add(place(tx(s, size, color, font, weight, key), pos, alpha, maxw))


# ------------------------------------------------------------------ hình cơ bản
def segs(pairs, color, width, op):
    m = VMobject()
    for a, b in pairs:
        m.start_new_path(np.array(a, float))
        m.add_line_to(np.array(b, float))
    m.set_fill(opacity=0)
    m.set_stroke(color, width, clamp(op))
    return m


def polys(rects_scene, fill, fop, stroke=None, sw=0.0, sop=0.0):
    """rects_scene: list of (x0, y0, x1, y1) in scene units."""
    m = VMobject()
    for x0, y0, x1, y1 in rects_scene:
        pts = [P3(x0, y0), P3(x1, y0), P3(x1, y1), P3(x0, y1), P3(x0, y0)]
        m.start_new_path(pts[0])
        m.add_points_as_corners(pts[1:])
    m.set_fill(fill, clamp(fop))
    m.set_stroke(stroke or fill, sw, clamp(sop))
    return m


def dots(points, color, op, size=0.035):
    h = size / 2
    return polys([(p[0] - h, p[1] - h, p[0] + h, p[1] + h) for p in points], color, op)


def pen(p, color, alpha=1.0, r=0.032, halo=0.15, layers=5):
    g = VGroup()
    if alpha < 0.01:
        return g
    for j in range(layers):
        rr = r + halo * (1 - j / layers)
        g.add(Circle(radius=rr, stroke_width=0).set_fill(color, 0.15 * alpha).move_to(p))
    g.add(Circle(radius=r, stroke_width=0).set_fill(WHITE, alpha).move_to(p))
    return g


def comet(F, u, color, alpha=1.0, length=0.35, n=6, width=5.0):
    """Chấm sáng ở F.point_at(u) kèm đuôi dài `length` (đơn vị cảnh) mờ dần."""
    g = VGroup()
    if alpha < 0.01:
        return g
    du = length / max(F.length, 1e-6)
    for k in range(n):
        u0, u1 = u - du * k / n, u - du * (k + 1) / n
        if u1 < 0:
            break
        a, b = F.point_at(u0), F.point_at(u1)
        if np.linalg.norm(a - b) > 1e-4:
            g.add(Line(a, b).set_stroke(color, width * (1 - k / n), alpha * (1 - k / n) ** 1.5))
    g.add(pen(F.point_at(clamp(u)), color, alpha))
    return g


def ring(p, T, t0, color, rmax=0.45, dur=0.7):
    x = (T - t0) / dur
    g = VGroup()
    if x < 0 or x > 1:
        return g
    g.add(Circle(radius=0.12).move_to(p).set_stroke(width=0).set_fill(color, 0.35 * (1 - x) ** 2))
    g.add(Circle(radius=0.05 + rmax * smooth(x) ** 0.6).move_to(p).set_stroke(color, 3, 0.85 * (1 - x) ** 2))
    return g


def arrow(a, b, color, alpha=1.0, width=2.5, tip=0.13):
    a = np.array(a, float)
    b = np.array(b, float)
    d = b - a
    L = np.linalg.norm(d)
    g = VGroup()
    if L < 1e-3 or alpha < 0.01:
        return g
    u = d / L
    n = np.array([-u[1], u[0], 0.0])
    base = b - u * min(tip, L * 0.5)
    g.add(Line(a, base).set_stroke(color, width, alpha))
    g.add(Polygon(b, base + n * tip * 0.5, base - n * tip * 0.5).set_stroke(width=0).set_fill(color, alpha))
    return g


def node(g, label, pos, color, alpha=1.0, w=2.1, h=0.66, size=26, hl=0.0, font=SANS, key=None, label_alpha=None):
    if alpha < 0.01:
        return
    pos = P3(pos[0], pos[1])
    if hl > 0.01:
        g.add(RoundedRectangle(corner_radius=0.22, width=w + 0.22, height=h + 0.22).move_to(pos)
              .set_fill(color, 0.10 * hl * alpha).set_stroke(color, 7, 0.30 * hl * alpha))
    g.add(RoundedRectangle(corner_radius=0.14, width=w, height=h).move_to(pos)
          .set_fill(PANEL, 0.92 * alpha).set_stroke(color, 2.2 + 1.5 * hl, alpha * (0.7 + 0.3 * hl)))
    if label:
        la = alpha if label_alpha is None else label_alpha
        text(g, label, pos, la, size, INK, font, maxw=w - 0.2, key=key or ("node", label, round(pos[0], 1), round(pos[1], 1)))


def chan(g, name, typ, pos, color, alpha=1.0, hl=0.0, w=2.4, h=0.62, size=21):
    node(g, name, pos, color, alpha, w, h, size, hl, MONO, key=("chan", name))
    if typ:
        text(g, typ, (pos[0], pos[1] - 0.52), alpha * 0.85, 15, DIM, MONO, maxw=2.9, key=("type", typ))


def flag(g, p, color, alpha=1.0, label=None):
    if alpha < 0.01:
        return
    g.add(Line(p, p + P3(0, 0.42)).set_stroke(color, 3, alpha))
    g.add(Polygon(p + P3(0, 0.42), p + P3(0.26, 0.33), p + P3(0, 0.24)).set_stroke(width=0).set_fill(color, alpha))
    g.add(ring_static(p, color, alpha))
    if label:
        text(g, label, p + P3(0.0, -0.3), alpha, 22, color, SANS, BOLD, key=("flag", label))


def ring_static(p, color, alpha):
    return Circle(radius=0.12).move_to(p).set_stroke(color, 2.5, 0.8 * alpha).set_fill(color, 0.15 * alpha)


def robot(g, p, th, alpha=1.0, color=CYAN, r=0.175, lidar=None, lidar_yaw=None):
    if alpha < 0.01:
        return
    g.add(pen(p, color, 0.55 * alpha, r=0.001, halo=r * 2.0, layers=5)[:-1])
    g.add(Circle(radius=r).move_to(p).set_stroke(WHITE, 2.5, alpha).set_fill("#0b1220", 0.95 * alpha))
    tip = p + P3(math.cos(th), math.sin(th)) * r * 1.35
    g.add(Line(p, tip).set_stroke(color, 4, alpha))
    if lidar is not None:
        lp = p + P3(math.cos(th), math.sin(th)) * r * 0.45
        g.add(Circle(radius=r * 0.33).move_to(lp).set_stroke(width=0).set_fill(lidar, alpha))
        if lidar_yaw is not None:
            q = lp + P3(math.cos(lidar_yaw), math.sin(lidar_yaw)) * r * 0.62
            g.add(Line(lp, q).set_stroke(WHITE, 2.5, alpha))


# ------------------------------------------------------------------ nền
def background(seed=7, stars=150):
    H, Wd = 1920, 1080
    yy, xx = np.mgrid[0:H, 0:Wd].astype(np.float32)
    r = np.sqrt(((xx - Wd / 2) / (Wd / 2)) ** 2 + ((yy - H * 0.42) / (H / 2)) ** 2)
    k = np.clip(1 - r / 1.25, 0, 1) ** 1.6
    c0, c1 = np.array([5, 7, 13], np.float32), np.array([16, 26, 46], np.float32)
    dith = np.random.default_rng(seed + 1).random((H, Wd, 1), dtype=np.float32) * 1.6 - 0.3
    img = np.clip(c0[None, None, :] + (c1 - c0)[None, None, :] * k[..., None] + dith, 0, 255).astype(np.uint8)
    im = ImageMobject(img)
    im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
    im.stretch_to_fit_width(9.02).stretch_to_fit_height(16.02).move_to(ORIGIN)
    rng = np.random.default_rng(seed)
    st = VGroup(*[Dot([rng.uniform(-4.4, 4.4), rng.uniform(-7.9, 7.9), 0], radius=rng.uniform(0.006, 0.016),
                      color=WHITE, fill_opacity=rng.uniform(0.06, 0.30)) for _ in range(stars)])
    return im, st


# ------------------------------------------------------------------ thế giới: kho 16 m x 12 m
MS = 0.5          # 1 m = 0,5 đơn vị cảnh
MAP_CY = 1.0


def W(x, y):
    return np.array([(x - 8.0) * MS, (y - 6.0) * MS + MAP_CY, 0.0])


def Wp(p):
    return W(p[0], p[1])


SHELVES = [(3.0, 8.6, 9.0, 9.6), (3.0, 5.4, 9.0, 6.4), (11.5, 3.0, 12.5, 9.0), (5.5, 1.5, 7.0, 3.0)]
BOUNDS = (0.0, 0.0, 16.0, 12.0)


def ray_rect(px, py, dx, dy, r):
    x0, y0, x1, y1 = r
    tmin, tmax = -1e9, 1e9
    for p, d, lo, hi in ((px, dx, x0, x1), (py, dy, y0, y1)):
        if abs(d) < 1e-12:
            if p < lo or p > hi:
                return None
        else:
            a, b = (lo - p) / d, (hi - p) / d
            if a > b:
                a, b = b, a
            tmin, tmax = max(tmin, a), min(tmax, b)
    if tmax < max(tmin, 0.0) or tmin <= 0:
        return None
    return tmin


def ray_bounds(px, py, dx, dy, bounds):
    x0, y0, x1, y1 = bounds
    ts = []
    if dx > 1e-12:
        ts.append((x1 - px) / dx)
    if dx < -1e-12:
        ts.append((x0 - px) / dx)
    if dy > 1e-12:
        ts.append((y1 - py) / dy)
    if dy < -1e-12:
        ts.append((y0 - py) / dy)
    return min(ts)


def cast(px, py, ang, rects, bounds=BOUNDS, rmax=7.0):
    dx, dy = math.cos(ang), math.sin(ang)
    best = ray_bounds(px, py, dx, dy, bounds)
    for r in rects:
        t = ray_rect(px, py, dx, dy, r)
        if t is not None and t < best:
            best = t
    return (best, True) if best <= rmax else (rmax, False)


RES = 0.5
GW, GH = 32, 24


class OccMap:
    """Bản đồ ô lưới: thời điểm mỗi ô được biết là trống / có vật (vật thắng)."""

    def __init__(self):
        self.free_t = np.full((GW, GH), np.inf)
        self.occ_t = np.full((GW, GH), np.inf)

    def scan(self, tau, px, py, rects, n=90, wave=0.12):
        for k in range(n):
            a = 2 * math.pi * k / n
            d, hit = cast(px, py, a, rects)
            dx, dy = math.cos(a), math.sin(a)
            s = 0.0
            while s < d - 0.05:
                i, j = int((px + dx * s) / RES), int((py + dy * s) / RES)
                if 0 <= i < GW and 0 <= j < GH:
                    tt = tau + s * wave
                    if self.free_t[i, j] > tt:
                        self.free_t[i, j] = tt
                s += 0.2
            if hit:
                i = min(max(int((px + dx * (d + 0.02)) / RES), 0), GW - 1)
                j = min(max(int((py + dy * (d + 0.02)) / RES), 0), GH - 1)
                tt = tau + d * wave
                if self.occ_t[i, j] > tt:
                    self.occ_t[i, j] = tt

    def draw(self, g, T, alpha):
        if alpha < 0.01:
            return
        occ = self.occ_t <= T
        free = (self.free_t <= T) & ~occ
        h = RES * MS / 2 - 0.02

        def rects(mask):
            out = []
            for i, j in zip(*np.nonzero(mask)):
                c = W((i + 0.5) * RES, (j + 0.5) * RES)
                out.append((c[0] - h, c[1] - h, c[0] + h, c[1] + h))
            return out
        fr = rects(free)
        oc = rects(occ)
        if fr:
            g.add(polys(fr, "#1f4268", 0.55 * alpha))
        if oc:
            g.add(polys(oc, CYAN, 0.80 * alpha))


def world(g, rects, a_shelf, a_grid, fill=0.0):
    if a_grid > 0.005:
        pairs = [(W(x, 0), W(x, 12)) for x in np.arange(0, 16.01, 1.0)] + \
                [(W(0, y), W(16, y)) for y in np.arange(0, 12.01, 1.0)]
        g.add(segs(pairs, "#5a7aa8", 1.0, a_grid))
    if a_shelf > 0.005:
        sc = []
        for x0, y0, x1, y1 in rects:
            p, q = W(x0, y0), W(x1, y1)
            sc.append((p[0], p[1], q[0], q[1]))
        g.add(polys(sc, "#2a3550", fill * a_shelf, "#9fb4d8", 2.0, a_shelf))
        p, q = W(0, 0), W(16, 12)
        g.add(polys([(p[0], p[1], q[0], q[1])], BLACK, 0.0, "#9fb4d8", 2.4, a_shelf))


def lidar_rays(px, py, rects, n=90, frac=1.0, bounds=BOUNDS):
    pairs, hits = [], []
    for k in range(n):
        if k / n > frac:
            break
        a = 2 * math.pi * k / n
        d, hit = cast(px, py, a, rects, bounds)
        q = (px + math.cos(a) * d, py + math.sin(a) * d)
        pairs.append(((px, py), q))
        if hit:
            hits.append(q)
    return pairs, hits


# ------------------------------------------------------------------ lập đường đi: A*
def plan(start, goal, rects, inflate=0.6, res=0.25):
    gw, gh = int(round(16 / res)), int(round(12 / res))
    xs = (np.arange(gw) + 0.5) * res
    ys = (np.arange(gh) + 0.5) * res
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    blk = (X < inflate) | (X > 16 - inflate) | (Y < inflate) | (Y > 12 - inflate)
    for x0, y0, x1, y1 in rects:
        dx = np.maximum(np.maximum(x0 - X, 0), X - x1)
        dy = np.maximum(np.maximum(y0 - Y, 0), Y - y1)
        blk |= np.hypot(dx, dy) < inflate

    def cell(p):
        return (min(max(int(p[0] / res), 0), gw - 1), min(max(int(p[1] / res), 0), gh - 1))
    s, gl = cell(start), cell(goal)
    blk[s] = False
    blk[gl] = False
    openh = [(0.0, s)]
    gs = {s: 0.0}
    came = {}
    nb = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
          (1, 1, 1.4142), (1, -1, 1.4142), (-1, 1, 1.4142), (-1, -1, 1.4142)]
    done = False
    while openh:
        _, c = heapq.heappop(openh)
        if c == gl:
            done = True
            break
        for dx, dy, w in nb:
            n = (c[0] + dx, c[1] + dy)
            if not (0 <= n[0] < gw and 0 <= n[1] < gh) or blk[n]:
                continue
            if dx and dy and (blk[c[0] + dx, c[1]] or blk[c[0], c[1] + dy]):
                continue
            ng = gs[c] + w
            if ng < gs.get(n, 1e18):
                gs[n] = ng
                came[n] = c
                heapq.heappush(openh, (ng + math.hypot(n[0] - gl[0], n[1] - gl[1]), n))
    if not done:
        return None
    path = [gl]
    while path[-1] != s:
        path.append(came[path[-1]])
    path = path[::-1]
    pts = [np.array(start[:2], float)] + [np.array([(i + 0.5) * res, (j + 0.5) * res]) for i, j in path[1:-1]] + \
          [np.array(goal[:2], float)]

    def free(a, b):
        n = int(np.linalg.norm(b - a) / (res * 0.4)) + 2
        for u in np.linspace(0, 1, n):
            c = cell(a + (b - a) * u)
            if blk[c] and c != s and c != gl:
                return False
        return True
    out = [pts[0]]
    i = 0
    while i < len(pts) - 1:
        j = len(pts) - 1
        while j > i + 1 and not free(pts[i], pts[j]):
            j -= 1
        out.append(pts[j])
        i = j
    P = np.array(out)
    for _ in range(3):
        Q = [P[0]]
        for a, b in zip(P[:-1], P[1:]):
            Q.append(0.75 * a + 0.25 * b)
            Q.append(0.25 * a + 0.75 * b)
        Q.append(P[-1])
        P = np.array(Q)
    return [(x, y, 0.0) for x, y in P]


class Traj:
    """Quỹ đạo lấy mẫu 30 Hz: vị trí (m) + hướng (làm mượt, giữ hướng cũ khi đứng yên)."""

    def __init__(self, pos_fn, t0, t1, dt=1 / 30, win=0.6):
        self.t0, self.dt = t0, dt
        n = int(round((t1 - t0) / dt)) + 1
        ts = t0 + np.arange(n) * dt
        P = np.array([np.asarray(pos_fn(t), float)[:2] for t in ts])
        H = [None] * n
        for k in range(n):
            a = P[min(k + 3, n - 1)] - P[max(k - 3, 0)]
            if np.hypot(*a) > 1e-4:
                H[k] = math.atan2(a[1], a[0])
        first = next((h for h in H if h is not None), 0.0)
        last = first
        for k in range(n):
            if H[k] is None:
                H[k] = last
            last = H[k]
        H = np.unwrap(np.array(H))
        w = max(int(win / dt), 1)
        pad = np.concatenate([np.full(w, H[0]), H, np.full(w, H[-1])])
        H = np.convolve(pad, np.ones(2 * w + 1) / (2 * w + 1), mode="same")[w:-w]
        self.P, self.H = P, H

    def k(self, T):
        return min(max(int(round((T - self.t0) / self.dt)), 0), len(self.P) - 1)

    def at(self, T):
        k = self.k(T)
        return self.P[k], self.H[k]

    def vel(self, T):
        k = self.k(T)
        a, b = max(k - 4, 0), min(k + 4, len(self.P) - 1)
        if b == a:
            return 0.0, 0.0
        dt = (b - a) * self.dt
        return np.linalg.norm(self.P[b] - self.P[a]) / dt, (self.H[b] - self.H[a]) / dt


# ---- cảnh 1-2: robot từ A tới B
A0 = (1.5, 3.5)
A2 = (10.2, 4.2)
B0 = (14.5, 10.5)
EXPL = PathFollower([(1.5, 3.5, 0), (4.0, 4.2, 0), (10.2, 4.2, 0)])
PAB = PathFollower(plan(A2, B0, SHELVES))


def pos2(T):
    if T < 26:
        return EXPL.point_at(0)
    if T < 38:
        return EXPL.point_at((T - 26) / 12)
    if T < 48:
        return EXPL.point_at(1)
    return PAB.point_at(clamp((T - 48) / 9.0))


TR2 = Traj(pos2, 0, 58.6)
OCC2 = OccMap()
for _tau in np.arange(26.5, 58.0, 0.25):
    _p, _ = TR2.at(_tau)
    OCC2.scan(_tau, _p[0], _p[1], SHELVES)
PART = np.random.default_rng(3).normal(size=(70, 2))

# ---- cảnh 6: hệ sinh thái
S6 = (1.5, 10.5)
G6 = (14.5, 1.5)
P1 = PathFollower(plan(S6, G6, SHELVES))
V1 = 1.2
T_BOX = 203.5
S_STOP = V1 * (T_BOX - 199.5)
_c = P1.point_at((S_STOP + 2.6) / P1.length)
BOX = None
P2 = None
for _h in (0.5, 0.4, 0.3):
    BOX = (_c[0] - _h, _c[1] - _h, _c[0] + _h, _c[1] + _h)
    _pp = plan(P1.point_at(S_STOP / P1.length), G6, SHELVES + [BOX])
    if _pp is not None:
        P2 = PathFollower(_pp)
        break
V2 = max(1.2, P2.length / 10.0)


def pos6(T):
    if T < 199.5:
        return P1.point_at(0)
    if T < T_BOX:
        return P1.point_at(V1 * (T - 199.5) / P1.length)
    if T < 205:
        return P1.point_at(S_STOP / P1.length)
    return P2.point_at(clamp(V2 * (T - 205) / P2.length))


TR6 = Traj(pos6, 191.0, TOTAL)
OCC6 = OccMap()
for _tau in np.arange(192.5, 216.0, 0.25):
    _p, _ = TR6.at(_tau)
    OCC6.scan(_tau, _p[0], _p[1], SHELVES + ([BOX] if _tau >= T_BOX else []))

# ---- bố cục chung
CHIP_LABELS = ["Cảm nhận", "Bản đồ", "Định vị", "Kế hoạch", "Điều khiển"]
CHIP_COL = [BLUE, CYAN, MINT, LIME, AMBER]
CHIP_X = [-3.44, -1.72, 0.0, 1.72, 3.44]
CHIP_Y = 4.75


def poly_pos(n, R, c):
    return [P3(c[0] + R * math.cos(math.pi / 2 + 2 * math.pi * k / n), c[1] + R * math.sin(math.pi / 2 + 2 * math.pi * k / n))
            for k in range(n)]


P5 = poly_pos(5, 2.8, (0.0, 1.0))
P8 = poly_pos(8, 3.0, (0.0, 1.3))
PAIRS5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
PAIRS8_NEW = [(i, j) for i in range(8) for j in range(i + 1, 8) if j >= 5]
PROTO = ["UART", "TCP", "JSON", "struct C", "UDP", "CSV", "ZeroMQ", "socket", "SHM", "HTTP"]
EXTRA = ["Camera", "Pin", "Tay gắp"]

CAPS = [
    (0.0, 20.0, "Robot tự hành = 5 việc phần mềm"),
    (20.0, 58.0, "Một vòng: cảm nhận → bản đồ → định vị → kế hoạch → điều khiển"),
    (58.0, 95.0, "Không có khung chung: mỗi cặp khối tự nối với nhau"),
    (95.0, 117.0, "Topic: một node đăng, nhiều node nghe"),
    (117.0, 129.0, "Service: hỏi một câu, nhận một câu trả lời"),
    (129.0, 157.0, "Action: mục tiêu → phản hồi → kết quả, hủy được"),
    (157.0, 192.0, "Cùng kiểu dữ liệu chưa chắc cắm là chạy"),
    (192.0, 216.0, "Hệ sinh thái: SLAM Toolbox · Nav2 · RViz2"),
    (216.0, TOTAL + 1, "ROS 2: các khối nói cùng một ngôn ngữ"),
]


def header(T, g):
    a = ramp(T, 0.1, 0.8)
    text(g, "Tại sao dùng ROS 2 cho robot tự hành?", (0, 7.05), a, 46, INK, SERIF, BOLD, maxw=8.4, key="title")
    g.add(Line(P3(-3.9, 5.83), P3(3.9, 5.83)).set_stroke(CYAN, 1.5, 0.35 * a))
    text(g, "Minh hoạ", (-3.62, 7.72), 0.75 * a, 18, CYAN, SANS, BOLD, key="tag")
    for t0, t1, s in CAPS:
        e = env(T, t0, t1, 0.45) if t0 > 0 else (1 - ramp(T, t1 - 0.45, 0.45)) * ramp(T, 0.3, 0.6)
        text(g, s, (0, 6.3), e, 28, "#cfe3ff", SANS, maxw=8.5, key=("cap", s))


# ------------------------------------------------------------------ cảnh 1-2
def chips(T, g, alpha_fn, hl_fn):
    for i in range(5):
        a = alpha_fn(i)
        node(g, CHIP_LABELS[i], (CHIP_X[i], CHIP_Y), CHIP_COL[i], a, 1.62, 0.64, 24, hl_fn(i), key=("chip", i))


HL2 = [(20.5, 26.5), (26.5, 33.0), (33.0, 43.5), (43.5, 48.0), (48.0, 57.5)]


def s12(T, g):
    if T < 20:
        ma = ramp(T, 0.2, 0.8) * (1 - 0.6 * env(T, 16.5, 20.4, 0.5))
    else:
        ma = 1 - ramp(T, 56.5, 1.5)
    world(g, SHELVES, ma * (0.85 if T < 20 else 0.42), ma * 0.10, fill=0.5 if T < 20 else 0.15)
    if T >= 26.5:
        OCC2.draw(g, T, ma)
    p, th = TR2.at(T)
    ps = Wp(p)
    # LiDAR
    if T >= 20.5:
        frac = lin(T, 20.5, 3.5)
        pairs, hits = lidar_rays(p[0], p[1], SHELVES, frac=frac)
        ra = ma * (0.30 if T < 26.5 else 0.13)
        g.add(segs([(Wp(a), Wp(b)) for a, b in pairs], CYAN, 1.2, ra))
        if hits:
            g.add(dots([Wp(h) for h in hits], WHITE, 0.9 * ma, 0.05))
        if frac < 1:
            a = 2 * math.pi * frac
            d, _ = cast(p[0], p[1], a, SHELVES)
            g.add(Line(ps, Wp((p[0] + math.cos(a) * d, p[1] + math.sin(a) * d))).set_stroke(WHITE, 3, 0.9 * ma))
    # A, B
    flag(g, Wp(A0) + P3(0, -0.02), MINT, ma * (1 - ramp(T, 26, 1.0)), "A")
    flag(g, Wp(B0), GOLD, ma, "B")
    # định vị: đám hạt co lại
    la = env(T, 33.0, 40.0, 0.5) * ma
    if la > 0.01:
        sig = lerp(1.1, 0.08, ramp(T, 33.5, 4.5))
        pts = [Wp((p[0] + sig * q[0], p[1] + sig * q[1])) for q in PART]
        g.add(dots(pts, MINT, 0.85 * la, 0.06))
        text(g, "σ ≈ %.2f m" % sig, (0, -2.55), la, 22, MINT, MONO, key=("sig", round(sig, 2)))
    # kế hoạch + điều khiển
    if T >= 43.5:
        u = lin(T, 43.5, 3.0)
        ur = clamp((T - 48) / 9.0) if T >= 48 else 0.0
        if u > ur + 1e-3:
            g.add(VMobject().set_points_as_corners([Wp(q) for q in PAB.subpath(ur, u)]).set_stroke(MINT, 5, 0.9 * ma))
        if T < 46.6:
            g.add(pen(Wp(PAB.point_at(u)), MINT, ma))
        if ur > 1e-3:
            g.add(VMobject().set_points_as_corners([Wp(q) for q in PAB.subpath(0, ur)]).set_stroke(MINT, 2, 0.30 * ma))
    if T >= 57.0:
        g.add(ring(Wp(B0), T, 57.0, GOLD, 0.6, 0.9))
    robot(g, ps, th, ma)
    # v, omega
    va = env(T, 48.3, 57.8, 0.4) * ma
    if va > 0.01:
        v, w = TR2.vel(T)
        text(g, "/cmd_vel   v = %.2f m/s    ω = %+.2f rad/s" % (v, w), (0, -2.55), va, 22, AMBER, MONO,
             maxw=8.3, key=("cmd", round(v, 2), round(w, 2)))
    # SLAM
    sa = env(T, 38.5, 43.6, 0.4)
    if sa > 0.01:
        g.add(segs([(P3(-2.53, 5.18), P3(0.81, 5.18)), (P3(-2.53, 5.18), P3(-2.53, 5.08)), (P3(0.81, 5.18), P3(0.81, 5.08))],
                   GOLD, 3, sa))
        text(g, "SLAM", (-0.86, 5.45), sa, 22, GOLD, SANS, BOLD, key="slam")
    # chip
    if T < 58:
        def alpha_fn(i):
            return ramp(T, 6.0 + 1.0 * i, 0.4)

        def hl_fn(i):
            if T < 12:
                return env(T, 6.0 + i, 7.2 + i, 0.3)
            h = 0.0
            for k, (a, b) in enumerate(HL2):
                if k == i:
                    h = max(h, env(T, a, b, 0.3))
            if i in (1, 2):
                h = max(h, env(T, 38.5, 43.5, 0.3))
            return h
        chips(T, g, alpha_fn, hl_fn)
    # tự viết
    for i in range(5):
        e = env(T, 12.5 + 0.3 * i, 20.0, 0.35)
        text(g, "tự viết", (CHIP_X[i], CHIP_Y - 0.56), e, 18, DIM, SANS, key=("diy", i))
    # ROS 2 ?
    qa = env(T, 16.5, 20.4, 0.4)
    if qa > 0.01:
        text(g, "ROS 2 ?", (0, MAP_CY), qa, 96, CYAN, SANS, BOLD, key="ros?")
        g.add(ring(P3(0, MAP_CY), T, 16.6, CYAN, 1.6, 1.2))


# ------------------------------------------------------------------ cảnh 3: không có ROS 2
def s3(T, g):
    a_all = 1 - ramp(T, 94.4, 1.0)
    if a_all < 0.01:
        return
    m = ramp(T, 58.0, 2.5)
    k8 = ramp(T, 80.5, 2.0)
    pos = []
    for i in range(5):
        chip = P3(CHIP_X[i], CHIP_Y)
        pos.append(lerp(lerp(chip, P5[i], m), P8[i], k8))
    for i in range(3):
        pos.append(P8[5 + i])
    w = lerp(lerp(1.62, 2.0, m), 1.75, k8)
    h = lerp(lerp(0.64, 0.72, m), 0.62, k8)
    brk = env(T, 76.0, 81.5, 0.3)
    wires, labels, pulses = [], [], []
    for k, (i, j) in enumerate(PAIRS5):
        u = lin(T, 62.5 + 0.5 * k, 0.45)
        if u <= 0:
            continue
        a, b = pos[i], pos[j]
        col = BLUE
        broken = i == 0 and 76.0 <= T < 81.5
        if i == 0 and brk > 0:
            col = interpolate_color(ManimColor(BLUE), ManimColor(RED), brk)
        if broken:
            g.add(Line(a, a + (b - a) * 0.42).set_stroke(col, 2.6, 0.75 * a_all))
            g.add(Line(a + (b - a) * 0.58 + P3(0.06, -0.06), b).set_stroke(col, 2.6, 0.75 * a_all))
        else:
            g.add(Line(a, a + (b - a) * u).set_stroke(col, 2.4, 0.6 * a_all))
        la = u * (1 - ramp(T, 80.5, 0.8)) * a_all
        if la > 0.01:
            d = b - a
            nrm = P3(-d[1], d[0]) / (np.linalg.norm(d) + 1e-9)
            mid = (a + b) / 2 + nrm * 0.18
            text(g, PROTO[k], mid, la, 16, interpolate_color(ManimColor(DIM), ManimColor(RED), brk if i == 0 else 0),
                 MONO, key=("proto", k))
        if u >= 1 and not broken:
            ph = (T * (0.45 + 0.13 * (k % 4)) + 0.37 * k) % 2.0
            uu = ph if ph < 1 else 2 - ph
            pulses.append((a + (b - a) * uu, BLUE))
    for k, (i, j) in enumerate(PAIRS8_NEW):
        u = lin(T, 82.5 + 0.13 * k, 0.3)
        if u <= 0:
            continue
        a, b = pos[i], pos[j]
        g.add(Line(a, a + (b - a) * u).set_stroke(ROSE, 2.0, 0.5 * a_all))
        if u >= 1:
            ph = (T * (0.5 + 0.11 * (k % 5)) + 0.29 * k) % 2.0
            uu = ph if ph < 1 else 2 - ph
            pulses.append((a + (b - a) * uu, ROSE))
    for p, c in pulses:
        g.add(pen(p, c, 0.8 * a_all, r=0.022, halo=0.09, layers=4))
    # node
    for i in range(8):
        if i < 5:
            a = a_all
            col = CHIP_COL[i] if T < 60.5 else interpolate_color(ManimColor(CHIP_COL[i]), ManimColor(BLUE), ramp(T, 60.5, 1.0))
            if i == 0 and brk > 0:
                col = interpolate_color(ManimColor(col), ManimColor(RED), brk)
        else:
            a = ramp(T, 81.0 + 0.4 * (i - 5), 0.6) * a_all
            col = ROSE
        hl = env(T, 72.5, 81.5, 0.3) if i == 0 else 0.0
        node(g, None, pos[i], col, a, w, h, 24, hl)
        if i == 0:
            labs = [("Cảm nhận", 1 - ramp(T, 58.5, 1.5)), ("LiDAR A", ramp(T, 58.5, 1.5) * (1 - ramp(T, 72.6, 0.6))),
                    ("LiDAR B", ramp(T, 72.6, 0.6))]
            for s, e in labs:
                text(g, s, pos[0], e * a, 23, INK, SANS, maxw=w - 0.2, key=("n0", s))
        elif i < 5:
            text(g, CHIP_LABELS[i], pos[i], a, 23, INK, SANS, maxw=w - 0.2, key=("n", i))
        else:
            text(g, EXTRA[i - 5], pos[i], a, 23, INK, SANS, maxw=w - 0.2, key=("n", i))
    g.add(ring(pos[0], T, 72.6, AMBER, 0.9, 0.8))
    g.add(ring(pos[0], T, 76.0, RED, 1.1, 0.9))
    # đếm
    text(g, "5 khối  →  5·4/2 = 10 đường nối", (0, -2.6), env(T, 68.0, 80.6, 0.4) * a_all, 26, GOLD, SANS, key="c10")
    text(g, "8 khối  →  8·7/2 = 28 đường nối", (0, -2.6), env(T, 80.6, 95.0, 0.4) * a_all, 26, ROSE, SANS, key="c28")
    text(g, "Xây  ·  Ghép  ·  Bảo trì", (0, -3.3), env(T, 85.5, 95.0, 0.4) * a_all, 34, GOLD, SANS, BOLD, key="bim")
    text(g, "Có thư viện truyền tin khác (MQTT, ZeroMQ…), nhưng ghép và giữ chúng là việc của bạn.",
         (0, -3.95), env(T, 90.5, 95.0, 0.4) * a_all, 18, DIM, SANS, maxw=8.4, key="honest")


# ------------------------------------------------------------------ cảnh 4: graph ROS 2
NW, NH = 2.1, 0.62
XL, XR = -2.95, 2.95
Y1, Y2, Y3, Y4 = 4.3, 2.45, 0.6, -1.05
CW = 2.4


def L_(x, y):
    return P3(x + NW / 2, y)


def R_(x, y):
    return P3(x - NW / 2, y)


F_SCAN_IN = PathFollower([L_(XL, Y1), P3(-CW / 2, Y1), P3(CW / 2, Y1)])
F_SLAM = PathFollower([P3(CW / 2, Y1), R_(XR, Y1 + 0.5)])
F_RVIZ = PathFollower([P3(CW / 2, Y1), R_(XR, Y1 - 0.5)])
F_CMD = PathFollower([L_(XL, Y2), P3(-CW / 2, Y2), P3(CW / 2, Y2), R_(XR, Y2)])
F_SRV = PathFollower([L_(XL, Y3), P3(-CW / 2, Y3), P3(CW / 2, Y3), R_(XR, Y3)])
F_SRV_B = PathFollower(F_SRV.P[::-1])
F_ACT = PathFollower([L_(XL, Y4), P3(-CW / 2, Y4), P3(CW / 2, Y4), R_(XR, Y4)])
F_ACT_B = PathFollower(F_ACT.P[::-1])


def act_s(t):
    """Quãng đường robot đã đi (m) trong cảnh action, hành lang dài 12 m."""
    if t < 131.5:
        return 0.0
    if t < 142.3:
        return 0.6 * (t - 131.5)
    s0 = 0.6 * (142.3 - 131.5)
    if t < 144.0:
        x = t - 142.3
        return s0 + 0.6 * x - 0.6 / (2 * 1.7) * x * x
    s1 = s0 + 0.6 * 1.7 / 2
    if t < 148.0:
        return s1
    return min(s1 + (12.0 - s1) / 6.0 * (t - 148.0), 12.0)


FB_TIMES = list(np.arange(132.5, 142.0, 1.0)) + list(np.arange(149.0, 154.0, 1.0))


def travel(g, F, T, t0, d, color, alpha):
    if t0 <= T <= t0 + d:
        g.add(comet(F, (T - t0) / d, color, alpha))


def s4(T, g):
    a4 = ramp(T, 95.5, 1.0) * (1 - ramp(T, 156.4, 1.0))
    if a4 < 0.01:
        return
    r12 = a4 * (1 - 0.6 * ramp(T, 117.0, 0.8))
    r3 = ramp(T, 117.0, 0.8) * a4 * (1 - 0.6 * ramp(T, 129.0, 0.8))
    r4 = ramp(T, 129.0, 0.8) * a4
    # row 1: /scan
    sa = ramp(T, 100.5, 0.6) * r12
    suba = ramp(T, 106.0, 0.6) * r12
    if sa > 0.01:
        g.add(arrow(L_(XL, Y1), P3(-CW / 2, Y1), CYAN, sa))
    if suba > 0.01:
        g.add(arrow(P3(CW / 2, Y1), R_(XR, Y1 + 0.5), CYAN, suba))
        g.add(arrow(P3(CW / 2, Y1), R_(XR, Y1 - 0.5), CYAN, suba))
    if T >= 100.8:
        k0 = max(int((T - 0.8 - 100.8) / 0.5), 0)
        k1 = int((T - 100.8) / 0.5)
        for k in range(k0, k1 + 1):
            e = 100.8 + 0.5 * k
            travel(g, F_SCAN_IN, T, e, 0.45, CYAN, sa)
            if e + 0.45 >= 106.0:
                travel(g, F_SLAM, T, e + 0.45, 0.3, CYAN, suba)
                travel(g, F_RVIZ, T, e + 0.45, 0.3, CYAN, suba)
                g.add(ring(R_(XR, Y1 + 0.5), T, e + 0.75, CYAN, 0.25, 0.35))
                g.add(ring(R_(XR, Y1 - 0.5), T, e + 0.75, CYAN, 0.25, 0.35))
    node(g, "lidar_driver", (XL, Y1), BLUE, r12, NW, NH, 20, env(T, 100.5, 106.0, 0.3), MONO)
    node(g, "slam_toolbox", (XR, Y1 + 0.5), MINT, r12 * (0.55 + 0.45 * suba), NW, 0.52, 20, 0.0, MONO)
    node(g, "rviz2", (XR, Y1 - 0.5), MINT, r12 * (0.55 + 0.45 * suba), NW, 0.52, 20, 0.0, MONO)
    chan(g, "/scan", "sensor_msgs/LaserScan", (0, Y1), CYAN, sa, env(T, 100.5, 111.5, 0.3), CW)
    text(g, "đăng (publish)", (-1.6, Y1 + 0.34), env(T, 101.0, 117.0, 0.4) * sa, 15, CYAN, SANS, key="pub")
    text(g, "nghe (subscribe)", (1.62, Y1 + 0.95), env(T, 106.3, 117.0, 0.4) * suba, 15, CYAN, SANS, key="sub")
    # row 2: /cmd_vel
    ca = ramp(T, 111.5, 0.6) * r12
    if ca > 0.01:
        g.add(arrow(L_(XL, Y2), P3(-CW / 2, Y2), LIME, ca))
        g.add(arrow(P3(CW / 2, Y2), R_(XR, Y2), LIME, ca))
    if T >= 112.0:
        k0 = max(int((T - 0.7 - 112.0) / 0.4), 0)
        k1 = int((T - 112.0) / 0.4)
        for k in range(k0, k1 + 1):
            e = 112.0 + 0.4 * k
            travel(g, F_CMD, T, e, 0.6, LIME, ca)
            g.add(ring(R_(XR, Y2), T, e + 0.6, LIME, 0.22, 0.3))
    node(g, "planner", (XL, Y2), BLUE, r12, NW, NH, 20, env(T, 111.5, 117.0, 0.3), MONO)
    node(g, "controller", (XR, Y2), BLUE, r12, NW, NH, 20, env(T, 111.5, 117.0, 0.3), MONO)
    chan(g, "/cmd_vel", "geometry_msgs/Twist", (0, Y2), LIME, ca, env(T, 111.5, 117.0, 0.3), CW)
    # row 3: service
    if r3 > 0.01:
        g.add(arrow(L_(XL, Y3), P3(-CW / 2, Y3), AMBER, r3 * 0.8))
        g.add(arrow(P3(CW / 2, Y3), R_(XR, Y3), AMBER, r3 * 0.8))
        travel(g, F_SRV, T, 122.0, 1.2, AMBER, r3)
        g.add(ring(R_(XR, Y3), T, 123.2, AMBER, 0.5, 0.6))
        travel(g, F_SRV_B, T, 123.6, 1.2, GOLD, r3)
        g.add(ring(L_(XL, Y3), T, 124.8, GOLD, 0.5, 0.6))
        text(g, "yêu cầu: map.yaml", (0, Y3 + 0.48), env(T, 121.8, 123.5, 0.3) * r3, 16, AMBER, MONO, key="req")
        text(g, "phản hồi: thành công", (0, Y3 + 0.48), env(T, 123.6, 129.0, 0.3) * r3, 16, GOLD, MONO, key="res")
        ma = ramp(T, 124.8, 0.5) * r3
        if ma > 0.01:
            cs = []
            for i in range(6):
                for j in range(3):
                    if (i * 7 + j * 3) % 5 != 0:
                        x0, y0 = XL - 0.45 + i * 0.15, Y3 - 0.62 + j * 0.15
                        cs.append((x0, y0, x0 + 0.12, y0 + 0.12))
            g.add(polys(cs, CYAN, 0.7 * ma))
    node(g, "nav_client", (XL, Y3), BLUE, r3, NW, NH, 20, env(T, 121.5, 125.5, 0.3), MONO, key="nc3")
    node(g, "map_server", (XR, Y3), AMBER, r3, NW, NH, 20, env(T, 123.0, 124.0, 0.2), MONO)
    chan(g, "/map_server/load_map", "nav2_msgs/srv/LoadMap", (0, Y3), AMBER, r3, env(T, 117.0, 126.0, 0.3), CW, size=17)
    # row 4: action
    if r4 > 0.01:
        g.add(arrow(L_(XL, Y4), P3(-CW / 2, Y4), MAG, r4 * 0.8))
        g.add(arrow(P3(CW / 2, Y4), R_(XR, Y4), MAG, r4 * 0.8))
        travel(g, F_ACT, T, 130.5, 1.0, MAG, r4)
        travel(g, F_ACT, T, 147.0, 1.0, MAG, r4)
        travel(g, F_ACT, T, 141.5, 0.8, RED, r4)
        travel(g, F_ACT_B, T, 144.0, 0.8, RED, r4)
        travel(g, F_ACT_B, T, 154.0, 0.8, MINT, r4)
        for e in FB_TIMES:
            travel(g, F_ACT_B, T, e, 0.6, "#f6c2ff", r4 * 0.9)
        g.add(ring(L_(XL, Y4), T, 144.8, RED, 0.5, 0.6))
        g.add(ring(L_(XL, Y4), T, 154.8, MINT, 0.6, 0.8))
        # hành lang
        x0, x1, yc = -3.6, 3.6, -2.5
        g.add(polys([(x0, yc - 0.35, x1, yc + 0.35)], PANEL, 0.8 * r4, "#9fb4d8", 1.5, 0.6 * r4))
        s = act_s(T)
        sx = lambda q: -3.3 + q * 6.6 / 12.0
        if T >= 131.0 or T >= 147.5:
            g.add(Line(P3(sx(s), yc), P3(sx(12.0), yc)).set_stroke(MAG, 3, 0.55 * r4))
        if s > 0.01:
            g.add(Line(P3(sx(0), yc), P3(sx(s), yc)).set_stroke(MAG, 1.5, 0.25 * r4))
        flag(g, P3(sx(12.0), yc - 0.12), MINT if T >= 154 else MAG, r4)
        g.add(ring(P3(sx(12.0), yc), T, 154.0, MINT, 0.7, 0.8))
        robot(g, P3(sx(s), yc), 0.0, r4, MAG, 0.16)
        # phản hồi + trạng thái
        last = None
        for e in FB_TIMES:
            if T >= e + 0.6:
                last = e
        if last is not None and T < 156.5:
            rem = 12.0 - act_s(last)
            text(g, "feedback: còn %.1f m" % rem, (0, -3.25), r4, 20, "#f6c2ff", MONO, key=("fb", round(rem, 1)))
        st = None
        if 131.5 <= T < 144.8 or 148.0 <= T < 154.8:
            st, sc = "status: ĐANG CHẠY", MAG
        elif 144.8 <= T < 148.0:
            st, sc = "status: ĐÃ HỦY", RED
        elif T >= 154.8:
            st, sc = "status: THÀNH CÔNG", MINT
        if st:
            text(g, st, (0, -3.8), r4, 20, sc, MONO, key=("st", st))
        text(g, "mục tiêu", (0, Y4 + 0.48), env(T, 130.3, 132.0, 0.3) * r4, 16, MAG, MONO, key="goal1")
        text(g, "hủy", (0, Y4 + 0.48), env(T, 141.4, 143.0, 0.3) * r4, 16, RED, MONO, key="cancel")
        text(g, "mục tiêu mới", (0, Y4 + 0.48), env(T, 146.8, 148.5, 0.3) * r4, 16, MAG, MONO, key="goal2")
        text(g, "kết quả", (0, Y4 + 0.48), env(T, 153.9, 156.5, 0.3) * r4, 16, MINT, MONO, key="result")
    node(g, "nav_client", (XL, Y4), BLUE, r4, NW, NH, 20, 0.0, MONO, key="nc4")
    node(g, "bt_navigator", (XR, Y4), MAG, r4, NW, NH, 20, env(T, 130.5, 154.8, 0.3) * 0.6, MONO)
    chan(g, "/navigate_to_pose", "nav2_msgs/action/NavigateToPose", (0, Y4), MAG, r4, env(T, 129.0, 156.0, 0.3), CW, size=17)


# ------------------------------------------------------------------ cảnh 5: chuẩn hoá và TF
ROOM = (0.0, 0.0, 7.0, 5.0)
ROOM_RECTS = [(4.7, 0.7, 5.7, 1.7), (0.8, 3.4, 1.5, 4.1), (2.0, 0.0, 3.6, 0.6)]
ROBOT5 = (3.2, 2.4)
MOUNT = 0.3
Y5 = 4.4


def Wr(x, y):
    return P3(x - 3.5, y - 2.5 + 0.75)


def yaw_true(T):
    return math.pi * ramp(T, 170.5, 1.5)


def yaw_decl(T):
    return math.pi * ramp(T, 177.5, 2.0)


def scan5(tau, n=120):
    th = 0.35 * (tau - 157.0)
    lx, ly = ROBOT5[0] + MOUNT * math.cos(th), ROBOT5[1] + MOUNT * math.sin(th)
    yt, yd = yaw_true(tau), yaw_decl(tau)
    pts = []
    for k in range(n):
        al = 2 * math.pi * k / n
        d, hit = cast(lx, ly, th + yt + al, ROOM_RECTS, ROOM, 9.0)
        if hit:
            ang = th + yd + al
            pts.append((lx + d * math.cos(ang), ly + d * math.sin(ang)))
    return pts, abs(yt - yd) < 0.05, th


def s5(T, g):
    a5 = ramp(T, 157.5, 1.0) * (1 - ramp(T, 191.4, 1.0))
    if a5 < 0.01:
        return
    sw = ramp(T, 159.0, 1.5)
    dev = interpolate_color(ManimColor(BLUE), ManimColor(MINT), sw)
    g.add(arrow(L_(XL, Y5), P3(-CW / 2, Y5), CYAN, a5))
    g.add(arrow(P3(CW / 2, Y5), R_(XR, Y5), CYAN, a5))
    paused = 159.0 <= T < 160.5
    if not paused:
        k0 = max(int((T - 0.8 - 157.6) / 0.5), 0)
        k1 = int((T - 157.6) / 0.5)
        for k in range(k0, k1 + 1):
            e = 157.6 + 0.5 * k
            if 158.6 < e < 160.5:
                continue
            travel(g, F_CMD_5, T, e, 0.75, CYAN, a5)
    node(g, None, (XL, Y5), dev, a5, NW, NH, 20, env(T, 159.0, 161.0, 0.3))
    text(g, "driver A", (XL, Y5), a5 * (1 - sw), 20, INK, MONO, key="drvA")
    text(g, "driver B", (XL, Y5), a5 * sw, 20, INK, MONO, key="drvB")
    text(g, "LiDAR A", (XL, Y5 + 0.55), a5 * (1 - sw), 17, BLUE, SANS, key="lA")
    text(g, "LiDAR B", (XL, Y5 + 0.55), a5 * sw, 17, MINT, SANS, key="lB")
    g.add(ring(P3(XL, Y5), T, 160.5, MINT, 0.8, 0.8))
    chan(g, "/scan", None, (0, Y5), CYAN, a5, env(T, 168.0, 171.0, 0.3), CW)
    ok = not (yaw_true(T) - yaw_decl(T) > 0.05)
    node(g, "slam_toolbox", (XR, Y5), MINT if ok else RED, a5, NW, NH, 20, 0.0, MONO, key="slam5")
    text(g, "header.frame_id: \"laser\"", (0, Y5 - 0.52), env(T, 168.0, 192.0, 0.4) * a5, 16, GOLD, MONO, key="fid")
    # phòng
    p0, p1 = Wr(0, 0), Wr(7, 5)
    g.add(polys([(p0[0], p0[1], p1[0], p1[1])], PANEL, 0.6 * a5, "#9fb4d8", 2.0, 0.45 * a5))
    sc = []
    for x0, y0, x1, y1 in ROOM_RECTS:
        q0, q1 = Wr(x0, y0), Wr(x1, y1)
        sc.append((q0[0], q0[1], q1[0], q1[1]))
    g.add(polys(sc, "#2a3550", 0.35 * a5, "#9fb4d8", 1.6, 0.45 * a5))
    # điểm quét tích luỹ 2,5 s
    good, bad = [], []
    tt = math.floor((T - 157.0) / 0.25) * 0.25 + 157.0
    for k in range(10):
        tau = tt - 0.25 * k
        if tau < 158.0:
            break
        if 159.0 <= tau < 160.5:
            continue
        pts, okk, _ = scan5(tau)
        fade = 1 - k / 10
        (good if okk else bad).append((pts, fade))
    for pts, f in good:
        g.add(dots([Wr(*p) for p in pts], MINT, 0.9 * f * a5, 0.06))
    for pts, f in bad:
        g.add(dots([Wr(*p) for p in pts], RED, 0.9 * f * a5, 0.06))
    th = 0.35 * (T - 157.0)
    rp = Wr(*ROBOT5)
    robot(g, rp, th, a5, CYAN, 0.3, lidar=dev, lidar_yaw=th + yaw_true(T))
    st = "slam_toolbox: bản đồ khớp" if ok else "slam_toolbox: bản đồ nhòe"
    if not paused:
        text(g, st, (0, -2.3), a5, 22, MINT if ok else RED, MONO, key=("st5", ok))
    else:
        text(g, "đổi cảm biến…", (0, -2.3), a5, 22, DIM, MONO, key="swap5")
    tfa = env(T, 168.0, 183.5, 0.4) * a5
    yd = yaw_decl(T)
    text(g, "TF: base_link → laser   x = 0.30 m   yaw = %d°" % int(round(math.degrees(yd))), (0, -3.0), tfa, 19,
         RED if (yaw_true(T) - yd) > 0.05 else GOLD, MONO, maxw=8.4, key=("tf", int(round(math.degrees(yd)))))
    ra = ramp(T, 183.5, 0.5) * a5
    for i, s in enumerate(["driver đúng", "hệ tọa độ (TF) đúng", "cấu hình đúng"]):
        e = ramp(T, 183.8 + 0.6 * i, 0.4) * a5
        node(g, s, (-2.95 + 2.95 * i, -3.05), GOLD, e, 2.75, 0.56, 19, 0.0, SANS, key=("cond", i))


F_CMD_5 = PathFollower([L_(XL, Y5), P3(-CW / 2, Y5), P3(CW / 2, Y5), R_(XR, Y5)])


# ------------------------------------------------------------------ cảnh 6: hệ sinh thái
def s6(T, g):
    a6 = ramp(T, 192.0, 1.0) * (1 - ramp(T, 215.4, 1.0))
    if a6 < 0.01:
        return
    world(g, SHELVES, a6 * 0.35, a6 * 0.08, fill=0.1)
    OCC6.draw(g, T, a6)
    p, th = TR6.at(T)
    rects = SHELVES + ([BOX] if T >= T_BOX else [])
    pairs, hits = lidar_rays(p[0], p[1], rects)
    g.add(segs([(Wp(a), Wp(b)) for a, b in pairs], CYAN, 1.1, 0.12 * a6))
    if hits:
        g.add(dots([Wp(h) for h in hits], WHITE, 0.85 * a6, 0.05))
    flag(g, Wp(G6), GOLD, a6, None)
    if T >= T_BOX:
        q0, q1 = Wp(BOX[:2]), Wp(BOX[2:])
        g.add(polys([(q0[0], q0[1], q1[0], q1[1])], AMBER, 0.45 * a6, AMBER, 2.5, a6))
        g.add(ring((q0 + q1) / 2, T, T_BOX, RED, 0.8, 0.9))
    # đường đi
    if T >= 198.0:
        u = lin(T, 198.0, 1.5)
        ur = clamp(V1 * (T - 199.5) / P1.length) if T >= 199.5 else 0.0
        ur = min(ur, S_STOP / P1.length)
        a_old = a6 * (1 - ramp(T, T_BOX, 1.5))
        col = MINT if T < T_BOX else RED
        if u > ur + 1e-3 and a_old > 0.01:
            g.add(VMobject().set_points_as_corners([Wp(q) for q in P1.subpath(ur, u)]).set_stroke(col, 4.5, 0.9 * a_old))
        if T < 199.6:
            g.add(pen(Wp(P1.point_at(u)), MINT, a6))
    if T >= 203.8:
        u2 = lin(T, 203.8, 1.2)
        ur2 = clamp(V2 * (T - 205) / P2.length) if T >= 205 else 0.0
        if u2 > ur2 + 1e-3:
            g.add(VMobject().set_points_as_corners([Wp(q) for q in P2.subpath(ur2, u2)]).set_stroke(MINT, 4.5, 0.9 * a6))
        if T < 205.1:
            g.add(pen(Wp(P2.point_at(u2)), MINT, a6))
    robot(g, Wp(p), th, a6)
    # nhãn gói
    text(g, "SLAM Toolbox: dựng bản đồ", (-1.9, 4.65), env(T, 192.5, 216.0, 0.4) * a6, 20, CYAN, SANS, key="tb")
    text(g, "Nav2: lập đường + bám đường", (1.95, 4.65), env(T, 198.0, 216.0, 0.4) * a6, 20, MINT, SANS, key="nv")
    # RViz2
    ra = ramp(T, 209.0, 0.6) * a6
    if ra > 0.01:
        p0, p1 = W(0, 0), W(16, 12)
        g.add(RoundedRectangle(corner_radius=0.12, width=p1[0] - p0[0] + 0.3, height=p1[1] - p0[1] + 0.75)
              .move_to(P3(0, (p0[1] + p1[1]) / 2 + 0.22)).set_fill(opacity=0).set_stroke(INK, 2.0, 0.7 * ra))
        for i, c in enumerate([RED, GOLD, MINT]):
            g.add(Circle(radius=0.06).move_to(P3(-3.95 + 0.2 * i, p1[1] + 0.33)).set_stroke(width=0).set_fill(c, ra))
        text(g, "RViz2", (-3.0, p1[1] + 0.33), ra, 20, INK, SANS, BOLD, key="rviz")
        text(g, "dữ liệu minh họa", (3.1, p1[1] + 0.33), ra * 0.8, 15, DIM, SANS, key="demo")
        items = [("Tia quét LiDAR", CYAN, "dot"), ("Bản đồ ô lưới", CYAN, "sq"), ("Đường đi", MINT, "line"),
                 ("Vị trí robot", WHITE, "circ")]
        for i, (s, c, kind) in enumerate(items):
            e = ramp(T, 209.4 + 0.35 * i, 0.4) * a6
            x = -3.6 + (i % 2) * 4.1
            y = -2.55 - (i // 2) * 0.55
            if kind == "dot":
                g.add(dots([P3(x, y)], c, e, 0.09))
            elif kind == "sq":
                g.add(polys([(x - 0.11, y - 0.11, x + 0.11, y + 0.11)], c, 0.8 * e))
            elif kind == "line":
                g.add(Line(P3(x - 0.15, y), P3(x + 0.15, y)).set_stroke(c, 4, e))
            else:
                g.add(Circle(radius=0.1).move_to(P3(x, y)).set_stroke(c, 2.5, e))
            g.add(place(tx(s, 20, INK, SANS, key=("leg", i)), P3(x + 0.3, y), e).align_to(P3(x + 0.3, y), LEFT))


# ------------------------------------------------------------------ cảnh 7: tóm lại
PILLS = [("Hạ tầng dùng lại được", "Topic · Service · Action, build, log, công cụ", CYAN),
         ("Giao diện chuẩn", "sensor_msgs/LaserScan · geometry_msgs/Twist …", MAG),
         ("Hệ sinh thái lớn", "SLAM Toolbox · Nav2 · RViz2 · MoveIt 2", MINT)]
LESSONS = ["09_02 Node, topic", "09_03 Service, action", "09_05 TF2", "11_01 SLAM", "11_02 Nav2"]


def s7(T, g):
    a7 = ramp(T, 216.0, 0.8)
    if a7 < 0.01:
        return
    for i, (t1, t2, c) in enumerate(PILLS):
        e = ramp(T, 216.5 + 1.6 * i, 0.5) * a7
        if e < 0.01:
            continue
        y = 4.1 - 1.35 * i
        rr = RoundedRectangle(corner_radius=0.25, width=8.0, height=1.1).move_to(P3(0, y))
        g.add(rr.set_fill(PANEL, 0.9 * e).set_stroke(c, 2.2, 0.8 * e))
        text(g, t1, (0, y + 0.2), e, 30, c, SANS, BOLD, key=("pill", i))
        text(g, t2, (0, y - 0.25), e * 0.85, 17, DIM, MONO, maxw=7.6, key=("pills", i))
        # bút sáng chạy quanh viền
        F = PILL_F[i]
        u = ((T - 216.5) * 0.18 + i / 3) % 1.0
        g.add(comet(F, u, c, e, length=1.2, n=8, width=4))
    text(g, "ROS 2 không viết hộ chức năng cho robot.", (0, -0.45), ramp(T, 223.0, 0.5) * a7, 26, INK, SANS, key="f1")
    text(g, "Nó cho các khối nói cùng một ngôn ngữ.", (0, -1.0), ramp(T, 224.8, 0.5) * a7, 26, GOLD, SANS, key="f2")
    text(g, "Xem tiếp", (0, -1.85), ramp(T, 229.0, 0.4) * a7, 22, DIM, SANS, key="next")
    for i, s in enumerate(LESSONS):
        e = ramp(T, 229.3 + 0.45 * i, 0.4) * a7
        x = [-2.75, 0.0, 2.75, -1.4, 1.4][i]
        y = -2.5 if i < 3 else -3.2
        node(g, s, (x, y), CYAN if i < 3 else MINT, e, 2.6, 0.56, 18, 0.0, SANS, key=("les", i))


def _pill_path(y, w=8.0, h=1.1, r=0.25, n=12):
    pts = []
    cx = [(w / 2 - r, h / 2 - r, 0), (-(w / 2 - r), h / 2 - r, 90), (-(w / 2 - r), -(h / 2 - r), 180), (w / 2 - r, -(h / 2 - r), 270)]
    for x, yy, a0 in cx:
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((x + r * math.cos(a), y + yy + r * math.sin(a), 0))
    return PathFollower(pts, closed=True)


PILL_F = [_pill_path(4.1 - 1.35 * i) for i in range(3)]


# ------------------------------------------------------------------ khung
def frame(T):
    g = VGroup()
    if T < 58.6:
        s12(T, g)
    if 57.9 <= T < 95.6:
        s3(T, g)
    if 95.0 <= T < 157.6:
        s4(T, g)
    if 157.0 <= T < 192.6:
        s5(T, g)
    if 191.9 <= T < 216.6:
        s6(T, g)
    if T >= 215.9:
        s7(T, g)
    header(T, g)
    fade = max(1 - ramp(T, 0.0, 0.6), ramp(T, TOTAL - 1.2, 1.1))
    if fade > 0.01:
        g.add(Rectangle(width=9.2, height=16.2).set_stroke(width=0).set_fill(BLACK, fade))
    return g


class Ros2WhyAMR(Scene):
    def construct(self):
        t = ValueTracker(0.0)
        im, st = background()
        self.add(im, st)
        dyn = VGroup()

        def redraw(m):
            m.submobjects = list(frame(t.get_value()).submobjects)
        dyn.add_updater(redraw)
        redraw(dyn)
        self.add(dyn)
        pt = os.environ.get("FX_T")
        if pt is not None:
            t.set_value(float(pt))
            dyn.update(0)
            return
        a, b = 0.0, TOTAL
        if os.environ.get("FX_RANGE"):
            a, b = map(float, os.environ["FX_RANGE"].split(","))
        t.set_value(a)
        # Để trống nhóm động trước play: Scene.get_moving_mobjects chụp danh sách họ (family) phẳng lúc bắt đầu play,
        # nên mọi mobject con có sẵn lúc đó sẽ bị vẽ đè ở mọi khung (lớp đen fade-in kẹt lại). Updater dựng khung đầu.
        dyn.submobjects = []
        self.play(t.animate.set_value(b), run_time=b - a, rate_func=linear)
