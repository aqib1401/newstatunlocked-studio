import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
FUR = "#D9A066"


def flipx(svg):
    return f"<g transform='scale(-1 1)'>{svg}</g>"


def bubble(text, w=200, col="#F4F1FF", fs=36):
    return (f"<rect x='{-w/2}' y='-40' width='{w}' height='80' rx='26' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-20 38 L-34 70 L6 40 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<rect x='-22' y='30' width='34' height='14' fill='{col}'/>"
            f"<text x='0' y='13' text-anchor='middle' {FONT} font-size='{fs}' fill='{INK}'>{text}</text>")


def dog(extra="", tail="M-58 -6 Q-90 -30 -82 -60"):
    return (f"<g stroke='{INK}' stroke-width='5'>"
            f"<path d='{tail}' stroke='{INK}' stroke-width='9' fill='none' stroke-linecap='round'/>"
            f"<path d='{tail}' stroke='{FUR}' stroke-width='4' fill='none' stroke-linecap='round'/>"
            f"<ellipse cx='0' cy='0' rx='60' ry='32' fill='{FUR}'/>"
            f"<rect x='-48' y='14' width='14' height='40' rx='6' fill='{FUR}'/><rect x='30' y='14' width='14' height='40' rx='6' fill='{FUR}'/>"
            f"<circle cx='62' cy='-30' r='30' fill='{FUR}'/>"
            f"<ellipse cx='50' cy='-56' rx='12' ry='22' fill='#8A5A3A' transform='rotate(-20 50 -56)'/>"
            f"<circle cx='72' cy='-36' r='5' fill='{INK}' stroke='none'/><circle cx='90' cy='-24' r='7' fill='{INK}' stroke='none'/>"
            f"<path d='M66 -12 L96 -14' stroke='{INK}' stroke-width='4'/>{extra}</g>")


DOG = dog()
TONGUE = f"<path d='M78 -13 Q80 14 90 12 Q98 8 92 -13 Z' fill='#FF8FA3' stroke='{INK}' stroke-width='4'/>"
DOG_PANT = dog(TONGUE)
DOG_SHOCK = dog(f"<circle cx='72' cy='-36' r='9' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/><circle cx='74' cy='-36' r='4' fill='{INK}' stroke='none'/>"
                f"<ellipse cx='84' cy='-6' rx='7' ry='9' fill='{INK}' stroke='none'/>")
DOG_HEAD = (f"<g stroke='{INK}' stroke-width='6'>"
            f"<circle cx='0' cy='0' r='90' fill='{FUR}'/>"
            f"<ellipse cx='-60' cy='-70' rx='30' ry='60' fill='#8A5A3A' transform='rotate(-25 -60 -70)'/>"
            f"<ellipse cx='70' cy='30' rx='60' ry='40' fill='#E8B880'/>"
            f"<ellipse cx='118' cy='20' rx='22' ry='17' fill='{INK}'/>"
            f"<circle cx='20' cy='-30' r='12' fill='{INK}' stroke='none'/>"
            f"<path d='M60 64 Q90 74 120 56' fill='none'/></g>")
TAIL = (f"<path d='M0 0 Q-30 -40 -10 -90' stroke='{INK}' stroke-width='22' fill='none' stroke-linecap='round'/>"
        f"<path d='M0 0 Q-30 -40 -10 -90' stroke='{FUR}' stroke-width='12' fill='none' stroke-linecap='round'/>")
PAW = (f"<g fill='{FUR}' stroke='{INK}' stroke-width='5'><ellipse cx='0' cy='0' rx='36' ry='30'/>"
       f"<circle cx='-28' cy='-36' r='12'/><circle cx='-8' cy='-46' r='12'/><circle cx='14' cy='-46' r='12'/><circle cx='32' cy='-34' r='12'/></g>")
NO_THUMB = f"<path d='M-50 -50 L50 50 M50 -50 L-50 50' stroke='#FF6B6B' stroke-width='10' stroke-linecap='round'/>"
SWIRL = ("<path d='M0 0 m-70 0 a70 70 0 1 1 140 0 a55 55 0 1 1 -110 0 a40 40 0 1 1 80 0 a25 25 0 1 1 -50 0' "
         "fill='none' stroke='#C8FF4D' stroke-width='8' stroke-linecap='round'/>")
