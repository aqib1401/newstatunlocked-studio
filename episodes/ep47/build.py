import json, math
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FLOAT = {"shadow": False}
FONT = "font-family='Chakra Petch' font-weight='700'"

BRAIN = (f"<path d='M-110 20 Q-140 -60 -70 -95 Q-30 -140 20 -110 Q80 -140 115 -80 Q160 -20 110 40 Q100 90 40 85 Q0 110 -40 85 Q-110 90 -110 20 Z' "
         f"fill='#FF9EC4' stroke='{INK}' stroke-width='7'/>"
         f"<path d='M-70 -40 Q-30 -70 0 -40 Q30 -10 60 -40 M-80 20 Q-40 0 -10 25 Q30 50 70 15 M5 -100 Q-10 -60 10 -40' "
         f"fill='none' stroke='#D45C8E' stroke-width='7' stroke-linecap='round'/>")
HOT_BRAIN = BRAIN.replace("#FF9EC4", "#FF6B6B").replace("#D45C8E", "#B83A3A")
BOOK = lambda c: (f"<rect x='-34' y='-24' width='68' height='48' rx='4' fill='{c}' stroke='{INK}' stroke-width='4'/>"
                  f"<path d='M0 -24 L0 24' stroke='{INK}' stroke-width='4'/>")
BOOK_COLS = ["#FF6B6B", "#5BA8FF", "#6BCB77", "#FFD27A", "#B98CFF", "#FF9EC4"]
NOTE = (f"<path d='M0 0 L0 -40 L22 -34 L22 -8' stroke='#FFD27A' stroke-width='6' fill='none'/>"
        f"<circle cx='-6' cy='0' r='10' fill='#FFD27A'/><circle cx='16' cy='-6' r='9' fill='#FFD27A'/>")
QMARK = f"<text x='0' y='22' text-anchor='middle' font-size='72' font-weight='900' fill='#FF6B6B' stroke='{INK}' stroke-width='3'>?</text>"
EARTH = (f"<circle r='120' fill='#2F6FD6' stroke='{INK}' stroke-width='7'/>"
         f"<path d='M-70 -60 Q-30 -90 0 -60 Q20 -30 -20 -10 Q-60 0 -70 -60 Z M30 20 Q80 0 90 50 Q60 90 30 60 Z' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>")
PIZZA = (f"<path d='M0 -40 L36 30 Q0 44 -36 30 Z' fill='#FFD27A' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M-36 30 Q0 44 36 30 L32 22 Q0 34 -32 22 Z' fill='#D9A066'/>"
         f"<circle cx='-6' cy='6' r='7' fill='#FF6B6B'/><circle cx='10' cy='22' r='6' fill='#FF6B6B'/><circle cx='-14' cy='24' r='5' fill='#FF6B6B'/>")
BURGER = (f"<path d='M-40 -6 Q0 -50 40 -6 Z' fill='#E9A24A' stroke='{INK}' stroke-width='5'/>"
          f"<rect x='-42' y='-6' width='84' height='10' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>"
          f"<rect x='-40' y='4' width='80' height='14' rx='5' fill='#7A4A2A' stroke='{INK}' stroke-width='4'/>"
          f"<rect x='-40' y='18' width='80' height='12' rx='6' fill='#E9A24A' stroke='{INK}' stroke-width='4'/>")
PLATES = "".join(f"<ellipse cx='{x}' cy='{y}' rx='48' ry='10' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
                 for x, y in [(80, 790), (80, 776), (80, 762), (80, 748), (460, 790), (460, 776), (460, 762)])
TABLE = (f"<rect x='150' y='640' width='260' height='18' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
         f"<rect x='170' y='658' width='14' height='150' fill='#6B4A3A' stroke='{INK}' stroke-width='3'/>"
         f"<rect x='376' y='658' width='14' height='150' fill='#6B4A3A' stroke='{INK}' stroke-width='3'/>")


def board(text_svg):
    return (f"<rect x='60' y='420' width='300' height='190' rx='10' fill='#2F4A3A' stroke='#6B4A3A' stroke-width='14'/>" + text_svg)


