import json
import math
import random
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
GLOW = "#FFD27A"
CYAN = "#9BF6FF"
LIME = "#C8FF4D"
PINK = "#FF9EC4"
CREAM = "#FFF4DC"
HAIR = "#E6E3EE"
random.seed(60)

# --- props -----------------------------------------------------------------
# gray hair, drawn in head-local space (head circle r=32 at 0,0); attach to "<id>.head"
GRAY = (f"<path d='M-31 -6 Q-42 -24 -27 -33 Q-22 -48 -6 -42 Q2 -52 13 -42 Q28 -48 30 -32 Q44 -24 31 -6 "
        f"Q26 -26 0 -30 Q-26 -26 -31 -6 Z' fill='{HAIR}' stroke='{INK}' stroke-width='3'/>")
CANE = (f"<g stroke='{INK}' stroke-linecap='round' fill='none'><path d='M0 -6 L0 74' stroke-width='9'/>"
        f"<path d='M0 -6 L0 74' stroke='#B07A4A' stroke-width='5'/>"
        f"<path d='M0 -6 Q0 -20 13 -20 Q24 -20 24 -9' stroke-width='9'/><path d='M0 -6 Q0 -20 13 -20 Q24 -20 24 -9' stroke='#B07A4A' stroke-width='5'/></g>")


def bundle(old=True):
    hair = (f"<path d='M-44 -16 Q-50 -34 -36 -38 Q-30 -48 -18 -40 Q-8 -46 -6 -32 Q2 -26 -6 -14 Q-20 -30 -44 -16 Z' fill='{HAIR}' stroke='{INK}' stroke-width='3'/>"
            if old else "")
    face = ("<path d='M-34 -12 L-28 -12 M-20 -12 L-14 -12' stroke='#fff' stroke-width='3' stroke-linecap='round'/>"
            "<path d='M-31 -2 Q-24 2 -17 -2' stroke='#fff' stroke-width='2.5' fill='none'/>"
            "<path d='M-38 -20 L-32 -18 M-14 -18 L-9 -20 M-34 4 L-30 6' stroke='#9A95B0' stroke-width='2'/>") if old else (
            "<circle cx='-31' cy='-11' r='3.5' fill='#fff'/><circle cx='-17' cy='-11' r='3.5' fill='#fff'/>"
            "<path d='M-31 -1 Q-24 6 -17 -1' stroke='#fff' stroke-width='3' fill='none' stroke-linecap='round'/>")
    return (f"<g stroke-linejoin='round'><path d='M-40 4 Q-46 -26 -14 -28 L30 -22 Q52 -12 48 10 Q44 30 10 30 L-30 26 Q-44 22 -40 4 Z' fill='#BFE6FF' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-4 -24 Q8 0 -2 28' stroke='#8FC3E8' stroke-width='4' fill='none'/>"
            f"<circle cx='-24' cy='-8' r='22' fill='{INK}' stroke='#2A2733' stroke-width='3'/>{face}{hair}</g>")


OLD_BABY = bundle(True)
NEW_BABY = bundle(False)
TINY_CANE = (f"<g stroke-linecap='round' fill='none'><path d='M0 -2 L0 52' stroke='{INK}' stroke-width='7'/><path d='M0 -2 L0 52' stroke='#B07A4A' stroke-width='3.5'/>"
             f"<path d='M0 -2 Q0 -12 9 -12 Q16 -12 16 -5' stroke='{INK}' stroke-width='7'/><path d='M0 -2 Q0 -12 9 -12 Q16 -12 16 -5' stroke='#B07A4A' stroke-width='3.5'/></g>")
CRIB = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><rect x='150' y='590' width='240' height='120' rx='10' fill='#F4F1FF'/>"
        + "".join(f"<path d='M{x} 600 L{x} 700' stroke='#C9C3DC' stroke-width='6'/>" for x in range(175, 380, 26))
        + f"<rect x='150' y='700' width='240' height='14' fill='#E0D9F0'/><path d='M165 714 L165 810 M375 714 L375 810' stroke-width='10'/></g>")
HOSPITAL = (f"<rect x='40' y='360' width='130' height='90' rx='8' fill='#BFE6FF' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M420 380 L420 430 M395 405 L445 405' stroke='#FF6B6B' stroke-width='16'/>"
            f"<rect x='388' y='372' width='64' height='66' rx='8' fill='none' stroke='{INK}' stroke-width='5'/>")