BALL_RED = (f"<circle r='60' fill='#E0443E' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-58 -10 Q0 30 58 -10' stroke='#F4F1FF' stroke-width='8' fill='none'/>"
            f"<circle cx='-22' cy='-26' r='10' fill='#FF8F88'/>")
BALL_BROWN = BALL_RED.replace("#E0443E", "#7A6A3E").replace("#FF8F88", "#958658").replace("#F4F1FF", "#C9C2A0")
CONES = (f"<g stroke='{INK}' stroke-width='6'>"
         f"<circle cx='-80' cy='0' r='56' fill='#4F7BFF'/><circle cx='80' cy='0' r='56' fill='#FFD84D'/></g>"
         f"<text x='-80' y='14' text-anchor='middle' {FONT} font-size='40' fill='#F4F1FF'>1</text>"
         f"<text x='80' y='14' text-anchor='middle' {FONT} font-size='40' fill='{INK}'>2</text>")
GRASS_YELLOW = ("<rect x='0' y='760' width='540' height='200' fill='#BDB45A'/>"
                + "".join(f"<path d='M{x} 760 l6 -18 l6 18' fill='#A89F48' stroke='{INK}' stroke-width='3'/>" for x in range(10, 540, 40)))
TREE = (f"<rect x='-16' y='-10' width='32' height='170' fill='#8A5A3A' stroke='{INK}' stroke-width='5'/>"
        f"<circle cx='0' cy='-60' r='80' fill='#4FA35A' stroke='{INK}' stroke-width='5'/>"
        f"<circle cx='-50' cy='-20' r='50' fill='#4FA35A' stroke='{INK}' stroke-width='5'/>"
        f"<circle cx='50' cy='-20' r='50' fill='#4FA35A' stroke='{INK}' stroke-width='5'/>")


def scent(col):
    return f"<path d='M0 0 Q40 -30 80 0 T160 0 T240 0 T320 0' stroke='{col}' stroke-width='9' fill='none' stroke-linecap='round' opacity='0.85'/>"


GHOST = f"<g opacity='0.45'>{dog()}</g>"
WHISTLE = (f"<rect x='-40' y='-14' width='70' height='28' rx='10' fill='#C9C4D8' stroke='{INK}' stroke-width='5'/>"
           f"<circle cx='34' cy='6' r='20' fill='#C9C4D8' stroke='{INK}' stroke-width='5'/>")
WAVES = "".join(f"<path d='M{40 + i * 40} -{30 + i * 18} Q{70 + i * 46} 0 {40 + i * 40} {30 + i * 18}' stroke='#FF6B6B' stroke-width='8' fill='none' stroke-linecap='round'/>" for i in range(4))
EAR = (f"<path d='M-60 -100 Q60 -150 80 -20 Q86 60 20 80 Q-10 88 -6 40 Q-2 0 -40 -12 Q-80 -40 -60 -100 Z' fill='{FUR}' stroke='{INK}' stroke-width='8'/>"
       f"<path d='M-30 -70 Q40 -100 50 -20 Q52 20 20 40' stroke='#8A5A3A' stroke-width='10' fill='none'/>")
SUN = (f"<circle r='90' fill='#FFB547' stroke='{INK}' stroke-width='7'/>"
       f"<circle cx='-30' cy='-14' r='9' fill='{INK}'/><circle cx='30' cy='-14' r='9' fill='{INK}'/>"
       f"<path d='M-30 30 Q0 50 30 30' stroke='{INK}' stroke-width='6' fill='none'/>")
DROP = f"<path d='M0 -22 Q16 2 0 14 Q-16 2 0 -22 Z' fill='#7FD1FF' stroke='{INK}' stroke-width='4'/>"
CHOC = (f"<rect x='-70' y='-34' width='140' height='68' rx='6' fill='#6B3A22' stroke='{INK}' stroke-width='6'/>"
        + "".join(f"<rect x='{-62 + i * 34}' y='-26' width='28' height='24' rx='3' fill='#8A4E30' stroke='{INK}' stroke-width='3'/>"
                  f"<rect x='{-62 + i * 34}' y='2' width='28' height='24' rx='3' fill='#8A4E30' stroke='{INK}' stroke-width='3'/>" for i in range(4))
        + f"<rect x='-80' y='-38' width='70' height='76' rx='4' fill='#E0443E' stroke='{INK}' stroke-width='6'/>")
