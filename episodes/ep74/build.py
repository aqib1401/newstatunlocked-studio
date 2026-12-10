import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
S = f"stroke='{INK}'"

# ---------- props ----------
BEE = (f"<ellipse rx='16' ry='11' fill='#FFD27A' {S} stroke-width='4'/>"
       f"<path d='M-4 -10 L-4 10 M5 -10 L5 10' stroke='{INK}' stroke-width='4'/>"
       f"<ellipse cx='-4' cy='-16' rx='9' ry='7' fill='#DFF4FF' {S} stroke-width='3' opacity='0.9'/>"
       f"<ellipse cx='7' cy='-15' rx='8' ry='6' fill='#DFF4FF' {S} stroke-width='3' opacity='0.9'/>"
       f"<circle cx='16' cy='-2' r='5' fill='{INK}'/>")
MOTH = (f"<path d='M0 0 Q-26 -24 -30 4 Q-18 16 0 4 Q18 16 30 4 Q26 -24 0 0 Z' fill='#C9B79A' {S} stroke-width='4'/>"
        f"<ellipse rx='4' ry='12' fill='#8C7A5E' {S} stroke-width='3'/>")
BUTTERFLY = (f"<path d='M0 0 Q-30 -36 -36 -6 Q-30 14 0 4 Q30 14 36 -6 Q30 -36 0 0 Z' fill='#FF8FB1' {S} stroke-width='4'/>"
             f"<path d='M0 4 Q-22 30 -10 34 Q0 30 0 8 Q0 30 10 34 Q22 30 0 4 Z' fill='#FFB547' {S} stroke-width='3'/>"
             f"<ellipse rx='4' ry='14' fill='{INK}'/>")
LAMP = (f"<rect x='-7' y='-10' width='14' height='330' fill='#3A3350' {S} stroke-width='5'/>"
        f"<path d='M-34 -10 L34 -10 L22 -46 L-22 -46 Z' fill='#3A3350' {S} stroke-width='5' stroke-linejoin='round'/>"
        f"<circle cx='0' cy='4' r='16' fill='#FFE9A8' {S} stroke-width='4'/>")
GLOW = "<circle r='120' fill='#FFE9A8' opacity='0.16'/><circle r='70' fill='#FFE9A8' opacity='0.18'/>"
TOAST = (f"<path d='M-60 40 L-60 -20 Q-70 -60 -30 -62 Q0 -76 30 -62 Q70 -60 60 -20 L60 40 Z' fill='#E0A85A' {S} stroke-width='6' stroke-linejoin='round'/>"
         f"<path d='M-46 30 L-46 -18 Q-52 -48 -24 -48 Q0 -60 24 -48 Q52 -48 46 -18 L46 30 Z' fill='#FFE0A8'/>"
         f"<rect x='-30' y='-24' width='40' height='26' rx='6' fill='#FFF6C8' {S} stroke-width='3'/>")
TABLE = (f"<rect x='60' y='660' width='300' height='16' rx='6' fill='#B8576A' {S} stroke-width='5'/>"
         f"<rect x='80' y='676' width='14' height='130' fill='#6B4A3A' {S} stroke-width='4'/>"
         f"<rect x='326' y='676' width='14' height='130' fill='#6B4A3A' {S} stroke-width='4'/>"
         f"<ellipse cx='220' cy='652' rx='50' ry='10' fill='#F4F1FF' {S} stroke-width='4'/>")
QMARK = f"<text x='0' y='60' text-anchor='middle' {FONT} font-size='220' fill='#FFD27A' {S} stroke-width='6'>?</text>"


def flower(col="#FF8FB1", h=150):
    petals = "".join(f"<ellipse cx='0' cy='-{h+22}' rx='14' ry='24' fill='{col}' {S} stroke-width='4' transform='rotate({a} 0 -{h})'/>" for a in range(0, 360, 60))
    return (f"<path d='M0 0 L0 -{h}' stroke='#3E8E5A' stroke-width='8'/>"
            f"<path d='M0 -{h//2} Q24 -{h//2+24} 40 -{h//2+6} Q22 -{h//2-8} 0 -{h//2}' fill='#7BD88F' {S} stroke-width='4'/>"
            + petals + f"<circle cx='0' cy='-{h}' r='16' fill='#FFD27A' {S} stroke-width='4'/>")