def clock_objs(pfx, cx, cy, s=1.0, spin=-260):
    face = (f"<g stroke='{INK}'><circle r='130' fill='{CREAM}' stroke-width='10'/><circle r='112' fill='none' stroke='#E8D6B0' stroke-width='4'/>"
            + "".join(f"<path d='M{100*math.cos(a):.0f} {100*math.sin(a):.0f} L{116*math.cos(a):.0f} {116*math.sin(a):.0f}' stroke-width='{8 if i % 3 == 0 else 4}'/>"
                      for i, a in enumerate([k * math.pi / 6 for k in range(12)]))
            + "</g>")
    arrow = (f"<path d='M-150 -40 A158 158 0 0 1 40 -152' fill='none' stroke='{CYAN}' stroke-width='12' stroke-linecap='round'/>"
             f"<path d='M-170 -50 L-150 -10 L-128 -48 Z' fill='{CYAN}'/>")
    hand_m = f"<path d='M0 12 L0 -96' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
    hand_h = f"<path d='M0 10 L0 -62' stroke='#FF6B6B' stroke-width='14' stroke-linecap='round'/>"
    return [
        {"id": f"{pfx}ar", "x": cx, "y": cy, "scale": s, "svg": arrow, "anim": {"spin": -40}},
        {"id": f"{pfx}f", "x": cx, "y": cy, "scale": s, "svg": face, "anim": {"pulse": 0.02, "period": 1.0}},
        {"id": f"{pfx}m", "x": cx, "y": cy, "scale": s, "svg": hand_m, "anim": {"spin": spin}},
        {"id": f"{pfx}h", "x": cx, "y": cy, "scale": s, "svg": hand_h, "anim": {"spin": spin / 12}},
        {"id": f"{pfx}c", "x": cx, "y": cy, "scale": s, "svg": f"<circle r='12' fill='{INK}'/>"},
    ]


CAKE = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><rect x='-120' y='-20' width='240' height='110' rx='14' fill='{PINK}'/>"
        f"<path d='M-120 10 Q-100 30 -80 10 Q-60 30 -40 10 Q-20 30 0 10 Q20 30 40 10 Q60 30 80 10 Q100 30 120 10' fill='none' stroke='#fff' stroke-width='8'/>"
        f"<rect x='-150' y='88' width='300' height='18' rx='9' fill='#E9E4F2'/></g>")


def candle_num(n, col):
    return (f"<text x='0' y='0' text-anchor='middle' font-size='120' font-weight='900' fill='{col}' stroke='{INK}' stroke-width='6' paint-order='stroke' font-family='Inter'>{n}</text>"
            f"<path d='M-30 -100 Q-38 -120 -30 -134 Q-22 -120 -30 -100 Z M30 -100 Q22 -120 30 -134 Q38 -120 30 -100 Z' fill='{GLOW}' stroke='{INK}' stroke-width='3'/>")


SPINE_V = f"<rect x='-60' y='-26' width='120' height='52' rx='14' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
SPINE_D = f"<rect x='-52' y='-10' width='104' height='20' rx='10' fill='{PINK}' stroke='{INK}' stroke-width='5'/>"
DOOR = (f"<g stroke='{INK}' stroke-width='7'><rect x='250' y='300' width='190' height='520' fill='#8A5A3C'/>"
        f"<rect x='272' y='322' width='146' height='498' fill='#C98F5E'/><circle cx='400' cy='580' r='10' fill='{GLOW}'/></g>")
BOX = f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><rect x='-46' y='-36' width='92' height='72' fill='#C98F5E'/><path d='M-46 -10 L46 -10' stroke-width='4'/><path d='M-14 -36 L-14 -10 L14 -10 L14 -36' fill='#E8D6B0'/></g>"
DORM = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><rect x='300' y='650' width='210' height='60' rx='8' fill='#7FB3FF'/>"
        f"<rect x='300' y='620' width='60' height='34' rx='10' fill='#F4F1FF'/><path d='M310 710 L310 810 M500 710 L500 810' stroke-width='10'/>"
        f"<rect x='70' y='420' width='120' height='150' fill='#FFE9A8'/><text x='130' y='505' text-anchor='middle' font-size='30' font-weight='900' fill='{INK}' stroke='none'>DORM</text></g>")
SPEAKER = (f"<g stroke='{INK}' stroke-width='6'><rect x='-40' y='-60' width='80' height='120' rx='12' fill='#2A2733'/>"
           f"<circle cy='-22' r='16' fill='#4A4560'/><circle cy='26' r='26' fill='#4A4560'/><circle cy='26' r='10' fill='{INK}'/></g>")
