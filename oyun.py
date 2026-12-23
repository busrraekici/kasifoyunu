import math
import random
import tkinter as tk

# ==============================================================================
# KÂŞİF PARKUR - 2D Platform & Macera (Saf Python / Tkinter, Kurulumsuz)
# ==============================================================================

W, H = 1200, 680
FPS_MS = 16

THEMES = [
    {
        "name": "1. Zümrüt Vadi",
        "sky": "#7ec8e3",
        "horizon": "#c9f0ff",
        "sun": "#fff3a1",
        "hill1": "#4ea86d",
        "hill2": "#2d7a4d",
        "plat_top": "#57c25b",
        "plat_body": "#6e4c30",
        "plat_outline": "#422b18",
        "cloud": "#ffffff",
        "hazard": "#d93838",
        "bounce": "#e84a7f",
        "crumble": "#a68b6b",
        "accent": "#ffd166",
        "ui_bg": "#1f2f24",
    },
    {
        "name": "2. Kızıl Kanyon",
        "sky": "#f28f52",
        "horizon": "#ffd599",
        "sun": "#fff0b3",
        "hill1": "#c96242",
        "hill2": "#913b29",
        "plat_top": "#e07a3f",
        "plat_body": "#7d3523",
        "plat_outline": "#471c12",
        "cloud": "#ffe3cc",
        "hazard": "#3d1e26",
        "bounce": "#2ec4b6",
        "crumble": "#b5835a",
        "accent": "#ffd166",
        "ui_bg": "#331b14",
    },
    {
        "name": "3. Gece Zirvesi",
        "sky": "#1b263b",
        "horizon": "#3b4d70",
        "sun": "#f0f4ff",
        "hill1": "#2c3e59",
        "hill2": "#1c283d",
        "plat_top": "#e8f1f8",
        "plat_body": "#4a5c73",
        "plat_outline": "#263242",
        "cloud": "#8da0ba",
        "hazard": "#ff4d6d",
        "bounce": "#4cc9f0",
        "crumble": "#7a8ea3",
        "accent": "#ffd166",
        "ui_bg": "#121a29",
    },
]


class Platform:
    def __init__(self, x, y, w, h, kind="solid", dx=0, dy=0, speed=0.0):
        self.bx, self.by = x, y
        self.x, self.y, self.w, self.h = x, y, w, h
        self.kind = kind
        self.dx_max, self.dy_max = dx, dy
        self.speed = speed
        self.phase = 0.0
        self.vx = 0.0
        self.triggered = False
        self.crumble_t = 0.8
        self.broken = False
        self.respawn_t = 2.5

    def reset(self):
        self.x, self.y = self.bx, self.by
        self.phase = 0.0
        self.vx = 0.0
        self.triggered = False
        self.crumble_t = 0.8
        self.broken = False
        self.respawn_t = 2.5

    def update(self, dt):
        self.vx = 0.0
        if self.kind == "moving":
            prev = self.x
            self.phase += self.speed * dt
            off = (math.sin(self.phase) + 1.0) * 0.5
            self.x = self.bx + self.dx_max * off
            self.y = self.by + self.dy_max * off
            self.vx = self.x - prev
        elif self.kind == "crumble":
            if self.triggered and not self.broken:
                self.crumble_t -= dt
                if self.crumble_t <= 0:
                    self.broken = True
                    self.respawn_t = 2.5
            elif self.broken:
                self.respawn_t -= dt
                if self.respawn_t <= 0:
                    self.reset()


class Spinner:
    def __init__(self, x, y, r, dx=0, dy=0, speed=0.0):
        self.bx, self.by = x, y
        self.x, self.y, self.r = x, y, r
        self.dx_max, self.dy_max = dx, dy
        self.speed = speed
        self.phase = 0.0
        self.angle = 0.0

    def update(self, dt):
        self.angle += 5.5 * dt
        if self.speed > 0:
            self.phase += self.speed * dt
            off = (math.sin(self.phase) + 1.0) * 0.5
            self.x = self.bx + self.dx_max * off
            self.y = self.by + self.dy_max * off


