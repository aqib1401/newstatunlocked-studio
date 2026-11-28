import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FLOAT = {"shadow": False}

# --- props -------------------------------------------------------------
CLOCK_FACE = (f"<circle r='130' fill='#F4F1FF' stroke='{INK}' stroke-width='9'/>"
              f"<circle r='112' fill='none' stroke='#FFD27A' stroke-width='6'/>"
              + "".join(f"<rect x='-5' y='-108' width='10' height='{26 if i % 3 == 0 else 14}' rx='3' fill='{INK}' transform='rotate({i*30})'/>" for i in range(12))
              + f"<rect x='-7' y='-62' width='14' height='66' rx='6' fill='{INK}' transform='rotate(40)'/>")
CLOCK_HAND = (f"<rect x='-5' y='-98' width='10' height='104' rx='5' fill='#FF6B6B' stroke='{INK}' stroke-width='3'/>"
              f"<circle r='14' fill='{INK}'/>")
BACKPACK = (f"<rect x='-22' y='-30' width='44' height='58' rx='10' fill='#FFB547' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-14' y='0' width='28' height='18' rx='4' fill='#FF8A3D' stroke='{INK}' stroke-width='3'/>")
CAR = (f"<rect x='-80' y='-30' width='160' height='46' rx='12' fill='#FF6B6B' stroke='{INK}' stroke-width='5'/>"
       f"<path d='M-46 -30 L-28 -62 L34 -62 L54 -30 Z' fill='#BFE3FF' stroke='{INK}' stroke-width='5'/>"
       f"<circle cx='-44' cy='16' r='16' fill='{INK}'/><circle cx='44' cy='16' r='16' fill='{INK}'/>"
       f"<circle cx='78' cy='-14' r='7' fill='#FFF3A8'/>")
PERSON_DOTS = "".join(
    f"<circle cx='{60 + (i % 20) * 21}' cy='{430 + (i // 20) * 21}' r='7' fill='{'#FF6B6B' if i == 287 else '#5BA8FF'}' opacity='{1 if i == 287 else 0.55}'/>"
    for i in range(20 * 18))
CHART = (f"<rect x='70' y='360' width='400' height='380' rx='14' fill='#1E1B2E' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M110 700 L440 700 M110 700 L110 400' stroke='#9AA3C4' stroke-width='5'/>"
         f"<text x='275' y='730' text-anchor='middle' font-family='Chakra Petch' font-weight='700' font-size='20' fill='#9AA3C4'>AGE</text>"
         f"<text x='96' y='550' text-anchor='middle' font-family='Chakra Petch' font-weight='700' font-size='20' fill='#9AA3C4' transform='rotate(-90 96 550)'>RISK</text>")
LINE_NORMAL = (f"<path d='M110 680 Q260 676 330 620 T440 400' stroke='#FF6B6B' stroke-width='8' fill='none' stroke-linecap='round'/>"
               f"<text x='395' y='450' text-anchor='end' font-family='Chakra Petch' font-weight='700' font-size='22' fill='#FF6B6B'>NORMAL</text>")
LINE_YOU = (f"<path d='M110 670 L440 670' stroke='#C8FF4D' stroke-width='8' fill='none' stroke-linecap='round'/>"
            f"<text x='430' y='655' text-anchor='end' font-family='Chakra Petch' font-weight='700' font-size='22' fill='#C8FF4D'>YOU</text>")
BONE = (f"<g stroke='{INK}' stroke-width='5' fill='#F4F1FF'><rect x='-60' y='-12' width='120' height='24' rx='10'/>"
        f"<circle cx='-62' cy='-13' r='14'/><circle cx='-62' cy='13' r='14'/><circle cx='62' cy='-13' r='14'/><circle cx='62' cy='13' r='14'/></g>"
        f"<rect x='-58' y='-9' width='116' height='18' fill='#F4F1FF'/>")
SKULL = (f"<path d='M-46 10 Q-50 -56 0 -58 Q50 -56 46 10 L30 22 L30 40 L-30 40 L-30 22 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
         f"<circle cx='-18' cy='-8' r='12' fill='{INK}'/><circle cx='18' cy='-8' r='12' fill='{INK}'/>"
         f"<path d='M-14 40 L-14 28 M0 40 L0 28 M14 40 L14 28' stroke='{INK}' stroke-width='4'/>")