WAVES = ''.join(f"<path d='M{r*0.6:.0f} {-r:.0f} Q{r*1.25:.0f} 0 {r*0.6:.0f} {r:.0f}' fill='none' stroke='#FF6B6B' stroke-width='8' stroke-linecap='round' opacity='{1-r/260:.2f}'/>" for r in (50, 100, 150, 200))
SHOPS = (f"<g stroke='{INK}' stroke-width='6'><rect x='30' y='560' width='200' height='200' fill='#2A2733'/><rect x='30' y='520' width='200' height='46' fill='{PINK}'/>"
         f"<text x='130' y='553' text-anchor='middle' font-size='26' font-weight='900' fill='{INK}' stroke='none'>SHOES</text>"
         f"<rect x='310' y='560' width='200' height='200' fill='#2A2733'/><rect x='310' y='520' width='200' height='46' fill='{CYAN}'/>"
         f"<text x='410' y='553' text-anchor='middle' font-size='26' font-weight='900' fill='{INK}' stroke='none'>GAMES</text></g>")
WALLET = (f"<g stroke='{INK}' stroke-width='8' stroke-linejoin='round'><rect x='-150' y='-40' width='300' height='190' rx='22' fill='#8A5A3C'/>"
          f"<path d='M-150 10 L150 10' stroke-width='5'/><rect x='60' y='40' width='110' height='60' rx='16' fill='#6E4630'/><circle cx='120' cy='70' r='10' fill='{GLOW}'/></g>")


def card(label, col):
    return (f"<g stroke='{INK}' stroke-width='6'><rect x='-120' y='-72' width='240' height='144' rx='16' fill='{col}'/>"
            f"<rect x='-96' y='-46' width='50' height='38' rx='6' fill='{GLOW}'/>"
            f"<text x='0' y='40' text-anchor='middle' font-size='24' font-weight='900' fill='{INK}' stroke='none' font-family='Inter'>{label}</text></g>")


SCHOOL = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><rect x='250' y='470' width='260' height='240' fill='#E46F5E'/>"
          f"<path d='M236 480 L380 390 L524 480 Z' fill='#B8483C'/><rect x='350' y='600' width='60' height='110' fill='#6E4630'/>"
          f"<rect x='280' y='520' width='50' height='46' fill='#BFE6FF'/><rect x='430' y='520' width='50' height='46' fill='#BFE6FF'/>"
          f"<path d='M380 390 L380 330' stroke-width='5'/><path d='M380 332 L420 344 L380 356 Z' fill='{LIME}'/></g>")
SEA = (f"<path d='M-20 640 Q60 625 140 640 Q220 655 300 640 Q380 625 560 640 L560 760 L-20 760 Z' fill='#4FA3D9' stroke='{INK}' stroke-width='5'/>"
       f"<path d='M-20 760 L560 760 L560 1000 L-20 1000 Z' fill='#F2D89A'/>")
CHAIR = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><path d='M150 820 L190 740 L250 740' fill='none' stroke-width='8'/>"
         f"<path d='M330 560 L330 820' stroke-width='7'/><path d='M220 590 Q330 500 440 590 Z' fill='#FF6B6B'/></g>")
BONE = (f"<g stroke='{INK}' stroke-width='4' fill='#F4F1FF'><path d='M-22 -4 L22 -4 L22 4 L-22 4 Z'/>"
        f"<circle cx='-24' cy='-7' r='8'/><circle cx='-24' cy='7' r='8'/><circle cx='24' cy='-7' r='8'/><circle cx='24' cy='7' r='8'/>"
        f"<path d='M-22 -2 L22 -2 L22 2 L-22 2 Z' stroke='none'/></g>")