CROSS = "<path d='M-60 -60 L60 60 M60 -60 L-60 60' stroke='#FF6B6B' stroke-width='14' stroke-linecap='round'/>"
BEDROOM = (f"<rect x='250' y='690' width='260' height='70' rx='10' fill='#5A7BD8' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='250' y='640' width='70' height='60' rx='14' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='250' y='760' width='18' height='50' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
           f"<rect x='492' y='760' width='18' height='50' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
           f"<ellipse cx='200' cy='808' rx='160' ry='18' fill='#B8576A' opacity='0.8'/>")
DESK = (f"<rect x='150' y='690' width='240' height='18' rx='4' fill='#C9A24C' stroke='{INK}' stroke-width='5'/>"
        f"<rect x='170' y='708' width='14' height='100' fill='#8A6A2C' stroke='{INK}' stroke-width='4'/>"
        f"<rect x='356' y='708' width='14' height='100' fill='#8A6A2C' stroke='{INK}' stroke-width='4'/>")
BOARD = (f"<rect x='40' y='440' width='460' height='170' rx='8' fill='#2F5A46' stroke='{INK}' stroke-width='6'/>"
         f"<text x='270' y='540' text-anchor='middle' {FONT} font-size='44' fill='#F4F1FF' opacity='0.85'>2 + 2 = ?</text>")
PENCIL = (f"<rect x='-80' y='-10' width='140' height='20' fill='#FFD84D' stroke='{INK}' stroke-width='5'/>"
          f"<path d='M60 -10 L90 0 L60 10 Z' fill='#F2D3B8' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
          f"<rect x='-96' y='-10' width='18' height='20' fill='#FF8FA3' stroke='{INK}' stroke-width='5'/>")
BELL = (f"<path d='M-70 40 Q-70 -70 0 -70 Q70 -70 70 40 L84 56 L-84 56 Z' fill='#FFD27A' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<circle cx='0' cy='70' r='16' fill='#C9A24C' stroke='{INK}' stroke-width='6'/>"
        f"<rect x='-10' y='-92' width='20' height='24' rx='6' fill='#C9A24C' stroke='{INK}' stroke-width='5'/>")
RING = "".join(f"<path d='M{s * (96 + i * 26)} -{40 + i * 16} Q{s * (120 + i * 30)} 0 {s * (96 + i * 26)} {40 + i * 16}' stroke='#FFD27A' stroke-width='7' fill='none' stroke-linecap='round'/>" for i in range(3) for s in (1, -1))
PAPER = (f"<rect x='-60' y='-78' width='120' height='156' rx='6' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
         + "".join(f"<path d='M-40 {-50 + i * 22} L40 {-50 + i * 22}' stroke='#7FA8FF' stroke-width='4'/>" for i in range(6))
         + f"<text x='0' y='-56' text-anchor='middle' {FONT} font-size='20' fill='{INK}'>HOMEWORK</text>")