BOARD_Q = board(f"<text x='210' y='500' text-anchor='middle' {FONT} font-size='38' fill='#F4F1FF'>WHY IS THE</text>"
                f"<text x='210' y='550' text-anchor='middle' {FONT} font-size='38' fill='#F4F1FF'>SKY BLUE?</text>")
BOARD_BRAIN = board(f"<g transform='translate(210 515) scale(0.55)' opacity='.9'>"
                    f"<path d='M-110 20 Q-140 -60 -70 -95 Q-30 -140 20 -110 Q80 -140 115 -80 Q160 -20 110 40 Q100 90 40 85 Q0 110 -40 85 Q-110 90 -110 20 Z' fill='none' stroke='#F4F1FF' stroke-width='8'/>"
                    f"<path d='M-70 -40 Q-30 -70 0 -40 Q30 -10 60 -40 M-80 20 Q-40 0 -10 25 Q30 50 70 15' fill='none' stroke='#F4F1FF' stroke-width='7'/>"
                    f"<text x='0' y='170' text-anchor='middle' {FONT} font-size='60' fill='#C8FF4D'>?</text></g>")
DESK = (f"<rect x='300' y='690' width='190' height='16' rx='5' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
        f"<rect x='316' y='706' width='12' height='100' fill='#6B4A3A'/><rect x='462' y='706' width='12' height='100' fill='#6B4A3A'/>")
TEXTBOOK = (f"<rect x='-50' y='-34' width='100' height='68' rx='5' fill='#5BA8FF' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 -34 L0 34' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-38 -14 L-10 -14 M-38 0 L-10 0 M-38 14 L-14 14 M10 -14 L38 -14 M10 0 L38 0' stroke='#F4F1FF' stroke-width='4'/>")
REDX = f"<path d='M-40 -40 L40 40 M40 -40 L-40 40' stroke='#FF4D4D' stroke-width='16' stroke-linecap='round'/>"
TICK = f"<path d='M-34 0 L-8 26 L38 -30' stroke='#C8FF4D' stroke-width='16' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
HELI = (f"<ellipse cx='0' cy='0' rx='80' ry='42' fill='#FF6B6B' stroke='{INK}' stroke-width='6'/>"
        f"<path d='M30 -10 Q70 -24 70 6 Q50 18 30 12 Z' fill='#BFE3FF' stroke='{INK}' stroke-width='4'/>"
        f"<rect x='-170' y='-12' width='100' height='16' rx='6' fill='#FF6B6B' stroke='{INK}' stroke-width='5'/>"
        f"<rect x='-178' y='-36' width='14' height='40' rx='5' fill='{INK}'/>"
        f"<rect x='-8' y='-56' width='16' height='16' fill='{INK}'/>"
        f"<path d='M-50 58 L60 58 M-30 40 L-30 58 M40 40 L40 58' stroke='{INK}' stroke-width='6'/>"
        f"<rect x='-22' y='-14' width='40' height='26' rx='4' fill='#F4F1FF'/><path d='M-2 -10 L-2 8 M-11 -1 L7 -1' stroke='#FF4D4D' stroke-width='6'/>")
ROTOR = f"<rect x='-120' y='-5' width='240' height='10' rx='5' fill='{INK}' opacity='.85'/>"
JET = (f"<path d='M-170 0 Q-170 -26 -120 -26 L130 -26 Q180 -20 190 0 Q180 18 130 20 L-120 20 Q-170 20 -170 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
       f"<path d='M-20 -6 L-80 -80 L-50 -80 L40 -6 Z' fill='#9AA3C4' stroke='{INK}' stroke-width='5'/>"
       f"<path d='M-20 14 L-60 80 L-30 80 L40 14 Z' fill='#9AA3C4' stroke='{INK}' stroke-width='5'/>"
       f"<path d='M-150 -20 L-180 -80 L-150 -80 L-120 -20 Z' fill='#5BA8FF' stroke='{INK}' stroke-width='5'/>"
       + "".join(f"<circle cx='{x}' cy='-8' r='6' fill='#5BA8FF'/>" for x in range(-100, 130, 26))
       + f"<path d='M150 -18 Q172 -14 178 -4 L150 -4 Z' fill='#2A2440'/>"
       + f"<circle cx='190' cy='4' r='8' fill='#FFF3A8'/>")