def build_level(idx):
    if idx == 0:
        return {
            "theme": THEMES[0],
            "spawn": (80, 440),
            "dash": False,
            "storm_speed": 0,
            "goal": (2860, 326, 48, 80),
            "death_y": 880,
            "platforms": [
                Platform(0, 540, 480, 140),
                Platform(570, 500, 260, 44),
                Platform(910, 460, 380, 44),
                Platform(990, 390, 180, 32),
                Platform(1360, 480, 200, 40, kind="moving", dx=180, speed=1.8),
                Platform(1820, 460, 240, 140),
                Platform(2140, 220, 44, 280),
                Platform(2280, 160, 44, 280),
                Platform(2400, 400, 260, 44),
                Platform(2740, 406, 240, 120),
            ],
            "spikes": [(630, 480, 80, 20), (1870, 440, 80, 20), (2490, 380, 80, 20)],
            "spinners": [],
            "checkpoints": [[1200, 460, False], [2010, 460, False]],
        }
    elif idx == 1:
        return {
            "theme": THEMES[1],
            "spawn": (80, 460),
            "dash": False,
            "storm_speed": 0,
            "goal": (3060, 206, 48, 80),
            "death_y": 880,
            "platforms": [
                Platform(0, 540, 380, 140),
                Platform(460, 535, 110, 28, kind="bounce"),
                Platform(660, 300, 220, 34, kind="crumble"),
                Platform(960, 300, 220, 34, kind="crumble"),
                Platform(1260, 320, 260, 44),
                Platform(1620, 455, 110, 28, kind="bounce"),
                Platform(1860, 180, 44, 260),
                Platform(2000, 120, 44, 260),
                Platform(2140, 340, 320, 44),
                Platform(2560, 320, 140, 32, kind="moving", dy=-140, speed=2.1),
                Platform(2800, 286, 360, 120),
            ],
            "spikes": [(1320, 300, 80, 20), (2240, 320, 100, 20)],
            "spinners": [
                Spinner(820, 270, 26, dy=110, speed=2.6),
                Spinner(1540, 320, 28, dy=-120, speed=2.9),
                Spinner(2340, 220, 28, dx=120, speed=2.4),
            ],
            "checkpoints": [[1290, 320, False], [2170, 340, False]],
        }
    else:
        return {
            "theme": THEMES[2],
            "spawn": (120, 420),
            "dash": True,
            "storm_speed": 170,
            "goal": (3360, 276, 48, 80),
            "death_y": 880,
            "platforms": [
                Platform(0, 500, 420, 140),
                Platform(660, 500, 240, 44),
                Platform(980, 430, 160, 32),
                Platform(960, 500, 280, 44),
                Platform(1360, 495, 110, 28, kind="bounce"),
                Platform(1580, 240, 220, 34, kind="crumble"),
                Platform(2040, 240, 260, 44),
                Platform(2400, 160, 44, 260),
                Platform(2560, 100, 44, 260),
                Platform(2720, 360, 260, 44),
                Platform(3220, 356, 260, 120),
            ],
            "spikes": [(740, 480, 60, 20), (2140, 220, 60, 20)],
            "spinners": [
                Spinner(1910, 220, 28, dy=90, speed=3.0),
                Spinner(2860, 260, 28, dy=-100, speed=3.2),
            ],
            "checkpoints": [[1200, 500, False], [2240, 240, False]],
        }


def overlap(ax, ay, aw, ah, bx, by, bw, bh):
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by


