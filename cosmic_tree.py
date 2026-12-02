import colorsys
import math
import random
import time
import turtle

# Bildschirm-Setup exakt wie im ersten Bild
screen = turtle.Screen()
screen.setup(width=1000, height=850)
screen.bgcolor("#03020c")
screen.title("Cosmic Tree")
screen.colormode(1.0)
screen.tracer(0)  # Manuelles Update für exakte 4s Animationszeit

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)


def get_hsv(h, s=0.85, v=1.0):
  return colorsys.hsv_to_rgb(h % 1.0, s, v)


# Gesamtdauer der Animation (in Sekunden)
TOTAL_DURATION = 4.0
# Wir teilen die Animation in ca. 120 flüssige Einzelbilder (Frames) auf
TOTAL_FRAMES = 120
FRAME_DELAY = TOTAL_DURATION / TOTAL_FRAMES

# --- 1. Sterne vorbereiten ---
random.seed(42)
num_stars = 200
star_hues = [0.55, 0.60, 0.85, 0.12]
stars = []
for _ in range(num_stars):
  sx = random.randint(-480, 480)
  sy = random.randint(-400, 400)
  size = random.uniform(1.5, 3.5)
  hue = random.choice(star_hues)
  sat = random.uniform(0.1, 0.5)
  stars.append((sx, sy, size, get_hsv(hue, sat, 1.0)))

# --- 2. Konzentrische Ringe am Boden vorbereiten ---
rings = []
for i in range(1, 6):
  rx = i * 75
  ry = i * 24
  hue = 0.08 + i * 0.12
  rings.append((rx, ry, get_hsv(hue, 0.7, 0.6)))

# --- 3. Wurzeln rekursiv vorbereiten ---
root_segments = []


def build_roots(x, y, angle, length, depth, width):
  if depth == 0:
    return
  rad = math.radians(angle)
  nx = x + length * math.cos(rad)
  ny = y + length * math.sin(rad)
  hue = 0.08 + (5 - depth) * 0.015
  color = get_hsv(hue, 0.9, max(0.3, depth / 5.0))
  root_segments.append((x, y, nx, ny, width, color))

  build_roots(
      nx,
      ny,
      angle - random.uniform(12, 28),
      length * 0.78,
      depth - 1,
      width * 0.7,
  )
  build_roots(
      nx,
      ny,
      angle + random.uniform(12, 28),
      length * 0.78,
      depth - 1,
      width * 0.7,
  )


# Start der Wurzeln bei (0, -180)
for start_angle in [-155, -130, -105, -75, -50, -25]:
  build_roots(0, -180, start_angle, 38, 4, 3.5)

# --- 4. Baum & Blüten rekursiv vorbereiten ---
tree_segments = []
blossoms = []


def build_tree(x, y, angle, length, depth, max_depth, width):
  if depth == 0:
    # Blüte am Astende erzeugen
    hue = random.choice([
        random.uniform(0.52, 0.60),  # Hellblau / Cyan
        random.uniform(0.88, 0.98),  # Rosa / Magenta
        random.uniform(0.0, 0.04),  # Warmes Pink/Rot
    ])
    blossoms.append((x, y, get_hsv(hue, 0.65, 1.0)))
    return

  rad = math.radians(angle)
  nx = x + length * math.cos(rad)
  ny = y + length * math.sin(rad)

  # Farbverlauf von Orange (Stamm) über Gelb zu Grün/Türkis (Äste)
  progress = (max_depth - depth) / max_depth
  hue = 0.07 + progress * 0.35
  color = get_hsv(hue, 0.9, 0.95)
  tree_segments.append((x, y, nx, ny, width, color))

  spread = 26 - (max_depth - depth) * 1.8
  build_tree(
      nx, ny, angle + spread, length * 0.77, depth - 1, max_depth, width * 0.72
  )
  build_tree(
      nx, ny, angle - spread, length * 0.77, depth - 1, max_depth, width * 0.72
  )