RUNWAY = (f"<path d='M120 960 L250 600 L290 600 L420 960 Z' fill='#3A3350' stroke='{INK}' stroke-width='4'/>"
          + "".join(f"<rect x='{266 - (y-600)*0.02:.0f}' y='{y}' width='{8 + (y-600)*0.04:.0f}' height='{14 + (y-600)*0.06:.0f}' fill='#F4F1FF'/>" for y in range(620, 940, 60))
          + "".join(f"<circle cx='{250 - (y-600)*0.36:.0f}' cy='{y}' r='5' fill='#FFD27A'/><circle cx='{290 + (y-600)*0.36:.0f}' cy='{y}' r='5' fill='#FFD27A'/>" for y in range(610, 960, 40)))
BOLT = f"<path d='M8 -50 L-22 6 L0 6 L-10 50 L24 -10 L2 -10 Z' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>"
PILL = (f"<g transform='rotate(-30)'><rect x='-70' y='-28' width='140' height='56' rx='28' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
        f"<path d='M0 -28 L-42 -28 A28 28 0 0 0 -42 28 L0 28 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='6'/></g>")
GERM = (f"<circle r='34' fill='#6BCB77' stroke='{INK}' stroke-width='5'/>"
        + "".join(f"<path d='M{34*math.cos(a):.0f} {34*math.sin(a):.0f} L{50*math.cos(a):.0f} {50*math.sin(a):.0f}' stroke='{INK}' stroke-width='5'/>"
                  f"<circle cx='{52*math.cos(a):.0f}' cy='{52*math.sin(a):.0f}' r='7' fill='#6BCB77' stroke='{INK}' stroke-width='3'/>" for a in [i * 0.785 for i in range(8)])
        + f"<circle cx='-10' cy='-6' r='6' fill='{INK}'/><circle cx='10' cy='-6' r='6' fill='{INK}'/>")
DISK = (f"<ellipse rx='230' ry='60' fill='none' stroke='#FFB547' stroke-width='26' opacity='.9'/>"
        f"<ellipse rx='190' ry='44' fill='none' stroke='#FFE27A' stroke-width='12' opacity='.8'/>"
        f"<ellipse rx='260' ry='72' fill='none' stroke='#FF6B6B' stroke-width='8' opacity='.6'/>")
HOLE = f"<circle r='92' fill='#000' stroke='#FFE27A' stroke-width='6'/>"
OPEN_BOOK = (f"<path d='M0 -10 Q-80 -40 -170 -20 L-170 110 Q-80 90 0 120 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
             f"<path d='M0 -10 Q80 -40 170 -20 L170 110 Q80 90 0 120 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>")
PAGE = f"<path d='M0 0 Q70 -30 150 -14 L150 110 Q70 90 0 116 Z' fill='#E6E2F4' stroke='{INK}' stroke-width='5'/>"


def neurons():
    pts = [(-170, -120), (-60, -170), (70, -130), (170, -60), (-140, 20), (-20, -30), (110, 40), (-90, 140), (40, 150), (170, 120)]
    links = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 2), (5, 6), (3, 6), (4, 7), (7, 8), (8, 6), (6, 9), (1, 5), (0, 5), (7, 5), (9, 3)]
    ln = "".join(f"<path d='M{pts[a][0]} {pts[a][1]} L{pts[b][0]} {pts[b][1]}' stroke='#C8FF4D' stroke-width='5' opacity='.8'/>" for a, b in links)
    nd = "".join(f"<circle cx='{x}' cy='{y}' r='{16 + (i % 3) * 4}' fill='#FF9EC4' stroke='{INK}' stroke-width='5'/>" for i, (x, y) in enumerate(pts))
    return ln + nd


