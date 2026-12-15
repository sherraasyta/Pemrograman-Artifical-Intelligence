import math
import random
import colorsys
import pygame

# ---------- Pengaturan ----------
LEBAR = TINGGI = 700
JUMLAH = 900          # kurangi (misal 600) kalau terasa berat
SKALA = 10.5
LATAR = (14, 5, 30)

pygame.init()
layar = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption("Galaksi Love - Python")
jam = pygame.time.Clock()
font = pygame.font.SysFont("arial", 22, bold=True)

# lapisan transparan untuk efek jejak (trail)
pudar = pygame.Surface((LEBAR, TINGGI))
pudar.set_alpha(60)
pudar.fill(LATAR)
layar.fill(LATAR)


def titik_love(t):
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t) - 5 * math.cos(2 * t)
         - 2 * math.cos(3 * t) - math.cos(4 * t))
    return x, y


# ---------- Membuat partikel ----------
partikel = []
for _ in range(JUMLAH):
    t = random.uniform(0, 2 * math.pi)
    s = random.uniform(0.92, 1.0) if random.random() < 0.45 else math.sqrt(random.random())
    x, y = titik_love(t)
    hy = -y * s
    hz = random.uniform(-1, 1) * 7 * math.sqrt(max(0, 1 - s * s))
    hue = (335 - (hy + 12) / 29 * 145) / 360          # merah muda -> ungu -> biru
    r, g, b = colorsys.hsv_to_rgb(hue % 1, 0.65, 1)
    partikel.append({
        "hx": x * s, "hy": hy, "hz": hz,
        "x": random.uniform(0, LEBAR), "y": random.uniform(0, TINGGI),
        "vx": 0.0, "vy": 0.0,
        "ukuran": random.choice([1, 1, 2, 2, 3]),
        "warna": (int(r * 255), int(g * 255), int(b * 255)),
    })

love_mini = []  # [x, y, vx, vy, umur]


def ledakan(cx, cy):
    for p in partikel:
        dx, dy = p["x"] - cx, p["y"] - cy
        d = math.hypot(dx, dy) + 1
        if d < 340:
            gaya = (1 - d / 340) * 26
            p["vx"] += dx / d * gaya + random.uniform(-2, 2)
            p["vy"] += dy / d * gaya + random.uniform(-2, 2)
    for _ in range(16):
        love_mini.append([cx, cy, random.uniform(-3, 3), random.uniform(-5, -1), 1.0])


def gambar_love_mini(x, y, skala, warna):
    pts = []
    for derajat in range(0, 360, 15):
        px, py = titik_love(math.radians(derajat))
        pts.append((x + px * skala, y - py * skala))
    pygame.draw.polygon(layar, warna, pts)


frame = 0
jalan = True
while jalan:
    frame += 1
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            jalan = False
        elif e.type == pygame.MOUSEBUTTONDOWN:
            ledakan(*e.pos)

    layar.blit(pudar, (0, 0))
    mx, my = pygame.mouse.get_pos()

    sudut = frame * 0.012
    ca, sa = math.cos(sudut), math.sin(sudut)
    denyut = 1 + abs(math.sin(frame * 0.045)) ** 14 * 0.14

    for p in partikel:
        # putar di sumbu Y, lalu proyeksi perspektif
        x3 = p["hx"] * ca + p["hz"] * sa
        z3 = -p["hx"] * sa + p["hz"] * ca
        k = 520 / (520 + z3 * SKALA)
        tx = 350 + x3 * SKALA * denyut * k
        ty = 345 + p["hy"] * SKALA * denyut * k

        # tarikan ke posisi love
        p["vx"] += (tx - p["x"]) * 0.05
        p["vy"] += (ty - p["y"]) * 0.05

        # ditolak oleh kursor
        dx, dy = p["x"] - mx, p["y"] - my
        d2 = dx * dx + dy * dy
        if d2 < 12000:
            d = math.sqrt(d2) + 1
            q = (1 - d2 / 12000) * 6
            p["vx"] += dx / d * q
            p["vy"] += dy / d * q

        p["vx"] *= 0.86
        p["vy"] *= 0.86
        p["x"] += p["vx"]
        p["y"] += p["vy"]

        # makin dekat ke penonton, makin terang
        terang = max(0.55, min(1.0, 0.55 + (k - 0.85) * 2))
        w = tuple(int(c * terang) for c in p["warna"])
        pygame.draw.circle(layar, w, (int(p["x"]), int(p["y"])), max(1, int(p["ukuran"] * k)))

    # love mini hasil ledakan
    for m in love_mini[:]:
        m[0] += m[2]
        m[1] += m[3]
        m[3] += 0.05
        m[4] -= 0.012
        if m[4] <= 0:
            love_mini.remove(m)
            continue
        warna = (int(255 * m[4]), int(150 * m[4]), int(200 * m[4]))
        gambar_love_mini(m[0], m[1], 0.7, warna)

    teks = font.render("Galaksi Love", True, (255, 158, 210))
    layar.blit(teks, teks.get_rect(center=(LEBAR // 2, TINGGI - 30)))

    pygame.display.flip()
    jam.tick(60)

pygame.quit()