PAPER_BITTEN = (f"<path d='M-60 -78 L60 -78 L60 10 Q40 30 30 10 Q14 40 0 14 Q-14 44 -30 14 Q-44 36 -60 12 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                + f"<text x='0' y='-50' text-anchor='middle' {FONT} font-size='20' fill='{INK}'>HOMEWORK</text>")
SCRAP = f"<path d='M-14 -10 L12 -14 L16 8 L-10 14 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#FFD27A", size=74, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def pop_in(oid, x, y, svg, at, **kw):
    o = {"id": oid, "x": x, "y": y, "svg": svg, "opacity": 0, "scale": 0.4,
         "keys": [{"at": at, "opacity": 1, "scale": kw.pop("scale", 1.0), "dur": 0.25, "ease": "back"}]}
    o.update(kw)
    return o


def bedroom_scene(sid, start=None, **kw):
    s = {"bg": "warm_interior", "props": BEDROOM,
         "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 50, "period": 1.0, "color": "#C8FF4D"}, {"type": "dust", "n": 14}],
         "objects": [{"id": "sw" + sid, "x": 270, "y": 560, "svg": SWIRL, "scale": 0.9, "opacity": 0.9, "anim": {"spin": 220}},
                     {"id": "dg" + sid, "x": 130, "y": 728, "scale": 1.4, "svg": DOG, "anim": {"bob": 3, "period": 0.45}}],
         "actors": [hero(400, 812, 1.2, pose="idle", face="shocked", flip=True)]}
    if start:
        s["start"] = start
    s.update(kw)
    return s


scenes = [
    # 1. The swap: you and your dog, a spinning swirl between you. Title.
    bedroom_scene("1", transition="none",
                  cam_start={"zoom": 1.4, "cx": 270, "cy": 620},
                  cam=[{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 2.4, "ease": "out"}]),
    # 2. You wake up on the floor: four legs, a tail, no thumbs (no hero).
    {"start": "You wake up", "bg": "warm_interior", "props": BEDROOM, "camera": "reveal", "cx": 160, "cy": 700, "zoom": 2.0,
     "transition": "flash",
     "fx": [{"type": "dust", "n": 16}],
     "objects": [{"id": "dg2", "x": 170, "y": 728, "scale": 1.6, "svg": DOG_SHOCK, "anim": {"bob": 2, "period": 0.35}},
                 pop_in("paw2", 400, 560, PAW, "no thumbs", scale=1.3, anim={"sway": 8, "period": 0.6}),
                 pop_in("nt2", 400, 560, NO_THUMB, "no thumbs+0.25", scale=1.2)]},
    # 3. Red is gone: a huge red ball spins in the void (no hero).
    {"start": "And the first thing", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.25, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.14, "color": "#FF6B6B"}],
     "objects": [{"id": "br3", "x": 270, "y": 580, "scale": 1.8, "svg": BALL_RED, "anim": {"spin": 40},
                  "keys": [{"at": "is gone", "opacity": 0.15, "dur": 0.6}]},
                 {"id": "bb3", "x": 270, "y": 580, "scale": 1.8, "svg": BALL_BROWN, "opacity": 0, "anim": {"spin": 40},
                  "keys": [{"at": "is gone", "opacity": 1, "dur": 0.6}]}]},
    # 4. Two colour cells, then the muddy brown ball in yellowish grass (no hero).
    {"start": "Dogs only have", "bg": "day_park", "front_props": GRASS_YELLOW, "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.5, "y0": 120}],
     "objects": [pop_in("cn4", 270, 520, CONES, "Dogs only have", anim={"bob": 5, "period": 1.2},
                        ),
                 {"id": "bl4", "x": 140, "y": 740, "scale": 0.8, "svg": BALL_RED, "front": True, "anim": {"spin": 90},
                  "keys": [{"at": "your bright red ball", "x": 330, "dur": 1.4, "ease": "out"},
                           {"at": "muddy brown", "opacity": 0, "dur": 0.4}]},
                 {"id": "bl4b", "x": 330, "y": 740, "scale": 0.8, "svg": BALL_BROWN, "front": True, "opacity": 0, "anim": {"bob": 3, "period": 0.6},
                  "keys": [{"at": "muddy brown", "opacity": 1, "dur": 0.4}]}]},
    # 5. You sniff and your nose explodes: giant dog head (no hero).
    {"start": "Then you sniff", "bg": "city_day", "camera": "static", "transition": "zoom",
     "fx": [{"type": "pulse", "x": 380, "y": 590, "r": 40, "period": 0.5, "color": "#C8FF4D"}],
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 560},
     "cam": [{"at": "your nose explodes", "zoom": 1.35, "cx": 330, "cy": 580, "dur": 0.25, "ease": "out"}],
     "objects": [{"id": "hd5", "x": 260, "y": 570, "scale": 1.3, "svg": DOG_HEAD, "anim": {"bob": 4, "pulse": 0.03, "period": 0.4}}]},
    # 6. Three hundred million smell sensors: warp in space (no hero).
    {"start": "A dog's nose", "bg": "space", "camera": "push", "transition": "cut",
     "fx": [{"type": "warp", "x": 270, "y": 600, "n": 70, "speed": 1.3, "color": "#C8FF4D"}],
     "objects": [{"id": "hd6", "x": 270, "y": 640, "scale": 0.7, "svg": DOG_HEAD, "anim": {"spin": 12, "bob": 6, "period": 1.4}}]},
    # 7. On your walk: scent trails of yesterday's dogs at a tree (no hero).
    {"start": "so on your walk", "bg": "city_day", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.4, "y0": 120}],
     "objects": [{"id": "tr7", "x": 400, "y": 650, "svg": TREE},
                 {"id": "sc7a", "x": 40, "y": 600, "svg": scent("#C8FF4D"), "opacity": 0, "anim": {"drift": [30, 0], "period": 1.0},
                  "keys": [{"at": "every dog", "opacity": 1, "dur": 0.4}]},
                 {"id": "sc7b", "x": 0, "y": 660, "svg": scent("#FF8FA3"), "opacity": 0, "anim": {"drift": [24, 0], "period": 1.0},
                  "keys": [{"at": "every dog+0.3", "opacity": 1, "dur": 0.4}]},
                 {"id": "sc7c", "x": 60, "y": 540, "svg": scent("#7FD1FF"), "opacity": 0, "anim": {"drift": [20, 0], "period": 1.0},
                  "keys": [{"at": "every dog+0.6", "opacity": 1, "dur": 0.4}]},
                 {"id": "gh7a", "x": 300, "y": 740, "scale": 0.8, "svg": GHOST, "opacity": 0, "anim": {"bob": 3, "period": 0.6},
                  "keys": [{"at": "passed this tree", "opacity": 1, "dur": 0.4}]},
                 {"id": "gh7b", "x": 200, "y": 750, "scale": 0.6, "svg": flipx(GHOST), "opacity": 0, "anim": {"bob": 3, "period": 0.7},
                  "keys": [{"at": "yesterday", "opacity": 1, "dur": 0.4}]},
                 {"id": "dg7", "x": 120, "y": 760, "scale": 1.1, "svg": DOG, "anim": {"bob": 3, "period": 0.3}}]},
    # 8. At the park a kid blows a dog whistle (no hero).
    {"start": "At the park", "bg": "day_park", "camera": "drift", "transition": "cut",
     "fx": [{"type": "pulse", "x": 380, "y": 640, "r": 30, "period": 0.5, "color": "#FF6B6B"}],
     "objects": [{"id": "ws8", "x": 380, "y": 640, "svg": WHISTLE, "scale": 0.6, "front": True, "keys": [{"at": 0, "attach": "kid.hand", "dx": 0, "dy": -10}]},
                 {"id": "dg8", "x": 140, "y": 738, "scale": 1.2, "svg": DOG, "anim": {"bob": 3, "period": 0.5},
                  "keys": [{"at": "Nobody else hears", "y": 720, "dur": 0.15}]}],
     "actors": [{"id": "kid", "char": "sam", "x": 400, "y": 815, "scale": 1.1, "flip": True, "pose": "hold", "face": "happy"},
                {"id": "ex8", "char": "extra", "shirt": "#7FA8FF", "x": 300, "y": 810, "scale": 0.9, "pose": "idle", "face": "bored"}]},
    # 9. To you it's a siren: the ear and sound waves, compare card (no hero).
    {"start": "but to you", "bg": "lab", "camera": "drift", "transition": "flash",
     "fx": [{"type": "alarm", "period": 0.5}, {"type": "pulse", "x": 230, "y": 620, "r": 60, "period": 0.4, "color": "#FF6B6B"}],
     "objects": [{"id": "ear9", "x": 220, "y": 640, "scale": 1.3, "svg": EAR, "anim": {"sway": 6, "period": 0.15}},
                 {"id": "wv9", "x": 280, "y": 640, "scale": 1.3, "svg": WAVES, "anim": {"pulse": 0.12, "period": 0.3}}]},
    # 10. It's hot, so you pant (no hero).
    {"start": "It's hot", "bg": "desert", "camera": "push", "transition": "cut",
     "fx": [{"type": "rays", "x": 410, "y": 540, "spin": 10, "opacity": 0.18, "color": "#FFD27A"}, {"type": "embers", "n": 18}],
     "objects": [{"id": "sun10", "x": 410, "y": 540, "scale": 0.8, "svg": SUN, "anim": {"pulse": 0.06, "period": 0.8}},
                 {"id": "dg10", "x": 200, "y": 750, "scale": 1.5, "svg": DOG_PANT, "anim": {"pulse": 0.04, "period": 0.25}},
                 pop_in("p10a", 140, 860, PAW, "except through their paws", scale=0.5, front=True),
                 pop_in("d10a", 110, 830, DROP, "except through their paws+0.2", anim={"drift": [0, 30], "period": 1.0}),
                 pop_in("d10b", 170, 830, DROP, "except through their paws+0.35", anim={"drift": [0, 30], "period": 1.0})]},
    # 11. Chocolate drops; you can't touch it: poison (no hero).
    {"start": "Then someone drops", "bg": "day_park", "camera": "zoom_in", "cx": 300, "cy": 700, "zoom": 1.3, "transition": "cut",
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "ch11", "x": 380, "y": 380, "rot": -30, "scale": 0.8, "svg": CHOC,
                  "keys": [{"at": "drops a chocolate", "y": 760, "rot": 20, "dur": 0.6, "ease": "in", "sfx": "thud"}]},
                 {"id": "dg11", "x": 170, "y": 738, "scale": 1.3, "svg": DOG, "anim": {"bob": 2, "period": 0.4},
                  "keys": [{"at": "you can't touch it", "x": 140, "dur": 0.3, "ease": "out"}]},
                 pop_in("x11", 380, 760, CROSS, "is poison", scale=1.0)]},
    # 12. Meanwhile your dog is at school in your body.
    {"start": "Meanwhile", "bg": "cool_interior", "props": BOARD + DESK, "camera": "pull", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 14}],
     "objects": [],
     "actors": [hero(270, 812, 1.2, pose="sit", face="happy", look=0.5,
                     keys=[{"at": "in your body", "pose": "cheer", "face": "happy", "dur": 0.2}])]},
    # 13. He can't hold a pencil: giant pencil tumbling in the void, hero close.
    {"start": "He can't hold", "bg": "void", "camera": "closeup", "focus": "hero", "zoom": 1.6, "transition": "cut",
     "fx": [{"type": "dust", "n": 18}],
     "objects": [{"id": "pn13", "x": 420, "y": 470, "svg": PENCIL, "rot": -20, "front": True,
                  "keys": [{"at": "hold a pencil", "y": 900, "rot": 380, "dur": 1.0, "ease": "in", "sfx": "boing"}]}],
     "actors": [hero(250, 820, 1.4, pose="reach_up", face="focused", shadow=False,
                     keys=[{"at": "hold a pencil+0.3", "pose": "shrug", "face": "happy", "dur": 0.15}])]},
    # 14. He sniffs your teacher.
    {"start": "he sniffs your teacher", "bg": "cool_interior", "props": BOARD, "camera": "push", "transition": "cut",
     "fx": [{"type": "pulse", "x": 300, "y": 600, "r": 30, "period": 0.5, "color": "#C8FF4D"}],
     "actors": [hero(180, 812, 1.15, pose="crouch", face="happy",
                     keys=[{"at": "sniffs", "x": 250, "dur": 0.4, "ease": "out"}]),
                {"id": "teacher", "char": "drlee", "x": 390, "y": 812, "scale": 1.15, "flip": True, "pose": "idle", "face": "neutral",
                 "keys": [{"at": "your teacher", "pose": "shrug", "face": "shocked", "dur": 0.15}]}]},
    # 15. He barks at the bell: huge ringing bell in the void.
    {"start": "and he barks", "bg": "void", "camera": "drift", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 470, "r": 70, "period": 0.3, "color": "#FFD27A"}],
     "objects": [{"id": "bell15", "x": 270, "y": 470, "scale": 1.3, "svg": BELL + RING, "anim": {"sway": 14, "period": 0.12}},
                 pop_in("bk15", 360, 640, bubble("WOOF!", 180, fs=44), "barks", front=True, anim={"bob": 4, "period": 0.3})],
     "actors": [hero(150, 820, 1.1, pose="point", face="shocked", shadow=False)]},
    # 16. The teacher asks for homework... he eats it.
    {"start": "And when the teacher", "bg": "cool_interior", "props": BOARD + DESK, "camera": "closeup", "focus": "hero", "zoom": 1.5,
     "transition": "cut",
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "pp16", "x": 380, "y": 640, "svg": PAPER, "front": True, "anim": {"sway": 4, "period": 1.0},
                  "keys": [{"at": "he eats it", "opacity": 0, "dur": 0.08}]},
                 {"id": "pp16b", "x": 380, "y": 640, "svg": PAPER_BITTEN, "front": True, "opacity": 0,
                  "keys": [{"at": "he eats it", "opacity": 1, "dur": 0.08, "sfx": "click"}]}],
     "actors": [hero(250, 812, 1.2, pose="hold", face="neutral",
                     keys=[{"at": "he eats it", "face": "smug", "dur": 0.12}])]},
    # 17. For the first time in history: the scraps float in space (no hero).
    {"start": "So for the first time", "bg": "space", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.25, "transition": "zoom",
     "fx": ["stars"],
     "objects": [{"id": "pb17", "x": 270, "y": 600, "scale": 1.2, "svg": PAPER_BITTEN, "anim": {"spin": 18, "bob": 8, "period": 1.6}}]
                + [{"id": f"s17{i}", "x": 120 + i * 100, "y": 480 + (i % 2) * 220, "svg": SCRAP, "anim": {"spin": 60 + i * 20, "bob": 10, "period": 1.2 + i * 0.2}} for i in range(4)]},
    # 18. Loop: back in the bedroom, same shot as the opening.
    bedroom_scene("18", start="The dog ate", transition="flash"),
]
scenes[-1]["objects"].append({"id": "sc18", "x": 230, "y": 790, "svg": SCRAP, "front": True})
scenes[-1]["actors"][0]["face"] = "smug"