def bubble(text, w=170, col="#F4F1FF", fs=34):
    return (f"<rect x='{-w/2}' y='-36' width='{w}' height='72' rx='24' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<text x='0' y='12' text-anchor='middle' {FONT} font-size='{fs}' fill='{INK}'>{text}</text>")


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def teacher(x, y, scale, **kw):
    a = {"id": "teach", "char": "extra", "shirt": "#6BCB77", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#FFD27A", size=78, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def book_storm(pfx, n=10, cx=270, cy=580):
    """Books and notes spiralling inward from the edges into the brain."""
    out = []
    for i in range(n):
        a = i * 2 * math.pi / n
        r = 330
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a) * 1.2
        svg = NOTE if i % 4 == 3 else BOOK(BOOK_COLS[i % len(BOOK_COLS)])
        out.append({"id": f"{pfx}b{i}", "x": round(sx), "y": round(sy), "scale": 1.0, "rot": round(math.degrees(a)),
                    "anim": {"spin": 90 if i % 2 else -90},
                    "keys": [{"at": round(0.15 + i * 0.28, 2), "x": cx, "y": cy, "scale": 0.2, "opacity": 0, "dur": 1.1, "ease": "in"}]})
        # second wave from the same spot
        out.append({"id": f"{pfx}c{i}", "x": round(sx), "y": round(sy), "opacity": 0, "svg": BOOK(BOOK_COLS[(i + 2) % len(BOOK_COLS)]),
                    "anim": {"spin": -80 if i % 2 else 80},
                    "keys": [{"at": round(1.4 + i * 0.28, 2), "opacity": 1, "dur": 0.1},
                             {"at": round(1.5 + i * 0.28, 2), "x": cx, "y": cy, "scale": 0.2, "opacity": 0, "dur": 1.1, "ease": "in"}]})
        out[-2]["svg"] = svg
    return out