# Stamm startet bei (0, -180) nach oben (90 Grad)
build_tree(0, -180, 90, 115, 7, 7, 11)


# --- Zeichen-Hilfsfunktionen ---
def draw_line(turtle_obj, x1, y1, x2, y2, width, color):
  turtle_obj.penup()
  turtle_obj.goto(x1, y1)
  turtle_obj.pensize(max(1, width))
  turtle_obj.pencolor(color)
  turtle_obj.pendown()
  turtle_obj.goto(x2, y2)


def draw_blossom(turtle_obj, x, y, color):
  turtle_obj.penup()
  turtle_obj.pencolor(color)
  turtle_obj.pensize(1.5)
  for i in range(5):
    angle = math.radians(i * 72 + random.randint(-10, 10))
    px = x + 6 * math.cos(angle)
    py = y + 6 * math.sin(angle)
    turtle_obj.goto(x, y)
    turtle_obj.pendown()
    turtle_obj.goto(px, py)
    turtle_obj.dot(3.5, color)
    turtle_obj.penup()
  turtle_obj.goto(x, y)
  turtle_obj.dot(3, (1.0, 1.0, 1.0))


# --- 1 SEKUNDE WARTEZEIT VOR START ---
screen.update()  # Zeigt das leere dunkle Fenster sofort an
time.sleep(1.0)  # Wartet 1 Sekunde, bevor die 4s-Animation beginnt

# --- Haupt-Animationsschleife (exakt 4 Sekunden) ---
start_time = time.time()

# Phase 1: Sterne & Bodenringe (0.0s bis 0.8s)
phase1_frames = int(TOTAL_FRAMES * 0.2)
for f in range(phase1_frames):
  s_start = int(f * len(stars) / phase1_frames)
  s_end = int((f + 1) * len(stars) / phase1_frames)
  for sx, sy, size, col in stars[s_start:s_end]:
    pen.penup()
    pen.goto(sx, sy)
    pen.dot(size, col)

  if f < len(rings):
    rx, ry, col = rings[f]
    pen.penup()
    pen.pencolor(col)
    pen.pensize(1.2)
    for deg in range(0, 365, 5):
      rad = math.radians(deg)
      px = rx * math.cos(rad)
      py = -180 + ry * math.sin(rad)
      if deg == 0:
        pen.goto(px, py)
        pen.pendown()
      else:
        pen.goto(px, py)

  screen.update()
  target_time = start_time + (f + 1) * FRAME_DELAY
  if target_time > time.time():
    time.sleep(target_time - time.time())

# Phase 2: Wurzeln & Baumstamm/Äste (0.8s bis 2.8s)
phase2_frames = int(TOTAL_FRAMES * 0.5)
for f in range(phase2_frames):
  r_start = int(f * len(root_segments) / phase2_frames)
  r_end = int((f + 1) * len(root_segments) / phase2_frames)
  for seg in root_segments[r_start:r_end]:
    draw_line(pen, *seg)

  t_start = int(f * len(tree_segments) / phase2_frames)
  t_end = int((f + 1) * len(tree_segments) / phase2_frames)
  for seg in tree_segments[t_start:t_end]:
    draw_line(t, *seg)

  screen.update()
  target_time = start_time + (phase1_frames + f + 1) * FRAME_DELAY
  if target_time > time.time():
    time.sleep(target_time - time.time())

# Phase 3: Blüten aufpoppen lassen (2.8s bis 4.0s)
phase3_frames = TOTAL_FRAMES - phase1_frames - phase2_frames
random.shuffle(blossoms)
for f in range(phase3_frames):
  b_start = int(f * len(blossoms) / phase3_frames)
  b_end = int((f + 1) * len(blossoms) / phase3_frames)
  for bx, by, col in blossoms[b_start:b_end]:
    draw_blossom(t, bx, by, col)

  screen.update()
  target_time = (
      start_time + (phase1_frames + phase2_frames + f + 1) * FRAME_DELAY
  )
  if target_time > time.time():
    time.sleep(target_time - time.time())

turtle.done()