NEST = (f"<path d='M-90 0 Q0 70 90 0 Z' fill='#8C6A4A' {S} stroke-width='6' stroke-linejoin='round'/>"
        + "".join(f"<path d='M{x} -6 L{x+10} -40 L{x+20} -6 Z' fill='#FFD27A' {S} stroke-width='4' stroke-linejoin='round'/>"
                  f"<circle cx='{x+10}' cy='-10' r='14' fill='#C9C4D8' {S} stroke-width='4'/>" for x in (-60, -16, 28))
        + f"<path d='M-110 30 L110 30' stroke='#6B4A3A' stroke-width='14' stroke-linecap='round'/>")
BIRD = (f"<ellipse rx='34' ry='24' fill='#4F7BFF' {S} stroke-width='5'/>"
        f"<circle cx='26' cy='-18' r='16' fill='#4F7BFF' {S} stroke-width='5'/>"
        f"<path d='M40 -20 L58 -14 L40 -10 Z' fill='#FFB547' {S} stroke-width='3'/>"
        f"<circle cx='30' cy='-22' r='3' fill='{INK}'/>"
        f"<path d='M-10 -10 Q-40 -50 -50 -10 Z' fill='#7FD1FF' {S} stroke-width='4'/>")
FISH = (f"<path d='M-40 0 Q-10 -26 30 0 Q-10 26 -40 0 Z' fill='#FFB547' {S} stroke-width='5'/>"
        f"<path d='M30 0 L54 -18 L54 18 Z' fill='#FFB547' {S} stroke-width='5' stroke-linejoin='round'/>"
        f"<circle cx='-22' cy='-4' r='4' fill='{INK}'/>")
FROG = (f"<ellipse rx='46' ry='30' fill='#7BD88F' {S} stroke-width='5'/>"
        f"<circle cx='-22' cy='-30' r='14' fill='#7BD88F' {S} stroke-width='5'/><circle cx='22' cy='-30' r='14' fill='#7BD88F' {S} stroke-width='5'/>"
        f"<circle cx='-22' cy='-32' r='6' fill='{INK}'/><circle cx='22' cy='-32' r='6' fill='{INK}'/>"
        f"<path d='M-20 0 Q0 10 20 0' stroke='{INK}' stroke-width='4' fill='none'/>")
HAWK = (f"<path d='M0 0 Q-60 -40 -130 -10 Q-70 -10 -30 14 L0 20 L30 14 Q70 -10 130 -10 Q60 -40 0 0 Z' fill='#6B4A3A' {S} stroke-width='5' stroke-linejoin='round'/>"
        f"<circle cx='0' cy='-6' r='12' fill='#F4F1FF' {S} stroke-width='4'/>")
LEAFPILE = (f"<path d='M-150 0 Q-120 -90 -40 -110 Q30 -140 90 -100 Q150 -70 150 0 Z' fill='#B8576A' {S} stroke-width='6'/>"
            + "".join(f"<ellipse cx='{x}' cy='{y}' rx='20' ry='10' fill='{c}' {S} stroke-width='3' transform='rotate({r} {x} {y})'/>"
                      for x, y, c, r in [(-90, -40, '#FFB547', 20), (-30, -80, '#E0A85A', -30), (40, -60, '#FFD27A', 40), (90, -30, '#FFB547', -10), (0, -20, '#C9A24C', 60), (-60, -10, '#FF8F5A', -50)])
            + f"<circle cx='50' cy='-100' r='22' fill='#FF6B6B' {S} stroke-width='4'/><circle cx='-110' cy='-20' r='18' fill='#FF6B6B' {S} stroke-width='4'/>")
POOP = (f"<ellipse cx='0' cy='0' rx='60' ry='20' fill='#6B4A3A' {S} stroke-width='5'/>"
        f"<ellipse cx='0' cy='-16' rx='40' ry='14' fill='#7A5A42' {S} stroke-width='5'/>")