WHEELCHAIR = (f"<circle cx='0' cy='-34' r='34' fill='none' stroke='{INK}' stroke-width='7'/>"
              f"<circle cx='0' cy='-34' r='5' fill='{INK}'/>"
              f"<path d='M-44 -84 L30 -84 L30 -34 M-44 -84 L-58 -140 L-74 -140' stroke='{INK}' stroke-width='7' fill='none' stroke-linecap='round'/>"
              f"<circle cx='44' cy='-8' r='8' fill='{INK}'/>")
TREES = "".join(f"<rect x='{x-8}' y='690' width='16' height='120' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
                f"<circle cx='{x}' cy='670' r='56' fill='#6BCB77' stroke='{INK}' stroke-width='5'/>" for x in (60, 470))
BOOK = (f"<rect x='-46' y='-34' width='92' height='64' rx='5' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
        f"<path d='M0 -34 L0 30' stroke='{INK}' stroke-width='3'/>"
        + "".join(f"<path d='M{-38 + (k//4)*44} {-22 + (k%4)*13} l30 0' stroke='#9AA3C4' stroke-width='3'/>" for k in range(8)))
SHELF = ("".join(f"<rect x='{30 + i*26}' y='{470 + (i%3)*4}' width='22' height='{70 - (i%3)*4}' fill='{c}' stroke='{INK}' stroke-width='3'/>"
                 for i, c in enumerate(['#FF6B6B', '#5BA8FF', '#FFD27A', '#6BCB77', '#B58CFF', '#FF8A3D', '#5BE7FF', '#E46F8E']))
         + f"<rect x='20' y='540' width='230' height='12' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>")
LETTERS = "".join(f"<text x='{x}' y='{y}' font-family='Chakra Petch' font-weight='700' font-size='34' fill='#FFD27A'>{ch}</text>"
                  for x, y, ch in [(-70, -10, 'Þ'), (-20, -40, 'æ'), (30, -14, 'ƿ'), (70, -46, 'ð'), (-50, -70, 'ȝ')])
SCROLL = (f"<rect x='-180' y='-110' width='360' height='220' fill='#F2D9A2' stroke='{INK}' stroke-width='6'/>"
          f"<rect x='-196' y='-124' width='32' height='248' rx='14' fill='#C9A46A' stroke='{INK}' stroke-width='5'/>"
          f"<rect x='164' y='-124' width='32' height='248' rx='14' fill='#C9A46A' stroke='{INK}' stroke-width='5'/>"
          f"<text x='0' y='-38' text-anchor='middle' font-family='serif' font-style='italic' font-size='34' fill='#5A3A1A'>Hwæt! We Gardena</text>"
          f"<text x='0' y='10' text-anchor='middle' font-family='serif' font-style='italic' font-size='34' fill='#5A3A1A'>in geardagum,</text>"
          f"<text x='0' y='58' text-anchor='middle' font-family='serif' font-style='italic' font-size='34' fill='#5A3A1A'>þæt wæs god cyning!</text>")
BENCH = (f"<rect x='150' y='740' width='240' height='16' rx='5' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='150' y='690' width='240' height='14' rx='5' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='170' y='756' width='12' height='58' fill='{INK}'/><rect x='358' y='756' width='12' height='58' fill='{INK}'/>")
PHOTO = (f"<rect x='-40' y='-50' width='80' height='96' rx='4' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
         f"<rect x='-30' y='-40' width='60' height='60' fill='#FFB0A8'/>"
         f"<circle cx='0' cy='-14' r='14' fill='#F4D9C0' stroke='{INK}' stroke-width='3'/>"
         f"<path d='M-8 -10 Q0 -2 8 -10' stroke='{INK}' stroke-width='3' fill='none'/>")
GLOBE = (f"<circle r='150' fill='#2F6FD6' stroke='{INK}' stroke-width='7'/>"
         f"<path d='M-100 -80 q50 -40 90 -10 q20 50 -20 80 q-40 30 -70 -10 z' fill='#6BCB77' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M30 20 q60 -20 80 30 q-10 70 -60 90 q-40 -50 -20 -120 z' fill='#6BCB77' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M0 -240 L0 240' stroke='#FFD27A' stroke-width='7' stroke-dasharray='18 10'/>"
         f"<circle cx='0' cy='-246' r='12' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>")