hud = [
    mtitle(0.05, "For one whole", "BODIES WITH YOUR DOG?", small="WHAT IF YOU SWAPPED", size=58, captions=False),
    mtitle("Dogs only have", "your bright red", "2 COLOR CELLS", small="DOG EYES", color="#FFD84D", size=66),
    mtitle("three hundred million", "so on your walk", "300,000,000", small="SMELL SENSORS", sub="50x MORE THAN YOU", color="#C8FF4D", size=70),
    {"type": "compare", "at": "because dogs hear", "until": "It's hot", "label": "HIGHEST PITCH HEARD",
     "a": ["You", "20,000 Hz", 0.44], "b": ["Dog", "45,000 Hz", 1.0]},
    {"type": "note", "at": "because dogs barely sweat", "until": "Then someone drops", "label": "REAL SCIENCE", "text": "Dogs sweat only through their paws."},
    mtitle("is poison", "Meanwhile", "POISON", small="CHOCOLATE", color="#FF6B6B", size=90, sfx="buzz"),
    mtitle("Meanwhile", "He can't hold", "MEANWHILE...", color="#FFD27A", size=70),
    mtitle("The dog ate", "end:ate your homework+2", "YOUR HOMEWORK", small="THE DOG ATE", color="#C8FF4D", size=72, captions=False),
]

ep.update({
    "voiceover": "voiceover.wav",
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/surreptitious.mp3", "at": "Meanwhile"},
              {"track": "music/crossroads.mp3", "at": "So for the first time"}],
    "music_db_below_voice": 20,
    "thumbnail": "your nose explodes",
    "accent": "#C8FF4D",
    "highlights": {"three hundred million": "green", "poison": "red", "homework": "amber"},
    "shakes": [{"at": "your nose explodes", "amp": 14, "dur": 0.4},
               {"at": "it's a siren", "amp": 12, "dur": 0.5},
               {"at": "he eats it", "amp": 10, "dur": 0.35, "sfx": "thud"}],
    "flashes": [{"at": "your nose explodes", "dur": 0.15, "color": "#fff"}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