scenes = [
    # 1. Open: a glowing brain swallowing a storm of books.
    {"bg": "void", "transition": "none",
     "fx": [{"type": "warp", "x": 270, "y": 580, "n": 70, "speed": -1.2, "color": "#C8FF4D"}, {"type": "rays", "x": 270, "y": 580, "spin": 10, "opacity": 0.16, "color": "#FF9EC4"}],
     "cam_start": {"zoom": 1.35, "cx": 270, "cy": 580},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 2.6, "ease": "out"}],
     "objects": [{"id": "br1", "x": 270, "y": 580, "scale": 1.15, "svg": BRAIN, "anim": {"pulse": 0.06, "period": 0.5}}] + book_storm("a")},
    # 2. 7,000 languages: Earth spinning, greetings orbiting.
    {"start": "All seven thousand", "bg": "earth_orbit", "camera": "pull", "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "e2", "x": 270, "y": 620, "scale": 1.1, "svg": EARTH, "anim": {"spin": 30}}]
     + [{"id": f"g2{i}", "x": 270 + round(190 * math.cos(-0.5 + i * 1.0)), "y": 630 + round(170 * math.sin(-0.5 + i * 1.0)) - (0 if i < 5 else 0), "front": True,
         "svg": bubble(w, 170 if len(w) < 7 else 200), "scale": 0.85, "anim": {"bob": 10, "drift": [18 if i % 2 else -18, 0], "period": 0.9 + i * 0.15}}
        for i, w in enumerate(["HOLA", "BONJOUR", "JAMBO", "CIAO", "SALAM"])]},
    # 3. Every song: notes erupt around you on a night stage.
    {"start": "Every song ever", "bg": "night_city", "camera": "drift", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 200, "spin": 6, "opacity": 0.14, "color": "#FFF3A8"}],
     "objects": [{"id": f"n3{i}", "x": 90 + i * 75, "y": 720 - (i % 3) * 60, "front": True, "scale": 1.2, "svg": NOTE,
                  "anim": {"drift": [10 if i % 2 else -10, -70], "sway": 18, "period": 0.7 + i * 0.1}} for i in range(6)],
     "actors": [hero(270, 815, 1.25, pose="cheer", face="happy", look=0.2)]},
    # 4. Classroom: the teacher asks, you correct the textbook.
    {"start": "In class", "bg": "cool_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 16}],
     "props": BOARD_Q + DESK,
     "objects": [{"id": "tb4", "x": 395, "y": 655, "svg": TEXTBOOK, "anim": {"bob": 3, "period": 1.2}},
                 {"id": "x4", "x": 395, "y": 655, "front": True, "scale": 0.2, "opacity": 0, "svg": REDX,
                  "keys": [{"at": "you correct the textbook", "scale": 1.0, "opacity": 1, "dur": 0.25, "ease": "back", "sfx": "buzz"}]}],
     "actors": [teacher(130, 810, 1.15, pose="point", face="neutral", look=0.5,
                        keys=[{"at": "you correct the textbook+0.3", "pose": "idle", "face": "shocked", "dur": 0.15}]),
                hero(410, 812, 1.05, flip=True, pose="idle", face="neutral",
                     keys=[{"at": "you correct the textbook", "pose": "point", "face": "smug", "dur": 0.15}])]},
    # 5. By lunch: a medical helicopter racing over the clouds.
    {"start": "By lunch", "bg": "sky", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "left", "speed": 1.4}, {"type": "clouds", "speed": 2.0, "opacity": 0.7}],
     "objects": [{"id": "h5", "x": -160, "y": 560, "scale": 1.1, "svg": HELI, "anim": {"bob": 10, "period": 0.8},
                  "keys": [{"at": "By lunch", "x": 260, "dur": 1.6, "ease": "out", "sfx": "whoosh"}]},
                 {"id": "r5", "x": -160, "y": 490, "scale": 1.1, "svg": ROTOR, "anim": {"sway": 60, "period": 0.08},
                  "keys": [{"at": "By lunch", "x": 260, "dur": 1.6, "ease": "out"}]}]},
    # 6. By dinner: a jumbo jet landing in a storm.
    {"start": "By dinner", "bg": "night_city", "camera": "tilt_down", "from_y": 420, "to_y": 620, "zoom": 1.2, "transition": "flash",
     "fx": [{"type": "rain", "n": 90, "speed": 1.6}],
     "props": RUNWAY,
     "objects": [{"id": "j6", "x": 560, "y": 300, "scale": 0.8, "rot": 12, "svg": JET, "anim": {"bob": 6, "period": 0.5},
                  "keys": [{"at": "By dinner", "x": 260, "y": 640, "scale": 1.05, "rot": 4, "dur": 2.6, "ease": "out"}]},
                 {"id": "bolt6", "x": 120, "y": 360, "scale": 1.6, "svg": BOLT, "opacity": 0,
                  "keys": [{"at": "in a storm", "opacity": 1, "dur": 0.05, "sfx": "thud"}, {"at": "in a storm+0.25", "opacity": 0, "dur": 0.2}]}]},
    # 7. The catch: the brain overheats.
    {"start": "But here's the catch", "bg": "void", "camera": "closeup", "focus_y": 580, "zoom": 1.25, "transition": "zoom",
     "fx": [{"type": "alarm", "period": 0.9}, {"type": "embers", "n": 26, "color": "#FF6B6B", "speed": 1.2}],
     "objects": [{"id": "br7", "x": 270, "y": 600, "scale": 1.25, "svg": BRAIN, "anim": {"pulse": 0.04, "period": 0.6}},
                 {"id": "hb7", "x": 270, "y": 600, "scale": 1.25, "svg": HOT_BRAIN, "opacity": 0, "anim": {"pulse": 0.07, "period": 0.35},
                  "keys": [{"at": "a fifth of your energy", "opacity": 1, "dur": 0.6}]}]},
    # 8. 86 billion brain cells, all wiring up.
    {"start": "Cramming all", "bg": "space", "camera": "zoom_in", "zoom": 1.3, "cx": 270, "cy": 580, "transition": "cut",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 580, "r": 60, "period": 0.6, "color": "#C8FF4D"}],
     "objects": [{"id": "nn8", "x": 270, "y": 580, "scale": 1.25, "svg": neurons(), "anim": {"spin": 10, "pulse": 0.04, "period": 0.7}}]},
    # 9. Hungry every hour: plates stacking up.
    {"start": "you're hungry", "bg": "warm_interior", "camera": "reveal", "focus": "hero", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "dust", "n": 14}],
     "props": TABLE + PLATES,
     "objects": [{"id": "pz9", "x": 360, "y": 560, "svg": PIZZA, "front": True, "anim": {"spin": 40, "bob": 8, "period": 0.6}},
                 {"id": "bg9", "x": 190, "y": 540, "svg": BURGER, "front": True, "anim": {"bob": 10, "sway": 10, "period": 0.5}}],
     "actors": [hero(280, 812, 1.2, pose="hold", face="worried", look=0.2,
                     keys=[{"at": "every single hour", "face": "shocked", "dur": 0.15}])]},
    # 10. The world's top scientists line up.
    {"start": "Then the world's top", "bg": "city_day", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}],
     "actors": [{"id": f"s{i}", "char": "extra", "shirt": "#F4F1FF", "x": 600 + i * 90, "y": 815, "scale": 0.95, "flip": True,
                 "pose": "walk_a", "face": "determined",
                 "keys": [{"at": "Then the world's top", "x": 90 + i * 100, "dur": 1.8, "cycle": "walk"},
                          {"at": "line up with", "cycle": None, "pose": "point" if i == 0 else "think", "dur": 0.2}]} for i in range(4)]},
    # 11. Cure every disease: a pill chasing germs.
    {"start": "How do we cure", "bg": "underwater", "camera": "push", "transition": "cut",
     "fx": [{"type": "bubbles", "n": 30}],
     "objects": [{"id": "p11", "x": 270, "y": 560, "scale": 1.3, "svg": PILL, "anim": {"spin": 25, "bob": 8, "period": 0.9}}]
     + [{"id": f"gm{i}", "x": 100 + i * 110, "y": 420 + (i % 2) * 300, "svg": GERM, "scale": 0.8,
         "anim": {"spin": 40 if i % 2 else -40, "bob": 14, "period": 0.6 + i * 0.1}} for i in range(4)]},
    # 12. What's inside a black hole?
    {"start": "What's inside", "bg": "space", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.2, "transition": "zoom",
     "fx": ["stars", {"type": "warp", "x": 270, "y": 560, "n": 40, "speed": -0.8, "color": "#FFD27A"}],
     "objects": [{"id": "dk12", "x": 270, "y": 560, "svg": DISK, "rot": -12, "anim": {"pulse": 0.05, "sway": 4, "period": 0.8}},
                 {"id": "bh12", "x": 270, "y": 560, "svg": HOLE, "anim": {"pulse": 0.03, "period": 1.2}},
                 {"id": "q12", "x": 270, "y": 560, "scale": 1.3, "front": True, "svg": QMARK.replace("#FF6B6B", "#C8FF4D"), "anim": {"sway": 12, "period": 0.9}}]},
    # 13. You open your mouth... nothing.
    {"start": "You open your mouth", "bg": "stadium", "camera": "closeup", "focus": "hero", "zoom": 2.4, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 300, "spin": 5, "opacity": 0.14, "color": "#FFF3A8"}, {"type": "glitch"}],
     "actors": [hero(270, 820, 1.3, pose="idle", face="neutral", look=0.0,
                     keys=[{"at": "and nothing comes out", "face": "shocked", "pose": "shrug", "dur": 0.15}])]},
    # 14. Nobody has ever learned those answers: blank pages flipping.
    {"start": "Because nobody has", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 600, "transition": "flash",
     "fx": [{"type": "dust", "n": 40, "color": "#9AA3C4"}, {"type": "rays", "x": 270, "y": 560, "spin": -6, "opacity": 0.1}],
     "objects": [{"id": "ob14", "x": 270, "y": 600, "scale": 1.2, "svg": OPEN_BOOK, "anim": {"bob": 6, "period": 1.2}}]
     + [{"id": f"pg{i}", "x": 270, "y": 600, "scale": 1.2, "svg": PAGE,
         "keys": [{"at": f"Because nobody has+{0.2 + i * 0.6:.1f}", "x": 470, "y": 300, "rot": 70, "opacity": 0, "dur": 0.6, "ease": "in", "arc": 40}]}
        for i in range(4)]},
    # 15. Back in class: hand up.
    {"start": "So the next morning", "bg": "cool_interior", "camera": "pull", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 16}],
     "props": BOARD_BRAIN + DESK,
     "actors": [teacher(130, 810, 1.15, pose="idle", face="bored", look=0.5,
                        keys=[{"at": "I don't know", "face": "shocked", "dur": 0.12}]),
                hero(600, 812, 1.05, flip=True, pose="walk_a", face="neutral",
                     keys=[{"at": "you walk back", "x": 400, "dur": 1.4, "cycle": "walk"},
                           {"at": "raise your hand", "cycle": None, "pose": "reach_up", "face": "happy", "dur": 0.2}])]},
    # 16. Teacher has never looked happier, then the board's brain fills the frame (loop to the opening).
    {"start": "And your teacher", "bg": "cool_interior", "camera": "static", "transition": "cut",
     "fx": [{"type": "confetti", "n": 50}, {"type": "warp", "x": 210, "y": 515, "n": 40, "speed": -1.0, "color": "#C8FF4D"}],
     "props": BOARD_BRAIN,
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 560},
     "cam": [{"at": "never looked happier+0.5", "zoom": 2.4, "cx": 210, "cy": 515, "dur": 1.2, "ease": "in"}],
     "actors": [teacher(150, 812, 1.2, pose="cheer", face="happy", look=0.5,
                        keys=[{"at": "never looked", "lift": 30, "dur": 0.25, "ease": "out"}, {"at": "never looked+0.3", "lift": 0, "dur": 0.25}]),
                hero(400, 812, 1.05, flip=True, pose="reach_up", face="happy")]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "All seven thousand", "small": "WHAT IF YOU", "text": "KNEW EVERYTHING?", "color": "#C8FF4D", "size": 68, "top": 150},
    mtitle("All seven thousand", "Every song ever", "7,000 LANGUAGES", color="#FFD27A", size=70),
    mtitle("only two percent", "a fifth of your energy", "2%", small="OF YOUR BODY", color="#FF9EC4", size=110),
    mtitle("a fifth of your energy", "Cramming all", "20%", small="OF YOUR ENERGY", color="#FF6B6B", size=110, sfx="boom"),
    mtitle("billion brain cells", "you're hungry", "86 BILLION", small="BRAIN CELLS", color="#C8FF4D", size=80),
    mtitle("Because nobody has", "So the next morning", "NOBODY KNOWS", small="YET", color="#FFD27A", size=78),
    mtitle("I don't know", "And your teacher", "“I DON'T KNOW.”", color="#C8FF4D", size=80, captions=False),
]

ep.update({
    "ep": 47,
    "voiceover": "voiceover.wav",
    "accent": "#C8FF4D",
    "show_ep": False,
    "thumbnail": "All seven thousand-0.6",
    "highlights": {"everything": "green", "seven thousand": "amber", "two percent": "amber", "a fifth": "amber",
                   "billion brain cells": "green", "nothing": "amber", "I don't know": "green"},
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/ominosity.mp3", "at": "But here's the catch"},
              {"track": "music/fate.mp3", "at": "So the next morning"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "in a storm", "amp": 12, "dur": 0.4},
               {"at": "and nothing comes out", "amp": 14, "dur": 0.5}],
    "flashes": [{"at": "a fifth of your energy", "dur": 0.12, "color": "#FF6B6B"}],
    "sfx": [{"name": "glitch", "at": "and nothing comes out", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