class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("Kâşif Parkur")
        self.root.resizable(False, False)
        self.cv = tk.Canvas(root, width=W, height=H, bg="#7ec8e3", highlightthickness=0)
        self.cv.pack()

        self.keys = set()
        self.root.bind("<KeyPress>", self.on_key_down)
        self.root.bind("<KeyRelease>", self.on_key_up)

        self.state = "menu"
        self.level_idx = 0
        self.level = None
        self.particles = []
        self.clouds = [(i * 260 + random.randint(0, 80), random.randint(55, 190), random.randint(70, 120)) for i in range(6)]
        self.stars = [(random.randint(0, W), random.randint(0, 300), random.choice([1, 2])) for _ in range(50)]

        self.cam_x = self.cam_y = 0.0
        self.shake = 0.0
        self.time = 0.0
        self.deaths = 0
        self.storm_x = -220.0
        self.respawn_t = 0.0

        self.px = self.py = 0.0
        self.pw, self.ph = 26, 48
        self.vx = self.vy = 0.0
        self.facing = 1
        self.on_ground = False
        self.on_wall = 0
        self.sliding = False
        self.jumps_left = 2
        self.coyote_t = 0.0
        self.jump_buf = 0.0
        self.dash_t = 0.0
        self.dash_cd = 0.0
        self.anim_t = 0.0
        self.dead = False
        self.spawn_x = self.spawn_y = 0

        self.loop()

    def load_level(self, idx):
        self.level_idx = idx
        self.level = build_level(idx)
        self.spawn_x, self.spawn_y = self.level["spawn"]
        self.respawn()
        self.particles.clear()
        self.time = 0.0
        self.deaths = 0
        self.storm_x = -220.0
        self.cam_x = self.spawn_x - W * 0.3
        self.cam_y = self.spawn_y - H * 0.5
        self.state = "playing"

    def respawn(self):
        self.px, self.py = float(self.spawn_x), float(self.spawn_y)
        self.ph = 48
        self.vx = self.vy = 0.0
        self.on_ground = False
        self.on_wall = 0
        self.sliding = False
        self.jumps_left = 2
        self.coyote_t = self.jump_buf = 0.0
        self.dash_t = self.dash_cd = 0.0
        self.dead = False

    def kill(self):
        if self.dead:
            return
        self.dead = True
        self.deaths += 1
        self.respawn_t = 0.5
        self.shake = 10.0
        for _ in range(20):
            a = random.uniform(0, math.tau)
            s = random.uniform(100, 380)
            c = random.choice(["#ffffff", "#e63946", "#ffd166"])
            self.particles.append([self.px + 13, self.py + 24, math.cos(a) * s, math.sin(a) * s, c, 0.45])

    def on_key_down(self, e):
        k = e.keysym.lower()
        self.keys.add(k)
        if self.state == "menu":
            if k in ("space", "return", "1"):
                self.load_level(0)
            elif k == "2":
                self.load_level(1)
            elif k == "3":
                self.load_level(2)
        elif self.state == "playing":
            if k in ("w", "up", "space"):
                self.jump_buf = 0.13
            elif k in ("shift_l", "shift_r"):
                if self.level["dash"] and self.dash_cd <= 0 and self.dash_t <= 0:
                    self.dash_t = 0.17
                    self.dash_cd = 1.0
                    self.vx = self.facing * 800.0
                    self.vy = 0.0
                    for _ in range(8):
                        self.particles.append([self.px + 13, self.py + 24, -self.facing * random.uniform(60, 180), random.uniform(-60, 60), "#e0f7ff", 0.25])
            elif k == "r":
                self.load_level(self.level_idx)
            elif k == "escape":
                self.state = "menu"
        elif self.state == "win":
            if k in ("space", "return"):
                if self.level_idx < 2:
                    self.load_level(self.level_idx + 1)
                else:
                    self.state = "menu"
            elif k == "r":
                self.load_level(self.level_idx)

    def on_key_up(self, e):
        self.keys.discard(e.keysym.lower())

    def update(self, dt):
        self.time += dt
        if self.shake > 0:
            self.shake = max(0.0, self.shake - 30 * dt)

        for p in self.level["platforms"]:
            p.update(dt)
        for s in self.level["spinners"]:
            s.update(dt)
        for pt in self.particles[:]:
            pt[0] += pt[2] * dt
            pt[1] += pt[3] * dt
            pt[3] += 600 * dt
            pt[5] -= dt
            if pt[5] <= 0:
                self.particles.remove(pt)

        if self.dead:
            self.respawn_t -= dt
            if self.respawn_t <= 0:
                self.respawn()
                self.storm_x = min(self.storm_x, self.spawn_x - 320)
            return

        move = 0
        if "a" in self.keys or "left" in self.keys:
            move -= 1
        if "d" in self.keys or "right" in self.keys:
            move += 1
        if move != 0 and self.dash_t <= 0:
            self.facing = move

        wants_slide = "s" in self.keys or "down" in self.keys
        if self.coyote_t > 0:
            self.coyote_t -= dt
        if self.jump_buf > 0:
            self.jump_buf -= dt
        if self.dash_cd > 0:
            self.dash_cd = max(0.0, self.dash_cd - dt)

        if wants_slide and self.on_ground and self.dash_t <= 0:
            if not self.sliding:
                self.sliding = True
                self.py += 22
                self.ph = 26
                if abs(self.vx) > 80:
                    self.vx = self.facing * max(abs(self.vx), 440.0)
        elif self.sliding and not wants_slide:
            blocked = any(
                not p.broken and overlap(self.px, self.py - 22, self.pw, 48, p.x, p.y, p.w, p.h)
                for p in self.level["platforms"]
            )
            if not blocked:
                self.sliding = False
                self.py -= 22
                self.ph = 48

        if self.dash_t > 0:
            self.dash_t -= dt
            self.vy = 0.0
        else:
            target = move * (340.0 if not self.sliding else 220.0)
            accel = 2800.0 if self.on_ground else 2100.0
            if self.sliding:
                accel = 520.0
            if self.vx < target:
                self.vx = min(target, self.vx + accel * dt)
            elif self.vx > target:
                self.vx = max(target, self.vx - accel * dt)
            self.vy = min(960.0, self.vy + 1650.0 * dt)
            if self.on_wall != 0 and self.vy > 190.0:
                self.vy = 190.0

        if self.jump_buf > 0:
            if self.coyote_t > 0:
                self.vy = -590.0
                self.on_ground = False
                self.coyote_t = 0.0
                self.jumps_left = 1
                self.jump_buf = 0.0
            elif self.on_wall != 0:
                self.vx = -self.on_wall * 450.0
                self.vy = -560.0
                self.facing = -self.on_wall
                self.on_wall = 0
                self.jumps_left = 1
                self.jump_buf = 0.0
            elif self.jumps_left > 0:
                self.vy = -540.0
                self.jumps_left -= 1
                self.jump_buf = 0.0

        self.px += self.vx * dt
        self.on_wall = 0
        for p in self.level["platforms"]:
            if not p.broken and overlap(self.px, self.py, self.pw, self.ph, p.x, p.y, p.w, p.h):
                if self.vx > 0:
                    self.px = p.x - self.pw
                    self.on_wall = 1
                elif self.vx < 0:
                    self.px = p.x + p.w
                    self.on_wall = -1
                self.vx = 0.0

        self.py += self.vy * dt
        self.on_ground = False
        for p in self.level["platforms"]:
            if not p.broken and overlap(self.px, self.py, self.pw, self.ph, p.x, p.y, p.w, p.h):
                if self.vy > 0:
                    self.py = p.y - self.ph
                    if p.kind == "bounce":
                        self.vy = -850.0
                        self.jumps_left = 1
                    else:
                        self.vy = 0.0
                        self.on_ground = True
                        self.coyote_t = 0.12
                        self.jumps_left = 2
                        self.px += p.vx
                        if p.kind == "crumble":
                            p.triggered = True
                elif self.vy < 0:
                    self.py = p.y + p.h
                    self.vy = 0.0

        self.anim_t += dt * (abs(self.vx) / 300.0 + 0.5) * 8.0

        if self.level["storm_speed"] > 0:
            self.storm_x += self.level["storm_speed"] * dt
            if self.px < self.storm_x:
                self.kill()
        if self.py > self.level["death_y"]:
            self.kill()
        for sx, sy, sw, sh in self.level["spikes"]:
            if overlap(self.px, self.py, self.pw, self.ph, sx + 4, sy + 4, sw - 8, sh - 4):
                self.kill()
        for s in self.level["spinners"]:
            cx = max(self.px, min(s.x, self.px + self.pw))
            cy = max(self.py, min(s.y, self.py + self.ph))
            if math.hypot(s.x - cx, s.y - cy) < s.r - 4:
                self.kill()

        for cp in self.level["checkpoints"]:
            if not cp[2] and overlap(self.px, self.py, self.pw, self.ph, cp[0] - 14, cp[1] - 58, 28, 58):
                cp[2] = True
                self.spawn_x, self.spawn_y = cp[0] - 10, cp[1] - 52

        gx, gy, gw, gh = self.level["goal"]
        if overlap(self.px, self.py, self.pw, self.ph, gx, gy, gw, gh):
            self.state = "win"

        self.cam_x += (self.px - W * 0.35 + self.facing * 50 - self.cam_x) * min(1.0, dt * 7.5)
        self.cam_y += (self.py - H * 0.52 - self.cam_y) * min(1.0, dt * 6.0)

    def draw_background(self, th):
        self.cv.create_rectangle(0, 0, W, H, fill=th["sky"], outline="")
        self.cv.create_rectangle(0, H * 0.58, W, H, fill=th["horizon"], outline="")

        if self.level_idx == 2 and self.state != "menu":
            for sx, sy, sr in self.stars:
                self.cv.create_oval(sx, sy, sx + sr * 2, sy + sr * 2, fill="#ffffff", outline="")

        self.cv.create_oval(W - 220, 70, W - 110, 180, fill=th["sun"], outline="")

        for clx, cly, clw in self.clouds:
            x = (clx - self.cam_x * 0.15) % (W + 240) - 120
            self.cv.create_oval(x, cly, x + clw, cly + 42, fill=th["cloud"], outline="")
            self.cv.create_oval(x + 20, cly - 18, x + clw - 18, cly + 28, fill=th["cloud"], outline="")

        for i in range(6):
            hx = (i * 340 - self.cam_x * 0.2) % (W + 340) - 170
            self.cv.create_polygon(hx - 140, H, hx + 80, 360, hx + 300, H, fill=th["hill1"], outline="")
        for i in range(6):
            hx = (i * 300 - self.cam_x * 0.35) % (W + 300) - 150
            self.cv.create_polygon(hx - 120, H, hx + 90, 440, hx + 300, H, fill=th["hill2"], outline="")

    def draw_player(self, cx, cy):
        px = self.px - cx
        py = self.py - cy
        mid = px + self.pw / 2
        f = self.facing

        cape_wave = math.sin(self.anim_t * 1.4) * 5
        cape_pts = [
            mid - f * 4, py + 22,
            mid - f * (22 + abs(self.vx) * 0.02), py + 32 + cape_wave,
            mid - f * 16, py + 42 + cape_wave * 0.5,
            mid, py + 34,
        ]
        self.cv.create_polygon(cape_pts, fill="#e63946", outline="#9e1f2a", width=1)

        if self.sliding:
            self.cv.create_rectangle(px, py + 8, px + self.pw, py + self.ph - 2, fill="#2b4c7e", outline="#1b3052", width=2)
            self.cv.create_oval(mid - f * 6 - 10, py - 4, mid - f * 6 + 10, py + 16, fill="#f5cba7", outline="#c99a74", width=2)
            self.cv.create_oval(mid - f * 6 + f * 2, py + 2, mid - f * 6 + f * 6, py + 6, fill="#222", outline="")
            return

        swing = math.sin(self.anim_t) * 8 if (self.on_ground and abs(self.vx) > 25) else (6 * f if not self.on_ground else 0)
        self.cv.create_line(mid - 4, py + 34, mid - 4 + swing, py + 47, fill="#263859", width=6, capstyle="round")
        self.cv.create_line(mid + 4, py + 34, mid + 4 - swing, py + 47, fill="#1d2d44", width=6, capstyle="round")

        self.cv.create_rectangle(px + 3, py + 18, px + self.pw - 3, py + 36, fill="#2b4c7e", outline="#1b3052", width=2)
        self.cv.create_line(px + 3, py + 32, px + self.pw - 3, py + 32, fill="#ffd166", width=3)

        self.cv.create_oval(mid - 11, py - 2, mid + 11, py + 20, fill="#f5cba7", outline="#c99a74", width=2)
        self.cv.create_arc(mid - 12, py - 5, mid + 12, py + 14, start=0, extent=180, fill="#5c3a21", outline="#3b2313", width=2)
        eye_x = mid + f * 4
        self.cv.create_oval(eye_x - 2, py + 6, eye_x + 2, py + 10, fill="#111111", outline="")

    def draw(self):
        self.cv.delete("all")
        th = THEMES[0] if self.state == "menu" else self.level["theme"]
        self.draw_background(th)

        if self.state == "menu":
            self.cv.create_rectangle(170, 90, W - 170, 590, fill="#1f2f24", outline="#ffd166", width=4)
            self.cv.create_text(W // 2, 150, text="KÂŞİF PARKUR", fill="#ffd166", font=("Segoe UI", 42, "bold"))
            self.cv.create_text(W // 2, 215, text="[1] Zümrüt Vadi    [2] Kızıl Kanyon    [3] Gece Zirvesi", fill="#ffffff", font=("Segoe UI", 17, "bold"))

            self.cv.create_rectangle(240, 260, W - 240, 490, fill="#152119", outline="#4ea86d", width=2)
            self.cv.create_text(W // 2, 286, text="KONTROLLER", fill="#ffd166", font=("Segoe UI", 14, "bold"))

            controls = [
                ("A / D  veya  ← / →", "Sağa / Sola Koş"),
                ("W / SPACE / ↑", "Zıpla, Çift Zıpla, Duvardan Sek"),
                ("S  veya  ↓", "Eğil / Kay (Slide)"),
                ("SHIFT", "Rüzgâr Atılması / Air Dash (Seviye 3)"),
                ("R", "Seviyeyi Hızlıca Baştan Başlat"),
                ("ESC", "Ana Menüye Dön"),
            ]
            for i, (key_txt, desc_txt) in enumerate(controls):
                y = 322 + i * 28
                self.cv.create_rectangle(280, y - 11, 490, y + 11, fill="#2b3f32", outline="#ffd166", width=1)
                self.cv.create_text(385, y, text=key_txt, fill="#ffd166", font=("Consolas", 11, "bold"))
                self.cv.create_text(520, y, anchor="w", text=desc_txt, fill="#e8f5e9", font=("Segoe UI", 12))

            self.cv.create_text(W // 2, 540, text="Başlamak için SPACE veya 1 / 2 / 3 tuşlarına bas", fill="#7ae582", font=("Segoe UI", 15, "bold"))
            return

        cx = self.cam_x + random.uniform(-self.shake, self.shake)
        cy = self.cam_y + random.uniform(-self.shake, self.shake)

        for p in self.level["platforms"]:
            if p.broken:
                continue
            sx = random.randint(-3, 3) if (p.kind == "crumble" and p.triggered) else 0
            x0, y0, x1, y1 = p.x - cx + sx, p.y - cy, p.x + p.w - cx + sx, p.y + p.h - cy
            if p.kind == "bounce":
                self.cv.create_rectangle(x0, y0 + 10, x1, y1, fill="#e8dcc8", outline="#b8a990", width=2)
                self.cv.create_arc(x0 - 8, y0 - 10, x1 + 8, y0 + 26, start=0, extent=180, fill=th["bounce"], outline="#222", width=2)
            elif p.kind == "crumble":
                self.cv.create_rectangle(x0, y0, x1, y1, fill=th["crumble"], outline=th["plat_outline"], width=2)
            else:
                self.cv.create_rectangle(x0, y0, x1, y1, fill=th["plat_body"], outline=th["plat_outline"], width=2)
                self.cv.create_rectangle(x0, y0, x1, min(y0 + 12, y1), fill=th["plat_top"], outline="")

        for sx, sy, sw, sh in self.level["spikes"]:
            n = max(1, sw // 20)
            step = sw / n
            for i in range(n):
                x0 = sx + i * step - cx
                self.cv.create_polygon(x0, sy + sh - cy, x0 + step / 2, sy - cy, x0 + step, sy + sh - cy, fill=th["hazard"], outline="#222", width=1)

        for s in self.level["spinners"]:
            pts = []
            for i in range(16):
                r = s.r if i % 2 == 0 else s.r * 0.68
                a = s.angle + i * math.pi / 8
                pts.extend([s.x - cx + math.cos(a) * r, s.y - cy + math.sin(a) * r])
            self.cv.create_polygon(pts, fill=th["hazard"], outline="#222", width=1)
            self.cv.create_oval(s.x - cx - 8, s.y - cy - 8, s.x - cx + 8, s.y - cy + 8, fill="#ffd166", outline="#222", width=2)

        for cpx, cpy, active in self.level["checkpoints"]:
            col = "#57c25b" if active else "#d9dde3"
            self.cv.create_line(cpx - cx, cpy - cy, cpx - cx, cpy - 56 - cy, fill="#5c3a21", width=4)
            self.cv.create_polygon(cpx - cx, cpy - 56 - cy, cpx + 26 - cx, cpy - 44 - cy, cpx - cx, cpy - 32 - cy, fill=col, outline="#222")

        gx, gy, gw, gh = self.level["goal"]
        self.cv.create_rectangle(gx - cx, gy - cy, gx + gw - cx, gy + gh - cy, fill="#ffd166", outline="#8c621c", width=4)
        self.cv.create_arc(gx - cx + 6, gy - cy + 8, gx + gw - cx - 6, gy + gh - cy + 20, start=0, extent=180, fill="#fff6cc", outline="")

        if self.level["storm_speed"] > 0:
            lx = self.storm_x - cx
            if lx > -20:
                self.cv.create_rectangle(0, 0, lx, H, fill="#22314a", outline="#7bdff2", width=3)

        if not self.dead:
            self.draw_player(cx, cy)

        for pt in self.particles:
            self.cv.create_oval(pt[0] - cx - 3, pt[1] - cy - 3, pt[0] - cx + 3, pt[1] - cy + 3, fill=pt[4], outline="")

        self.cv.create_rectangle(14, 10, 340, 44, fill=th["ui_bg"], outline=th["accent"], width=2)
        self.cv.create_text(28, 27, anchor="w", text=f"{th['name']}  |  {self.time:05.2f}s", fill="#ffffff", font=("Segoe UI", 12, "bold"))

        self.cv.create_rectangle(W - 310, 10, W - 14, 44, fill=th["ui_bg"], outline=th["accent"], width=2)
        self.cv.create_text(W - 28, 27, anchor="e", text=f"Düşme: {self.deaths}  |  R: Baştan  |  ESC: Menü", fill="#ffffff", font=("Segoe UI", 11))

        if self.level["dash"]:
            ratio = 1.0 - self.dash_cd
            bx, by, bw = W // 2 - 90, H - 34, 180
            self.cv.create_rectangle(bx, by, bx + bw, by + 12, fill="#1f2937", outline="#ffffff")
            self.cv.create_rectangle(bx, by, bx + int(bw * ratio), by + 12, fill="#4cc9f0" if ratio >= 1.0 else "#94a3b8", outline="")
            self.cv.create_text(W // 2, H - 48, text="RÜZGÂR ATILMASI [SHIFT]", fill="#ffffff", font=("Segoe UI", 10, "bold"))

        if self.state == "win":
            score = self.deaths * 4.0 + self.time * 0.4
            grade = "S" if score <= 12 else ("A" if score <= 22 else ("B" if score <= 34 else "C"))
            self.cv.create_rectangle(260, 180, W - 260, 480, fill=th["ui_bg"], outline="#ffd166", width=4)
            self.cv.create_text(W // 2, 260, text=f"SEVİYE TAMAMLANDI!  [{grade}]", fill="#ffd166", font=("Segoe UI", 28, "bold"))
            self.cv.create_text(W // 2, 335, text=f"Süre: {self.time:.2f}s   |   Düşme: {self.deaths}", fill="#ffffff", font=("Segoe UI", 18))
            self.cv.create_text(W // 2, 405, text="SPACE: Sonraki Seviye / Menü   |   R: Tekrar Oyna", fill="#c9f0ff", font=("Segoe UI", 13))

    def loop(self):
        if self.state == "playing":
            self.update(FPS_MS / 1000.0)
        self.draw()
        self.root.after(FPS_MS, self.loop)


if __name__ == "__main__":
    root = tk.Tk()
    Game(root)
    root.mainloop()