PORCH = (f"<g stroke='{INK}' stroke-width='6'><rect x='-20' y='800' width='580' height='40' fill='#8A5A3C'/>"
         + "".join(f"<path d='M{x} 700 L{x} 800' stroke-width='8'/>" for x in range(20, 540, 60))
         + "<path d='M-20 700 L560 700' stroke-width='10'/></g>")


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mia(x, y, scale, **kw):
    a = {"id": "mia", "char": "mia", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def hair_on(who, scale, char_scale=1.0, **kw):
    o = {"id": f"{who}_hair", "x": 0, "y": 0, "svg": GRAY, "attach": f"{who}.head", "scale": scale * char_scale, "front": True}
    o.update(kw)
    return o


def cane_on(who, scale, **kw):
    o = {"id": f"{who}_cane", "x": 0, "y": 0, "svg": CANE, "attach": f"{who}.hand", "scale": scale, "front": True}
    o.update(kw)
    return o


# --- scenes ----------------------------------------------------------------
def clock_scene(pfx, start=None, transition="none", extra=None):
    s = {"bg": "void", "camera": "push", "transition": transition,
         "fx": [{"type": "warp", "x": 270, "y": 560, "n": 40, "speed": -0.8, "color": CYAN},
                {"type": "rays", "x": 270, "y": 560, "spin": -8, "opacity": 0.12, "color": GLOW}],
         "objects": clock_objs(pfx, 270, 560, 1.0) + (extra or [])}
    if start:
        s["start"] = start
    return s


s1 = clock_scene("s1")

# cake: 80 → 79 → 78 as the birthdays tick
cake_objs = [{"id": "s2cake", "x": 270, "y": 720, "svg": CAKE, "anim": {"bob": 3, "period": 1.6}}]
for i, (n, at) in enumerate([(80, None), (79, "one year younger"), (78, "while the rest")]):
    o = {"id": f"s2n{n}", "x": 270, "y": 692, "svg": candle_num(n, LIME if i == 0 else GLOW),
         "anim": {"flicker": 0.15, "period": 0.4}, "opacity": 1 if i == 0 else 0}
    keys = []
    if at:
        keys.append({"at": at, "opacity": 1, "dur": 0.12, "sfx": "pop"})
    nxt = [None, "one year younger", "while the rest", None][i + 1]
    if nxt:
        keys.append({"at": nxt, "opacity": 0, "dur": 0.1})
    if keys:
        o["keys"] = keys
    cake_objs.append(o)

walkers = [{"id": f"w{i}", "char": "extra", "shirt": c, "x": x, "y": 815, "scale": 0.55, "pose": "walk_a",
            "keys": [{"at": "while the rest", "x": x + 260, "dur": 4.5, "cycle": "walk", "ease": "linear"}]}
           for i, (x, c) in enumerate([(-40, "#7EDC8A"), (60, "#FF8A6B"), (150, "#FFD27A"), (250, "#B48CFF")])]

nurse_shirt = "#E9F4EF"
scenes = [
    # 1. Void: a clock spinning backwards (no hero), title card.
    s1,
    # 2. Birthday cake counting down 80, 79, 78 (no hero).
    {"start": "You're born eighty", "bg": "warm_interior", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 600, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "confetti", "n": 26}], "objects": cake_objs},
    # 3. City: the world walks right, a tiny you walks left (wide).
    {"start": "while the rest", "bg": "city_day", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5}],
     "actors": walkers + [hero(470, 815, 0.55, flip=True, pose="walk_a",
                               keys=[{"at": "while the rest", "x": 300, "dur": 4.5, "cycle": "walk", "ease": "linear"}])],
     "objects": [hair_on("hero", 0.55)]},
    # 4. Space: one glowing point, an open loop (no hero).
    {"start": "And there's one moment", "bg": "space", "camera": "zoom_in", "zoom": 1.6, "cx": 270, "cy": 520, "transition": "cut",
     "fx": [{"type": "stars", "n": 40, "speed": 0.4}, {"type": "pulse", "x": 270, "y": 520, "r": 30, "period": 1.4, "color": GLOW}],
     "objects": [{"id": "s4p", "x": 270, "y": 520, "svg": f"<circle r='14' fill='{GLOW}' stroke='{INK}' stroke-width='3'/>", "anim": {"pulse": 0.3, "period": 1.4}}]},
    # 5. Hospital: the old newborn in the crib, nurses shocked, mom happy.
    {"start": "Day one", "bg": "cool_interior", "camera": "push", "transition": "flash",
     "props": HOSPITAL + CRIB, "fx": [{"type": "dust", "n": 14}],
     "objects": [{"id": "s5b", "x": 280, "y": 580, "scale": 1.5, "svg": OLD_BABY, "anim": {"bob": 4, "period": 1.3, "sway": 3}},
                 {"id": "s5c", "x": 350, "y": 560, "scale": 1.2, "svg": TINY_CANE, "opacity": 0, "front": True,
                  "keys": [{"at": "a tiny cane", "opacity": 1, "dur": 0.15, "sfx": "pop"}]}],
     "actors": [{"id": "n1", "char": "extra", "shirt": nurse_shirt, "x": 95, "y": 812, "scale": 1.05, "pose": "idle", "face": "neutral", "look": 0.6,
                 "keys": [{"at": "The nurses stare", "face": "shocked", "pose": "shrug", "dur": 0.12}]},
                {"id": "mom", "char": "mom", "x": 455, "y": 812, "scale": 1.05, "flip": True, "pose": "idle", "face": "happy",
                 "keys": [{"at": "and your mom says", "pose": "hug", "dur": 0.3}]}]},
    # 6. School gate: little Mia points at the old new kid.
    {"start": "Age five", "bg": "day_park", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "props": SCHOOL, "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.6}],
     "actors": [hero(150, 815, 1.2, pose="tired", face="neutral", look=0.5),
                mia(330, 815, 0.75, flip=True, pose="idle", face="neutral",
                    keys=[{"at": "asks why", "pose": "point", "face": "shocked", "dur": 0.12},
                          {"at": "She becomes", "pose": "cheer", "face": "happy", "dur": 0.15}])],
     "objects": [hair_on("hero", 1.2), cane_on("hero", 1.2)]},
    # 7. Recess: kids run past, you hobble with the cane.
    {"start": "Your knees creak", "bg": "day_park", "camera": "drift", "transition": "cut",
     "fx": [{"type": "dust", "n": 12}, {"type": "clouds", "speed": 1.2, "opacity": 0.4}],
     "actors": [hero(120, 815, 1.15, pose="walk_a", face="bored",
                     keys=[{"at": "Your knees creak", "x": 230, "dur": 3.0, "cycle": "walk", "ease": "linear"},
                           {"at": "complaining", "cycle": None, "pose": "shrug", "face": "worried", "dur": 0.15}]),
                {"id": "k1", "char": "sam", "x": -40, "y": 815, "scale": 1.0, "pose": "run_a", "face": "happy",
                 "keys": [{"at": "Your knees creak", "x": 600, "dur": 2.6, "cycle": "run", "ease": "linear"}]},
                {"id": "k2", "char": "extra", "shirt": "#FFD27A", "x": 600, "y": 815, "scale": 0.7, "flip": True, "pose": "run_a", "face": "happy",
                 "keys": [{"at": "your back aches", "x": -60, "dur": 2.4, "cycle": "run", "ease": "linear"}]}],
     "objects": [hair_on("hero", 1.15), cane_on("hero", 1.15)]},
    # 8. Doctor's height chart: you grow taller.
    {"start": "But here's the weird part", "bg": "cool_interior", "camera": "tilt_up", "from_y": 640, "to_y": 470, "zoom": 1.3, "transition": "zoom",
     "props": "".join(f"<path d='M330 {y} L{360 if k % 2 else 380} {y}' stroke='{INK}' stroke-width='5'/>" for k, y in enumerate(range(420, 800, 30)))
              + f"<rect x='318' y='400' width='10' height='410' fill='#E9E4F2' stroke='{INK}' stroke-width='4'/>",
     "fx": [{"type": "rays", "x": 250, "y": 500, "spin": 6, "opacity": 0.1, "color": LIME}],
     "objects": [hair_on("hero", 1.1), {"id": "s8arrow", "x": 420, "y": 520, "svg": f"<path d='M0 40 L0 -40 M-20 -18 L0 -42 L20 -18' stroke='{LIME}' stroke-width='10' fill='none' stroke-linecap='round'/>",
                                         "anim": {"bob": 12, "period": 0.8}}],
     "actors": [hero(250, 812, 1.1, pose="idle", face="worried", look=0.3,
                     keys=[{"at": "you're getting taller", "scale": 1.32, "face": "shocked", "pose": "stand", "dur": 1.2, "ease": "out", "sfx": "riser"}])]},
    # 9. Lab: the spine's discs flatten with age (no hero).
    {"start": "After forty", "bg": "lab", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 600, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 50, "period": 1.6, "color": PINK}],
     "objects": [{"id": f"s9v{k}", "x": 270, "y": 520 + 66 * k, "svg": SPINE_V, "anim": {"sway": 1.5, "period": 2 + k * 0.2},
                  "keys": [{"at": "as the discs", "y": 520 + 66 * k + 10 * (4 - k), "dur": 1.0}]} for k in range(5)]
                + [{"id": f"s9d{k}", "x": 270, "y": 553 + 66 * k, "svg": SPINE_D, "anim": {"pulse": 0.05, "period": 1.0},
                    "keys": [{"at": "as the discs", "y": 553 + 66 * k + 10 * (4 - k) - 5, "scale": 0.6, "dur": 1.0}]} for k in range(4)]},
    # 10. Door frame growth marks climbing; pants getting shorter.
    {"start": "You win those", "bg": "warm_interior", "camera": "push", "transition": "cut",
     "props": DOOR, "fx": [{"type": "dust", "n": 10}],
     "objects": [{"id": f"s10m{k}", "x": 300, "y": 640 - 34 * k, "opacity": 0,
                  "svg": f"<path d='M-20 0 L20 0' stroke='{INK}' stroke-width='6' stroke-linecap='round'/><text x='26' y='8' font-size='20' font-weight='900' fill='#fff' stroke='{INK}' stroke-width='3' paint-order='stroke'>{k + 1}</text>",
                  "keys": [{"at": f"You win those+{0.5 * k:.2f}", "opacity": 1, "dur": 0.15}]} for k in range(6)]
                + [hair_on("hero", 1.2)],
     "actors": [hero(180, 812, 1.2, pose="idle", face="happy", look=0.6,
                     keys=[{"at": "your pants", "pose": "shrug", "face": "bored", "dur": 0.15}])]},
    # 11. Stadium: at twenty you jog, back pain gone.
    {"start": "Age twenty", "bg": "stadium", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "left", "n": 10, "speed": 1.2}],
     "actors": [hero(120, 840, 1.1, pose="run_a", face="happy",
                     keys=[{"at": "Age twenty", "x": 360, "dur": 3.5, "cycle": "run", "ease": "linear"},
                           {"at": "your back stops", "cycle": None, "pose": "cheer", "face": "happy", "dur": 0.15, "sfx": "ding"}])],
     "objects": [hair_on("hero", 1.1)]},
    # 12. Dusk: at forty you and Mia match.
    {"start": "Age forty", "bg": "dusk", "camera": "push", "transition": "flash",
     "fx": [{"type": "confetti", "n": 30}, {"type": "embers", "n": 14, "color": GLOW}],
     "actors": [hero(180, 815, 1.2, pose="idle", face="happy", look=0.6,
                     keys=[{"at": "match perfectly", "pose": "cheer", "dur": 0.15}]),
                mia(350, 815, 1.3, flip=True, pose="idle", face="happy",
                    keys=[{"at": "match perfectly", "pose": "cheer", "dur": 0.15}, {"at": "same jokes", "pose": "hug", "dur": 0.3}])],
     "objects": [{"id": "hero_tuft", "x": 0, "y": 0, "attach": "hero.head", "scale": 0.7, "front": True,
                 "svg": f"<path d='M-30 -14 Q-40 -26 -26 -30 Z M30 -14 Q40 -26 26 -30 Z' fill='{HAIR}' stroke='{INK}' stroke-width='3'/>"},
                 {"id": "mia_tuft", "x": 0, "y": 0, "attach": "mia.head", "scale": 0.78, "front": True,
                  "svg": f"<path d='M-30 -14 Q-40 -26 -26 -30 Z M30 -14 Q40 -26 26 -30 Z' fill='{HAIR}' stroke='{INK}' stroke-width='3'/>"}]},
    # 13. Night city: drifting apart (wide, tiny figures).
    {"start": "It's the best year", "bg": "night_city", "camera": "pull", "transition": "cut",
     "fx": ["stars"],
     "actors": [hero(250, 812, 0.7, flip=True, pose="walk_a", face="sad",
                     keys=[{"at": "drift further apart", "x": 90, "dur": 2.5, "cycle": "walk", "ease": "linear"}]),
                mia(300, 812, 0.75, pose="walk_a", face="sad",
                    keys=[{"at": "drift further apart", "x": 450, "dur": 2.5, "cycle": "walk", "ease": "linear"}])]},
    # 14. City street: strangers think Mia is your mom.
    {"start": "Age fifty", "bg": "city_day", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}],
     "actors": [hero(170, 815, 1.15, pose="walk_a", face="happy",
                     keys=[{"at": "Age fifty", "x": 230, "dur": 2.0, "cycle": "walk", "ease": "linear"}, {"at": "Strangers", "cycle": None, "pose": "shrug", "face": "smug", "dur": 0.15}]),
                mia(320, 815, 1.2, pose="walk_a", face="neutral",
                    keys=[{"at": "Age fifty", "x": 360, "dur": 2.0, "cycle": "walk", "ease": "linear"}, {"at": "Strangers", "cycle": None, "pose": "facepalm", "face": "bored", "dur": 0.15}]),
                {"id": "st", "char": "extra", "shirt": "#7EDC8A", "x": 450, "y": 815, "scale": 0.95, "flip": True, "pose": "idle",
                 "keys": [{"at": "Strangers", "pose": "point", "face": "happy", "dur": 0.12}]}],
     "objects": [hair_on("mia", 1.2, 0.92, opacity=0, keys=[{"at": "Mia is getting", "opacity": 1, "dur": 0.4}])]},
    # 15. Beach: Mia retires under an umbrella (no hero).
    {"start": "Age sixty", "bg": "desert", "camera": "pan_right", "transition": "cut",
     "props": SEA + CHAIR, "fx": [{"type": "clouds", "speed": 0.5, "opacity": 0.4}],
     "objects": [hair_on("mia", 1.1, 0.92), {"id": "s15w", "x": 270, "y": 650, "svg": f"<path d='M-300 0 Q-250 -10 -200 0 Q-150 10 -100 0 Q-50 -10 0 0 Q50 10 100 0 Q150 -10 200 0 Q250 10 300 0' stroke='#fff' stroke-width='6' fill='none'/>",
                                                 "anim": {"drift": [12, 0], "bob": 4, "period": 1.6}}],
     "actors": [mia(215, 812, 1.1, pose="sit", face="happy", look=0.4)]},
    # 16. Dorm: you move in carrying a box.
    {"start": "You start college", "bg": "cool_interior", "camera": "zoom_in", "zoom": 1.2, "cx": 260, "cy": 600, "transition": "cut",
     "props": DORM, "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "s16box", "x": 0, "y": 0, "svg": BOX, "attach": "hero.hand", "dy": -10, "front": True}],
     "actors": [hero(60, 812, 1.2, pose="carry", face="happy",
                     keys=[{"at": "You start college", "x": 230, "dur": 2.2, "cycle": "walk", "ease": "out"},
                           {"at": "tiny dorm", "cycle": None, "pose": "carry", "dur": 0.1}])]},
    # 17. Neon mall: the high buzz only you hear.
    {"start": "Age sixty-three", "bg": "future_city", "camera": "closeup", "focus": "hero", "zoom": 1.35, "transition": "whip", "whip_dir": "right",
     "props": SHOPS, "fx": [{"type": "pulse", "x": 470, "y": 470, "r": 30, "period": 0.5, "color": "#FF6B6B"}],
     "objects": [{"id": "s17s", "x": 470, "y": 470, "scale": 0.8, "svg": SPEAKER, "front": True},
                 {"id": "s17w", "x": 400, "y": 470, "scale": 0.8, "svg": WAVES, "rot": 180, "anim": {"pulse": 0.2, "period": 0.3}},
                 hair_on("mia", 1.15, 0.92)],
     "actors": [hero(180, 815, 1.2, pose="idle", face="neutral",
                     keys=[{"at": "a high buzz", "pose": "facepalm", "face": "worried", "dur": 0.12}]),
                mia(320, 815, 1.15, flip=True, pose="idle", face="bored", look=0.4)]},
    # 18. Wallet: senior discount + school lunch card (no hero).
    {"start": "Age sixty-five", "bg": "void", "camera": "push", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 620, "spin": 10, "opacity": 0.14, "color": GLOW}],
     "objects": [{"id": "s18c1", "x": 200, "y": 640, "svg": card("SENIOR DISCOUNT", GLOW), "rot": -8, "opacity": 0,
                  "keys": [{"at": "a senior discount", "y": 520, "opacity": 1, "dur": 0.35, "ease": "back", "sfx": "pop"}], "anim": {"bob": 6, "period": 1.4}},
                 {"id": "s18c2", "x": 340, "y": 640, "svg": card("SCHOOL LUNCH", CYAN), "rot": 9, "opacity": 0,
                  "keys": [{"at": "a school lunch", "y": 540, "opacity": 1, "dur": 0.35, "ease": "back", "sfx": "pop"}], "anim": {"bob": 6, "period": 1.2}},
                 {"id": "s18w", "x": 270, "y": 650, "svg": WALLET, "front": True, "anim": {"sway": 2, "period": 2}}]},
    # 19. Back at the school: old Mia walks little you to kindergarten (loops scene 6).
    {"start": "Age seventy-five", "bg": "day_park", "camera": "pan_right", "transition": "cut",
     "props": SCHOOL, "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.6}],
     "actors": [mia(40, 815, 1.15, pose="walk_a", face="happy",
                    keys=[{"at": "Age seventy-five", "x": 190, "dur": 3.2, "cycle": "walk", "ease": "linear"},
                          {"at": "a little old man", "cycle": None, "pose": "idle", "face": "happy", "look": 0.8, "dur": 0.3}]),
                hero(100, 815, 0.55, pose="walk_a", face="happy",
                     keys=[{"at": "Age seventy-five", "x": 250, "dur": 3.2, "cycle": "walk", "ease": "linear"},
                           {"at": "a little old man", "cycle": None, "pose": "wave", "dur": 0.2}])],
     "objects": [hair_on("mia", 1.15, 0.92), cane_on("mia", 1.15)]},
    # 20. Space: bones drifting apart, about 300 pieces (no hero).
    {"start": "Age seventy-nine", "bg": "space", "camera": "reveal", "zoom": 2.0, "cx": 270, "cy": 600, "transition": "flash",
     "fx": [{"type": "stars", "n": 30, "speed": 0.3}],
     "objects": [{"id": f"s20b{i}", "x": 270 + 40 * math.cos(i * 2.4) * (1 + i % 4), "y": 690 + 32 * math.sin(i * 2.4) * (1 + i % 4) * 1.1,
                  "scale": 0.7 + 0.3 * (i % 3), "rot": i * 37, "svg": BONE,
                  "anim": {"spin": 20 + 9 * (i % 5) * (1 if i % 2 else -1), "drift": [6 * math.cos(i * 2.4), 6 * math.sin(i * 2.4)]}} for i in range(22)]},
    # 21. Dusk porch: old Mia picks you up.
    {"start": "Age eighty", "bg": "dusk", "camera": "reveal", "focus": "mia", "zoom": 2.0, "transition": "cut",
     "props": PORCH, "fx": [{"type": "embers", "n": 12, "color": GLOW}],
     "objects": [hair_on("mia", 1.4, 0.92), {"id": "s21baby", "x": 0, "y": 0, "attach": "mia.hand", "dx": -10, "dy": -6, "scale": 0.9, "svg": NEW_BABY, "front": True}],
     "actors": [mia(250, 812, 1.4, pose="hold", face="happy", look=-0.3)]},
    # 22. Closeup: the face thirty centimeters away.
    {"start": "A newborn can only", "bg": "dusk", "camera": "closeup", "focus": "mia", "zoom": 2.6, "transition": "cut",
     "props": PORCH, "fx": [{"type": "embers", "n": 12, "color": GLOW}, {"type": "pulse", "x": 250, "y": 520, "r": 40, "period": 1.6, "color": PINK}],
     "objects": [hair_on("mia", 1.4, 0.92), {"id": "s22baby", "x": 0, "y": 0, "attach": "mia.hand", "dx": -10, "dy": -6, "scale": 0.9, "svg": NEW_BABY, "front": True}],
     "actors": [mia(250, 812, 1.4, pose="hold", face="happy", look=-0.3)]},
]