ORBIT_RING = "<ellipse cx='270' cy='370' rx='120' ry='34' fill='none' stroke='#FFD27A' stroke-width='4' stroke-dasharray='10 10' opacity='.7'/>"


def star(r, color):
    pts = []
    import math
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.42
        pts.append(f"{rr*math.cos(a):.1f} {-rr*math.sin(a):.1f}")
    return f"<path d='M{' L'.join(pts)} Z' fill='{color}' stroke='{INK}' stroke-width='3'/>"


def label(text, color, dy=56):
    return f"<text x='0' y='{dy}' text-anchor='middle' font-family='Chakra Petch' font-weight='700' font-size='26' fill='{color}'>{text}</text>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def clock_objs(cx, cy, spinning=True, stop_at=None, scale=1.0):
    hand = {"id": "hand", "x": cx, "y": cy, "scale": scale, "svg": CLOCK_HAND, "front": False}
    if spinning:
        hand["anim"] = {"spin": 540}
        if stop_at:
            hand["keys"] = [{"at": stop_at, "stop_anim": True}]
    else:
        hand["rot"] = 0
    return [{"id": "clock", "x": cx, "y": cy, "scale": scale, "svg": CLOCK_FACE}, hand]


scenes = [
    # 1. Opening: giant clock racing on the hills at dusk, you beside it.
    {"bg": "dusk", "transition": "none",
     "fx": ["clouds", {"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.12, "color": "#FFD27A"}],
     "cam_start": {"zoom": 1.35, "cx": 270, "cy": 600},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 3.0, "ease": "out"}],
     "objects": clock_objs(300, 620, scale=0.9),
     "actors": [hero(120, 815, 1.15, pose="point", face="shocked", look=0.6)]},
    # 2. Starting today: close-up, the clock hand stops dead.
    {"start": "Starting today", "bg": "dusk", "camera": "closeup", "focus": "hero", "zoom": 1.9, "transition": "flash",
     "fx": [{"type": "glitch"}, "dust"],
     "objects": clock_objs(330, 600, stop_at="freezes", scale=0.8),
     "actors": [hero(170, 815, 1.3, pose="idle", face="focused",
                     keys=[{"at": "freezes", "pose": "stand", "face": "shocked", "dur": 0.12}])]},
    # 3. Year one: walking through the city with Mia.
    {"start": "Year one", "bg": "city_day", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": ["clouds"],
     "actors": [hero(90, 815, 1.2, pose="walk_a", face="happy", cycle="walk",
                     keys=[{"at": "Year one", "x": 250, "dur": 3.0, "ease": "linear"}]),
                {"id": "mia", "char": "mia", "x": 180, "y": 815, "scale": 1.15, "pose": "walk_a", "face": "happy", "cycle": "walk",
                 "keys": [{"at": "Year one", "x": 340, "dur": 3.0, "ease": "linear"}]}]},
    # 4. Year thirty: Mia with grandkids, you still with a backpack.
    {"start": "Year thirty", "bg": "warm_interior", "camera": "push", "transition": "cut",
     "fx": ["dust"],
     "actors": [{"id": "mia", "char": "mia", "x": 330, "y": 810, "scale": 1.2, "flip": True, "pose": "wave", "face": "happy"},
                {"id": "k1", "char": "extra", "shirt": "#6BCB77", "x": 410, "y": 810, "scale": 0.6, "flip": True, "pose": "jump", "face": "happy",
                 "keys": [{"at": "grandkids", "lift": 30, "dur": 0.3, "ease": "out"}, {"at": "grandkids+0.35", "lift": 0, "dur": 0.3}]},
                {"id": "k2", "char": "extra", "shirt": "#B58CFF", "x": 260, "y": 810, "scale": 0.55, "flip": True, "pose": "cheer", "face": "happy"},
                hero(130, 810, 1.2, pose="wave", face="happy",
                     keys=[{"at": "while you still look", "pose": "shrug", "face": "smug", "dur": 0.2}])],
     "objects": [{"id": "bp", "x": 100, "y": 690, "svg": BACKPACK, "front": True, "anim": {"sway": 4, "period": 1.0}}]},
    # 5. You can still get hurt: a car whips past at night.
    {"start": "You can still get hurt", "bg": "night_city", "camera": "drift", "transition": "cut",
     "fx": [{"type": "alarm", "period": 1.1}, {"type": "speedlines", "dir": "left", "speed": 1.6}],
     "objects": [{"id": "car", "x": 700, "y": 790, "svg": CAR, "front": True,
                  "keys": [{"at": "by crashes", "x": -200, "dur": 0.9, "ease": "linear", "sfx": "whoosh"}]}],
     "actors": [hero(200, 812, 1.3, pose="idle", face="neutral",
                     keys=[{"at": "by crashes", "pose": "jump", "face": "shocked", "lift": 40, "dur": 0.2},
                           {"at": "falls", "lift": 0, "pose": "fall", "rot": -15, "dur": 0.3},
                           {"at": "germs", "pose": "facepalm", "rot": 0, "face": "worried", "dur": 0.3}])]},
    # 6. One in a thousand: a field of dots, one red.
    {"start": "But for a healthy", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 610, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 207, "y": 724, "r": 40, "period": 0.9, "color": "#FF6B6B"}],
     "props": PERSON_DOTS},
    # 7. The risk chart: normal climbs, yours stays flat.
    {"start": "and without aging", "bg": "lab", "camera": "static", "transition": "cut",
     "fx": [{"type": "dust", "n": 20}],
     "props": CHART,
     "objects": [{"id": "ln", "x": 0, "y": 0, "opacity": 0.0, "svg": LINE_NORMAL, "keys": [{"at": "and without aging", "opacity": 1.0, "dur": 0.4}]},
                 {"id": "ly", "x": 0, "y": 0, "opacity": 0.0, "svg": LINE_YOU,
                  "anim": {"pulse": 0.02, "period": 0.8},
                  "keys": [{"at": "it never climbs", "opacity": 1.0, "dur": 0.3, "sfx": "ding"}]}]},
    # 8. A thousand years: warp through space.
    {"start": "So on average", "bg": "space", "camera": "push", "transition": "flash",
     "fx": [{"type": "warp", "x": 270, "y": 560, "n": 90, "speed": 1.4, "color": "#FFD27A"}],
     "objects": [{"id": "c8", "x": 270, "y": 600, "scale": 0.55, "svg": CLOCK_FACE, "anim": {"spin": -30, "pulse": 0.04, "period": 1.2}}]},
    # 9. A hundred skeletons: bones pop in.
    {"start": "Your bones rebuild", "bg": "void", "camera": "pull", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 6, "opacity": 0.12, "color": "#F4F1FF"}],
     "objects": [{"id": "sk", "x": 270, "y": 520, "svg": SKULL, "anim": {"bob": 6, "period": 1.3}}]
     + [{"id": f"b{i}", "x": 100 + (i % 3) * 170, "y": 640 + (i // 3) * 70, "rot": (-20 + i * 13) % 40 - 20, "scale": 0.0,
         "svg": BONE, "anim": {"sway": 5, "period": 1.0 + i * 0.1},
         "keys": [{"at": f"hundred skeletons-{0.9 - i*0.15:.2f}" if i < 6 else "hundred skeletons", "scale": 0.8, "dur": 0.25, "ease": "back",
                   **({"sfx": "pop"} if i in (0, 5) else {})}]} for i in range(6)]},
    # 10. Year sixty: pushing Mia's wheelchair through the park.
    {"start": "Year sixty", "bg": "day_park", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": ["clouds", {"type": "dust", "n": 15}],
     "props": TREES,
     "objects": [{"id": "wc", "x": 300, "y": 818, "svg": WHEELCHAIR, "keys": [{"at": "Year sixty", "x": 380, "dur": 3.5, "ease": "linear"}]}],
     "actors": [{"id": "mia", "char": "mia", "x": 300, "y": 760, "scale": 1.05, "pose": "sit", "face": "happy", "shadow": False,
                 "keys": [{"at": "Year sixty", "x": 380, "dur": 3.5, "ease": "linear"}]},
                hero(210, 815, 1.15, pose="walk_a", face="happy", cycle="walk",
                     keys=[{"at": "Year sixty", "x": 290, "dur": 3.5, "ease": "linear"},
                           {"at": "strangers think", "cycle": None, "pose": "idle", "face": "smug", "dur": 0.2}]),
                {"id": "st", "char": "extra", "shirt": "#FF8A5B", "x": 90, "y": 815, "scale": 1.0, "pose": "idle", "face": "neutral",
                 "keys": [{"at": "strangers think", "pose": "think", "face": "shocked", "dur": 0.2}]}]},
    # 11. Year four hundred: the favorite book looks strange.
    {"start": "Year four hundred", "bg": "cool_interior", "camera": "closeup", "focus": "hero", "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "glitch"}],
     "props": SHELF,
     "objects": [{"id": "bk", "x": 0, "y": 0, "svg": BOOK, "front": True, "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": -20}]},
                 {"id": "lt", "x": 300, "y": 500, "opacity": 0.0, "svg": LETTERS, "anim": {"bob": 8, "period": 1.1, "flicker": 0.3},
                  "keys": [{"at": "the words look strange", "opacity": 1.0, "dur": 0.3}]}],
     "actors": [hero(260, 812, 1.3, pose="hold", face="happy",
                     keys=[{"at": "the words look strange", "face": "shocked", "look": -0.5, "dur": 0.15}])]},
    # 12. Old English scroll.
    {"start": "English from a thousand", "bg": "void", "camera": "pan_right", "transition": "zoom",
     "fx": [{"type": "dust", "n": 40, "color": "#FFD27A"}],
     "objects": [{"id": "sc", "x": 270, "y": 600, "rot": -4, "svg": SCROLL, "anim": {"bob": 8, "sway": 2, "period": 2.0}}]},
    # 13. Year nine hundred: alone on a bench in the rain, a photo of Mia.
    {"start": "By year nine hundred", "bg": "future_city", "camera": "reveal", "focus": "hero", "zoom": 2.1, "transition": "cut",
     "fx": [{"type": "rain", "n": 70, "speed": 1.0}],
     "props": BENCH,
     "objects": [{"id": "ph", "x": 0, "y": 0, "svg": PHOTO, "front": True, "scale": 0.8,
                  "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": -30}]}],
     "actors": [hero(270, 750, 1.2, pose="sit", face="sad", look=0.3, **FLOAT,
                     keys=[{"at": "Mia's laugh", "face": "happy", "dur": 0.5}])]},
    # 14. Twelve thousand years: the sky over snowy mountains, tiny you.
    {"start": "And if you kept going", "bg": "snow", "camera": "tilt_up", "from_y": 700, "to_y": 420, "zoom": 1.3, "transition": "flash",
     "fx": [{"type": "stars", "n": 120, "speed": 1.5, "dx": 0.6, "dy": 0.2}, {"type": "snow", "n": 30}],
     "actors": [hero(150, 810, 0.55, pose="point", face="shocked", look=0.8)]},
    # 15. Earth wobbles like a spinning top.
    {"start": "Earth wobbles", "bg": "space", "camera": "static", "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "gl", "x": 270, "y": 600, "rot": 23, "scale": 0.9, "svg": GLOBE, "anim": {"sway": 14, "period": 1.6}}]},
    # 16. Polaris hands over to Vega.
    {"start": "so the North Star", "bg": "forest", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 520, "transition": "cut",
     "fx": [{"type": "stars", "n": 80}, {"type": "pulse", "x": 360, "y": 470, "r": 60, "period": 1.0, "color": "#BFE3FF"}],
     "objects": [{"id": "pol", "x": 170, "y": 450, "scale": 1.4, "svg": star(30, "#FFF3A8") + label("POLARIS", "#FFF3A8"), "anim": {"pulse": 0.05, "period": 1.2},
                  "keys": [{"at": "hands its job", "opacity": 0.35, "scale": 0.9, "dur": 1.2}]},
                 {"id": "veg", "x": 360, "y": 470, "scale": 0.5, "opacity": 0.5, "svg": star(34, "#BFE3FF") + label("VEGA", "#BFE3FF"),
                  "anim": {"pulse": 0.08, "period": 0.8},
                  "keys": [{"at": "a brighter star", "scale": 2.0, "opacity": 1.0, "dur": 0.8, "ease": "back", "sfx": "chime"}]}]},
    # 17. Loop: the hills and the stopped clock; a girl with Mia's smile.
    {"start": "Then a girl", "bg": "dusk", "transition": "whip", "whip_dir": "left",
     "fx": ["clouds", {"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.12, "color": "#FFD27A"}],
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 560},
     "cam": [{"at": "asks what Mia", "zoom": 1.35, "cx": 270, "cy": 600, "dur": 3.0, "ease": "inout"}],
     "objects": clock_objs(255, 640, spinning=False, scale=0.7),
     "actors": [hero(100, 815, 1.15, pose="idle", face="happy", look=0.6,
                     keys=[{"at": "asks what Mia", "pose": "think", "dur": 0.3}]),
                {"id": "girl", "char": "mia", "x": 520, "y": 815, "scale": 0.95, "flip": True, "pose": "walk_a", "face": "happy", "cycle": "walk",
                 "keys": [{"at": "Then a girl", "x": 410, "dur": 2.2},
                          {"at": "finds you", "cycle": None, "pose": "wave", "dur": 0.2}]}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Starting today", "small": "WHAT IF YOU", "text": "STOPPED AGING?", "color": "#FFD27A", "size": 62, "top": 150},
    {"type": "marker", "at": "Year one", "until": "Year thirty", "label": "YEAR", "text": "1", "sub": "NOBODY NOTICES"},
    {"type": "marker", "at": "Year thirty", "until": "You can still get hurt", "label": "YEAR", "text": "30", "sub": "MIA: GRANDMA · YOU: SAME"},
    {"type": "title", "at": "about one in a thousand", "until": "and without aging", "small": "CHANCE OF DYING EACH YEAR", "text": "1 IN 1,000", "color": "#FF6B6B", "size": 84, "top": 160, "captions": True},
    {"type": "title", "at": "about a thousand years", "until": "Your bones rebuild", "small": "AVERAGE LIFESPAN", "text": "1,000 YEARS", "color": "#FFD27A", "size": 88, "top": 160, "sfx": "boom"},
    {"type": "title", "at": "hundred skeletons", "until": "Year sixty", "text": "100 SKELETONS", "color": "#F4F1FF", "size": 70, "top": 170, "captions": True},
    {"type": "marker", "at": "Year sixty", "until": "Year four hundred", "label": "YEAR", "text": "60"},
    {"type": "marker", "at": "Year four hundred", "until": "English from a thousand", "label": "YEAR", "text": "400"},
    {"type": "marker", "at": "By year nine hundred", "until": "And if you kept going", "label": "YEAR", "text": "900"},
    {"type": "title", "at": "twelve thousand years", "until": "Earth wobbles", "small": "IN ABOUT", "text": "12,000 YEARS", "color": "#BFE3FF", "size": 78, "top": 160, "captions": True},
    {"type": "title", "at": "called Vega", "until": "Then a girl", "small": "THE NEW NORTH STAR", "text": "VEGA", "color": "#BFE3FF", "size": 110, "top": 160},
    {"type": "endcard", "at": "what's the first story", "text": "What's the first story you'd tell her?"},
]

ep.update({
    "ep": 43,
    "voiceover": "voiceover.wav",
    "accent": "#FFD27A",
    "show_ep": False,
    "thumbnail": "about a thousand years+0.6",
    "highlights": {"stopped aging": "amber", "a thousand years": "amber", "one in a thousand": "amber", "never climbs": "green",
                   "hundred skeletons": "green", "languages drift": "green", "Mia's laugh": "amber", "Vega": "green"},
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/a-memory-away.mp3", "at": "Year sixty"},
              {"track": "music/crossroads.mp3", "at": "And if you kept going"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "freezes", "amp": 10, "dur": 0.35, "sfx": "thud"},
               {"at": "about a thousand years", "amp": 14, "dur": 0.5, "sfx": ""}],
    "flashes": [{"at": "about a thousand years", "dur": 0.15, "color": "#FFF3A8"}],
    "sfx": [{"name": "riser", "at": "And if you kept going", "gain": 0.5}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