COW = (f"<rect x='-80' y='-70' width='150' height='80' rx='30' fill='#F4F1FF' {S} stroke-width='6'/>"
       f"<ellipse cx='-30' cy='-40' rx='22' ry='16' fill='{INK}'/><ellipse cx='30' cy='-20' rx='18' ry='14' fill='{INK}'/>"
       + "".join(f"<rect x='{x}' y='0' width='14' height='60' fill='#F4F1FF' {S} stroke-width='5'/>" for x in (-66, -36, 20, 48))
       + f"<rect x='60' y='-100' width='56' height='50' rx='18' fill='#F4F1FF' {S} stroke-width='6'/>"
       f"<ellipse cx='98' cy='-62' rx='18' ry='12' fill='#FF8FB1' {S} stroke-width='4'/><circle cx='80' cy='-86' r='5' fill='{INK}'/>"
       f"<path d='M66 -98 L58 -116 M108 -98 L116 -116' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
BEETLE = (f"<ellipse rx='26' ry='20' fill='#3A3350' {S} stroke-width='5'/>"
          f"<path d='M0 -20 L0 20' stroke='#7A748C' stroke-width='3'/>"
          f"<circle cx='28' cy='0' r='10' fill='#3A3350' {S} stroke-width='4'/>"
          f"<path d='M-14 18 L-24 30 M0 20 L0 32 M14 18 L24 30' stroke='{INK}' stroke-width='4'/>")
SHIP = (f"<path d='M-110 0 L110 0 L84 44 L-84 44 Z' fill='#FF6B6B' {S} stroke-width='6' stroke-linejoin='round'/>"
        f"<rect x='-60' y='-46' width='90' height='46' fill='#F4F1FF' {S} stroke-width='5'/>"
        f"<rect x='40' y='-80' width='22' height='80' fill='#3A3350' {S} stroke-width='5'/>"
        f"<text x='-15' y='-14' text-anchor='middle' {FONT} font-size='20' fill='{INK}'>BEETLES</text>")
WHEAT = "".join(f"<path d='M{x} 0 L{x} -110' stroke='#C9A24C' stroke-width='5'/>"
                + "".join(f"<ellipse cx='{x}' cy='{-110 + k*14}' rx='7' ry='11' fill='#FFD27A' {S} stroke-width='3'/>" for k in range(4))
                for x in range(-120, 140, 40))
ALMOND = f"<path d='M0 -50 Q40 -10 20 40 Q0 56 -20 40 Q-40 -10 0 -50 Z' fill='#C98B5A' {S} stroke-width='6'/><path d='M0 -36 Q10 0 4 34' stroke='#8C5A3A' stroke-width='4' fill='none'/>"
APPLE = (f"<path d='M0 -30 Q40 -56 50 0 Q44 50 0 44 Q-44 50 -50 0 Q-40 -56 0 -30 Z' fill='#FF6B6B' {S} stroke-width='6'/>"
         f"<path d='M0 -30 L6 -56' stroke='#6B4A3A' stroke-width='6'/><path d='M6 -50 Q30 -66 34 -46 Q16 -40 6 -50' fill='#7BD88F' {S} stroke-width='4'/>")
BERRY = "".join(f"<circle cx='{x}' cy='{y}' r='22' fill='#4F5BD5' {S} stroke-width='5'/>" for x, y in [(-22, 10), (22, 10), (0, -24)])
CROSS = "<path d='M-56 -56 L56 56 M56 -56 L-56 56' stroke='#FF6B6B' stroke-width='18' stroke-linecap='round'/>"
CHECK = "<path d='M-46 0 L-12 34 L50 -40' stroke='#C8FF4D' stroke-width='18' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
SHELVES = ("".join(f"<rect x='30' y='{y}' width='480' height='14' fill='#C9C4D8' {S} stroke-width='5'/>" for y in (420, 540, 660))
           + f"<rect x='30' y='380' width='14' height='420' fill='#7A748C' {S} stroke-width='5'/><rect x='496' y='380' width='14' height='420' fill='#7A748C' {S} stroke-width='5'/>"
           + f"<rect x='150' y='330' width='240' height='40' rx='6' fill='#7BD88F' {S} stroke-width='5'/>"
           + f"<text x='270' y='360' text-anchor='middle' {FONT} font-size='26' fill='{INK}'>FRESH FRUIT</text>"
           + "".join(f"<rect x='{x}' y='{y-40}' width='60' height='40' rx='6' fill='#F4F1FF' {S} stroke-width='4' opacity='0.6'/>"
                     f"<text x='{x+30}' y='{y-14}' text-anchor='middle' {FONT} font-size='14' fill='{INK}'>EMPTY</text>" for x, y in [(80, 420), (300, 540), (180, 660)]))
CHOC = (f"<rect x='-120' y='-70' width='240' height='140' rx='12' fill='#6B3A2A' {S} stroke-width='8'/>"
        + "".join(f"<rect x='{-108 + i*58}' y='{-58 + j*60}' width='50' height='52' rx='6' fill='#8C4E36' {S} stroke-width='4'/>" for i in range(4) for j in range(2))
        + f"<path d='M-130 -80 L-20 -80 L-50 80 L-130 80 Z' fill='#FF6B6B' {S} stroke-width='7' stroke-linejoin='round'/>"
        f"<text x='-82' y='10' text-anchor='middle' {FONT} font-size='26' fill='#F4F1FF' transform='rotate(-90 -82 0)'>CHOCO</text>")
POD = (f"<path d='M0 -80 Q50 -40 44 20 Q30 80 0 86 Q-30 80 -44 20 Q-50 -40 0 -80 Z' fill='#FFB547' {S} stroke-width='7'/>"
       + "".join(f"<path d='M{x} -64 Q{x*1.4} 10 {x} 76' stroke='#C98B2A' stroke-width='4' fill='none'/>" for x in (-20, 0, 20)))
MIDGE = (f"<ellipse rx='6' ry='3' fill='{INK}'/>"
         f"<ellipse cx='-2' cy='-5' rx='5' ry='3' fill='#DFF4FF' {S} stroke-width='1.5'/>"
         f"<ellipse cx='3' cy='-5' rx='5' ry='3' fill='#DFF4FF' {S} stroke-width='1.5'/>")
CFLOWER = "".join(f"<ellipse cx='0' cy='-14' rx='6' ry='12' fill='#FFE9F0' {S} stroke-width='3' transform='rotate({a})'/>" for a in range(0, 360, 72)) + f"<circle r='6' fill='#FF8FB1' {S} stroke-width='3'/>"
TREE = (f"<rect x='-16' y='-200' width='32' height='200' fill='#6B4A3A' {S} stroke-width='6'/>"
        f"<circle cx='0' cy='-240' r='90' fill='#3E8E5A' {S} stroke-width='6'/>")


def O(id, x, y, svg, **kw):
    d = {"id": id, "x": x, "y": y, "svg": svg}
    d.update(kw)
    return d


def bugs_swarm(prefix, vanish_at, n=7):
    out = []
    spots = [(150, 470, MOTH, 0.9), (330, 520, MOTH, 0.8), (210, 420, MOTH, 0.7), (120, 600, BEE, 1.0), (400, 640, BUTTERFLY, 0.9), (300, 700, BEE, 1.0), (380, 430, MOTH, 0.7)]
    for i, (x, y, svg, sc) in enumerate(spots[:n]):
        out.append(O(f"{prefix}{i}", x, y, svg, scale=sc, front=True,
                     anim={"bob": 14, "sway": 16, "period": 0.7 + i * 0.13, "drift": [(-1) ** i * 6, -3]},
                     keys=[{"at": vanish_at, "opacity": 0, "scale": 0.1, "dur": 0.18}]))
    return out


GRASS = f"<rect x='0' y='800' width='540' height='160' fill='#2E4A3A'/>"

scenes = []
# 1 opening: night lamp with moths and bees
scenes.append({"bg": "night_city", "camera": "push", "fx": ["stars", {"type": "embers", "n": 26, "speed": 0.6, "color": "#FFE9A8"}],
               "props": GRASS,
               "objects": [O("glow", 270, 430, GLOW, anim={"pulse": 0.06, "period": 1.4}), O("lamp", 270, 440, LAMP)] + bugs_swarm("bg", "vanished tonight+0.3")})
# 2 ten quintillion
scenes.append({"start": "That's about", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.25, "transition": "zoom",
               "fx": [{"type": "dust", "n": 60, "speed": 1.2, "color": "#FFD27A"}],
               "objects": [O(f"sw{i}", 70 + (i * 97) % 400, 480 + (i * 61) % 300, BEE if i % 2 else MOTH, scale=0.6,
                             anim={"bob": 10, "sway": 20, "period": 0.6 + (i % 5) * 0.1},
                             keys=[{"at": "gone while you sleep", "opacity": 0, "scale": 0.1, "dur": 0.15 + (i % 4) * 0.05}]) for i in range(14)]})
# 3 silence: forest night, no bugs
scenes.append({"start": "The first thing", "bg": "forest", "camera": "tilt_down", "from_y": 360, "to_y": 600, "zoom": 1.3, "transition": "flash",
               "fx": ["stars", {"type": "pulse", "x": 270, "y": 620, "r": 60, "period": 2.2, "color": "#7FD1FF"}]})
# 4 breakfast
scenes.append({"start": "At breakfast", "bg": "day_park", "camera": "push", "transition": "whip",
               "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.8}],
               "props": TABLE,
               "actors": [{"id": "hero", "char": "hero", "x": 400, "y": 815, "scale": 1.2, "flip": True, "pose": "sit", "face": "happy",
                           "keys": [{"at": "No mosquito bites", "pose": "cheer", "face": "happy", "dur": 0.2}]}],
               "objects": [O("toast", 220, 620, TOAST, scale=0.6, anim={"bob": 3, "period": 1.5})]})
# 5 best day ever closeup
scenes.append({"start": "Best day ever", "bg": "day_park", "camera": "closeup", "focus": "hero", "zoom": 2.2,
               "fx": [{"type": "confetti", "n": 30}],
               "actors": [{"id": "hero", "char": "hero", "x": 250, "y": 815, "scale": 1.3, "pose": "cheer", "face": "happy",
                           "keys": [{"at": "for about a week", "pose": "think", "face": "worried", "dur": 0.4}]}]})
# 6 question mark tease
scenes.append({"start": "Because one thing", "bg": "void", "camera": "static", "transition": "cut",
               "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.16, "color": "#FFD27A"}],
               "objects": [O("q", 270, 560, QMARK, anim={"pulse": 0.08, "sway": 6, "period": 1.2})]})
# 7 flowers open, nobody comes
scenes.append({"start": "By the next week", "bg": "dusk", "camera": "pan_right", "transition": "whip",
               "fx": [{"type": "dust", "n": 20, "speed": 0.5}],
               "objects": [O(f"fl{i}", x, 820, flower(c, h), scale=0.1, anim={"sway": 4, "period": 1.6 + i * 0.2},
                             keys=[{"at": "the flowers open", "scale": 1.0, "dur": 0.8 + i * 0.1, "ease": "back"}])
                           for i, (x, c, h) in enumerate([(90, "#FF8FB1", 170), (200, "#FFD27A", 130), (320, "#B98CFF", 190), (430, "#FF8F5A", 150)])]})
# 8 songbirds, nests quiet
scenes.append({"start": "Almost every songbird", "bg": "forest", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.35, "transition": "cut",
               "fx": [{"type": "dust", "n": 16, "speed": 0.4}],
               "objects": [O("nest", 270, 640, NEST, scale=1.3),
                           O("bird", 120, 420, BIRD, scale=1.1, anim={"bob": 10, "period": 0.5}, keys=[{"at": "so the nests go quiet", "x": 160, "y": 520, "dur": 0.8}])]})
# 9 frogs, fish, hawks
scenes.append({"start": "Frogs and river fish", "bg": "underwater", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
               "fx": [{"type": "bubbles", "n": 24, "speed": 0.8}],
               "objects": [O("fish1", 160, 560, FISH, scale=1.4, anim={"bob": 10, "drift": [14, 0], "period": 1.3}),
                           O("fish2", 380, 660, FISH, scale=1.1, flip=True, anim={"bob": 8, "drift": [-10, 0], "period": 1.1}),
                           O("frog", 270, 780, FROG, scale=1.2, anim={"bob": 6, "period": 0.9}),
                           O("hawk", 270, 380, HAWK, scale=0.2, opacity=0, front=True, anim={"bob": 10, "period": 1.4},
                             keys=[{"at": "and then the hawks", "scale": 1.3, "opacity": 1, "dur": 0.5, "ease": "back"}])]})
# 10 cleanup crew gone: piles grow
scenes.append({"start": "Meanwhile, the cleanup", "bg": "city_day", "camera": "pull", "transition": "cut",
               "fx": [{"type": "dust", "n": 30, "speed": 0.6, "color": "#C9A24C"}],
               "objects": [O("pile1", 150, 815, LEAFPILE, scale=0.3, keys=[{"at": "start piling up", "scale": 1.0, "dur": 2.0, "ease": "out"}]),
                           O("pile2", 400, 815, LEAFPILE, scale=0.2, keys=[{"at": "start piling up+0.3", "scale": 0.8, "dur": 2.0, "ease": "out"}]),
                           O("poop", 290, 800, POOP, scale=0.5, keys=[{"at": "cow poop", "scale": 1.3, "dur": 0.5, "ease": "back"}])]})
# 11 Australia
scenes.append({"start": "That really happened", "bg": "desert", "camera": "static", "transition": "flash",
               "fx": [{"type": "rays", "x": 380, "y": 500, "spin": 5, "opacity": 0.12, "color": "#FFD27A"}],
               "objects": [O("cow", 160, 760, COW, scale=0.9, anim={"sway": 2, "period": 2}),
                           O("pt1", 330, 815, POOP, scale=0.6), O("pt2", 430, 825, POOP, scale=0.7), O("pt3", 260, 830, POOP, scale=0.5),
                           O("ship", 700, 600, SHIP, scale=1.0, anim={"bob": 6, "sway": 3, "period": 1.6},
                             keys=[{"at": "shipped in", "x": 330, "dur": 1.2, "ease": "out"}])]
               + [O(f"bt{i}", 600 + i * 40, 820, BEETLE, scale=0.8, front=True, keys=[{"at": "to eat them", "x": 330 + i * 50, "dur": 0.9, "ease": "out"}],
                    anim={"bob": 3, "period": 0.3}) for i in range(3)]})
# 12 harvest wheat fine
scenes.append({"start": "By harvest", "bg": "day_park", "camera": "pan_left", "transition": "whip",
               "fx": [{"type": "clouds", "speed": 1.4, "opacity": 0.7}],
               "objects": [O(f"wh{i}", 90 + i * 180, 815, WHEAT, scale=0.9, anim={"sway": 5, "period": 1.4 + i * 0.2}) for i in range(3)]
               + [O("chk", 270, 470, CHECK, scale=0.2, opacity=0, front=True, keys=[{"at": "are fine", "scale": 1.6, "opacity": 1, "dur": 0.3, "ease": "back"}])]})
# 13 almonds apples blueberries crossed
foods = [("al", 140, 520, ALMOND, "But almonds"), ("ap", 380, 560, APPLE, "apples"), ("bb", 260, 730, BERRY, "blueberries")]
objs = []
for k, x, y, svg, at in foods:
    objs.append(O(k, x, y, svg, scale=0.2, opacity=0, anim={"bob": 6, "period": 1.2}, keys=[{"at": at, "scale": 1.2, "opacity": 1, "dur": 0.3, "ease": "back"}]))
    objs.append(O(k + "x", x, y, CROSS, scale=0.1, opacity=0, front=True, keys=[{"at": "need insects too" if k != "al" else "for almost every nut", "scale": 1.0, "opacity": 1, "dur": 0.2, "ease": "back"}]))
objs.append(O("bee2", 270, 420, BEE, scale=2.2, anim={"bob": 12, "sway": 14, "period": 0.5}))
scenes.append({"start": "But almonds", "bg": "void", "camera": "static", "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 420, "r": 70, "period": 1.0, "color": "#FFD27A"}], "objects": objs})
# 14 empty fruit aisle
scenes.append({"start": "The fruit aisle", "bg": "cool_interior", "camera": "pull", "transition": "cut",
               "fx": [{"type": "dust", "n": 18, "speed": 0.3}], "props": SHELVES,
               "actors": [{"id": "hero", "char": "hero", "x": 200, "y": 810, "scale": 1.2, "pose": "walk_a", "face": "bored",
                           "keys": [{"at": "The fruit aisle", "x": 300, "dur": 1.6, "cycle": "walk"}, {"at": "parking lot", "cycle": None, "pose": "shrug", "face": "bored"}]}]})
# 15 shop runs out: closeup shocked
scenes.append({"start": "Then the shop runs out", "bg": "cool_interior", "camera": "closeup", "focus": "hero", "zoom": 2.4, "props": SHELVES,
               "fx": [{"type": "alarm", "period": 1.0}],
               "actors": [{"id": "hero", "char": "hero", "x": 260, "y": 810, "scale": 1.3, "pose": "idle", "face": "worried",
                           "keys": [{"at": "miss most", "face": "shocked", "pose": "facepalm", "dur": 0.15}]}]})
# 16 chocolate
scenes.append({"start": "Chocolate.", "bg": "void", "camera": "reveal", "cx": 270, "cy": 600, "zoom": 2.0, "transition": "zoom",
               "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 12, "opacity": 0.2, "color": "#FFB547"}],
               "objects": [O("choc", 270, 600, CHOC, scale=1.3, anim={"spin": 0, "sway": 5, "bob": 8, "period": 1.6})]})
# 17 cacao + pinhead fly
scenes.append({"start": "Because cacao flowers", "bg": "forest", "camera": "reveal", "cx": 300, "cy": 560, "zoom": 2.6, "transition": "cut",
               "fx": [{"type": "pulse", "x": 300, "y": 560, "r": 40, "period": 1.2, "color": "#C8FF4D"}],
               "objects": [O("tree", 160, 820, TREE, scale=1.2), O("pod", 160, 640, POD, scale=0.7, anim={"sway": 3, "period": 2}),
                           O("cf1", 300, 560, CFLOWER, scale=1.4), O("cf2", 360, 610, CFLOWER, scale=1.1),
                           O("midge", 320, 540, MIDGE, scale=1.6, front=True, anim={"bob": 6, "sway": 20, "drift": [3, -2], "period": 0.3},
                             keys=[{"at": "so most cocoa farms", "opacity": 0, "dur": 0.4}])]})
# 18 loop: back to the night lamp, empty
scenes.append({"start": "And that perfect", "bg": "night_city", "camera": "pull", "transition": "flash",
               "fx": ["stars", {"type": "embers", "n": 8, "speed": 0.3, "color": "#FFE9A8"}], "props": GRASS,
               "objects": [O("glow2", 270, 430, GLOW, anim={"pulse": 0.06, "period": 1.4}), O("lamp2", 270, 440, LAMP)]
               + [O(f"ret{i}", x, y, MOTH, scale=0.1, opacity=0, front=True, anim={"bob": 14, "sway": 16, "period": 0.8 + i * 0.1},
                    keys=[{"at": "all of it starting", "opacity": 1, "scale": 0.8, "dur": 0.6}]) for i, (x, y) in enumerate([(160, 470), (340, 520), (220, 420)])]})

ep.update({
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "By the next week"},
              {"track": "music/a-memory-away.mp3", "at": "Then the shop runs out"}],
    "music_db_below_voice": 20,
    "thumbnail": "Chocolate.+0.6",
    "accent": "#FFD27A",
    "show_ep": False,
    "highlights": {"ten quintillion": "amber", "silence": "green", "dung beetles": "green", "Chocolate": "amber"},
    "shakes": [{"at": "gone while you sleep", "amp": 10, "dur": 0.4}, {"at": "Chocolate.", "amp": 16, "dur": 0.5}],
    "flashes": [{"at": "vanished tonight+0.3", "dur": 0.15, "color": "#fff"}],
    "sfx": [{"name": "glitch", "at": "gone while you sleep", "gain": 0.6}],
    "hud": [
        {"type": "title", "at": 0.05, "until": "That's about", "small": "WHAT IF EVERY INSECT", "text": "VANISHED?", "color": "#FFD27A", "size": 76, "top": 150},
        {"type": "title", "at": "ten quintillion", "until": "The first thing", "small": "BUGS ALIVE RIGHT NOW", "text": "10 QUINTILLION", "color": "#C8FF4D", "size": 60, "top": 170, "captions": True},
        {"type": "title", "at": "the silence", "until": "At breakfast", "text": "SILENCE.", "color": "#7FD1FF", "size": 96, "top": 170, "captions": True},
        {"type": "note", "at": "That really happened", "until": "By harvest", "label": "REAL SCIENCE", "text": "Australia shipped in dung beetles for cow poop."},
        {"type": "title", "at": "Chocolate.", "until": "Because cacao flowers", "text": "CHOCOLATE.", "color": "#FFB547", "size": 76, "top": 170},
        {"type": "title", "at": "no bigger than a pinhead", "until": "And that perfect", "small": "CACAO'S POLLINATOR", "text": "PINHEAD-SIZED FLY", "color": "#C8FF4D", "size": 50, "top": 170, "captions": True},
    ],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