# 23. Loop: Mia and the baby in front of the same backwards clock as the opening.
s23 = clock_scene("s23", start="So the last thing", transition="flash",
                  extra=[{"id": "s23baby", "x": 0, "y": 0, "attach": "mia.hand", "dx": -10, "dy": -6, "scale": 0.8, "svg": NEW_BABY, "front": True},
                         hair_on("mia", 1.25, 0.92)])
for o in s23["objects"][:5]:
    o["y"] = 470
    o["scale"] = 0.8
    o["opacity"] = 0.55
s23["fx"][0]["y"] = 470
s23["fx"][1]["y"] = 470
s23["actors"] = [mia(270, 830, 1.25, pose="hold", face="happy", look=-0.3, shadow=False)]
s23["camera"] = "pull"
scenes.append(s23)


def ttl(at, until, text, small=None, color=GLOW, size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def mk(at, until, text, body, color=CYAN):
    return {"type": "marker", "at": at, "until": until, "label": "AGE" if text != "1" else "DAY", "text": text,
            "sub": body, "color": color, "size": 80, "top": 140}


hud = [
    {"type": "title", "at": 0.05, "until": "You're born eighty", "small": "WHAT IF YOU LIVED YOUR LIFE", "text": "BACKWARDS?",
     "color": CYAN, "size": 66, "top": 150},
    ttl("You're born eighty", "while the rest", "BORN AT 80", small="EVERY BIRTHDAY: ONE YEAR YOUNGER", color=LIME, size=70, captions=False),
    mk("Day one", "The nurses stare", "1", "BODY: 80"),
    mk("Age five", "On your first day", "5", "BODY: 75"),
    ttl("about a centimeter", "You win those", "-1 CM", small="EVERY 10 YEARS AFTER 40", color=PINK, size=100),
    mk("Age twenty", "You look sixty", "20", "BODY: 60"),
    mk("Age forty", "For exactly one year", "40", "BODY: 40", color=LIME),
    mk("Age fifty", "You look thirty", "50", "BODY: 30"),
    mk("Age sixty.", "Mia retires", "60", "BODY: 20"),
    mk("Age sixty-three", "You look seventeen", "63", "BODY: 17"),
    ttl("seventeen thousand hertz", "Age sixty-five", "17,000 HZ", small="MANY TEENS CAN HEAR IT", color="#FF6B6B", size=96),
    mk("Age sixty-five", "You're the only person", "65", "BODY: 15"),
    mk("Age seventy-five", "Mia walks you", "75", "BODY: 5"),
    ttl("nearly three hundred", "Age eighty", "300 BONES", small="AT BIRTH", sub="206 BY ADULTHOOD", color=GLOW, size=96),
    mk("Age eighty", "Mia, now an old woman", "80", "BODY: 0", color=GLOW),
    ttl("thirty centimeters", "So the last thing", "30 CM", small="HOW FAR A NEWBORN SEES", color=PINK, size=100),
]

ep.update({
    "ep": 60,
    "voiceover": "voiceover.wav",
    "accent": CYAN,
    "show_ep": False,
    "thumbnail": "a tiny cane+0.5",
    "highlights": {"backwards": "green", "eighty years old": "amber", "one year younger": "green", "getting taller": "green",
                   "match perfectly": "green", "seventeen thousand hertz": "amber", "three hundred": "amber", "thirty centimeters": "amber",
                   "smiling down at you": "green"},
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/a-memory-away.mp3", "at": "It's the best year"},
              {"track": "music/remember.mp3", "at": "Age seventy-five"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "you're getting taller", "amp": 10, "dur": 0.4}],
    "flashes": [{"at": "Someone smiling", "dur": 0.2, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
