import json
import math
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
HAND = "font-family='Chakra Petch' font-weight='600' font-style='italic'"

# --- props -----------------------------------------------------------------
GLOBE = (f"<circle r='120' fill='#5B9BFF' stroke='{INK}' stroke-width='7'/>"
         f"<path d='M-70 -40 Q-30 -80 20 -50 Q10 -10 -40 0 Q-80 -10 -70 -40 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M30 30 Q70 10 90 50 Q60 90 20 70 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M-90 50 Q-60 40 -50 70 Q-70 90 -95 75 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M50 -90 Q80 -80 85 -50 Q60 -55 45 -70 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='4'/>")
SUN = f"<circle r='34' fill='#FFD27A' stroke='{INK}' stroke-width='5'/><circle r='50' fill='#FFD27A' opacity='.25'/>"
MOON = (f"<circle r='22' fill='#FFE9A8' stroke='{INK}' stroke-width='4'/><circle cx='-6' cy='-4' r='5' fill='#F0D58A'/>"
        f"<circle cx='7' cy='7' r='4' fill='#F0D58A'/>")
ORBITERS = f"<g transform='translate(0 -250)'>{SUN}</g><g transform='translate(0 250)'>{MOON}</g>"


def page(n):
    return (f"<g stroke='{INK}' stroke-width='4'><rect x='-46' y='-56' width='92' height='112' rx='8' fill='#F4F1FF'/>"
            f"<rect x='-46' y='-56' width='92' height='28' rx='8' fill='#FF6B6B'/></g>"
            f"<text x='0' y='34' text-anchor='middle' {FONT} font-size='44' fill='{INK}'>{n}</text>")


SUITCASE = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><rect x='-34' y='-26' width='68' height='52' rx='8' fill='#C0504D'/>"
            f"<path d='M-12 -26 L-12 -38 L12 -38 L12 -26' fill='none'/></g>")


def badge(t, color="#C8FF4D"):
    return (f"<g stroke='{INK}' stroke-width='5'><rect x='-80' y='-30' width='160' height='60' rx='16' fill='{color}'/></g>"
            f"<text x='0' y='12' text-anchor='middle' {FONT} font-size='32' fill='{INK}'>{t}</text>")


BUBBLE = (f"<g stroke='{INK}' stroke-width='5'><rect x='-120' y='-55' width='240' height='110' rx='26' fill='#F4F1FF'/>"
          f"<path d='M-40 50 L-70 90 L-10 50 Z' fill='#F4F1FF'/></g>")


def bubble(t, size=48, fill=INK):
    return BUBBLE + f"<text x='0' y='16' text-anchor='middle' {FONT} font-size='{size}' fill='{fill}'>{t}</text>"


SCROLL = (f"<g stroke='{INK}' stroke-width='5'><rect x='-120' y='-70' width='240' height='140' rx='8' fill='#F3E2B8'/>"
          f"<rect x='-134' y='-80' width='28' height='160' rx='14' fill='#D9C08A'/><rect x='106' y='-80' width='28' height='160' rx='14' fill='#D9C08A'/></g>"
          f"<text x='0' y='-18' text-anchor='middle' {HAND} font-size='30' fill='#5A3E2B'>Hwæt! We Gardena</text>"
          f"<text x='0' y='24' text-anchor='middle' {HAND} font-size='30' fill='#5A3E2B'>in geardagum...</text>")
QMARK = f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='90' fill='#FFD27A' stroke='{INK}' stroke-width='4'>?</text>"
BOOK_COLORS = ["#FF6B6B", "#7FB3FF", "#C8FF4D", "#FFD27A", "#B388FF", "#9BF6FF"]


def book(c):
    return f"<rect x='-60' y='-12' width='120' height='24' rx='4' fill='{c}' stroke='{INK}' stroke-width='4'/>"


DESK = (f"<g stroke='{INK}' stroke-width='6'><rect x='-150' y='-10' width='300' height='20' rx='6' fill='#6B4A3A'/>"
        f"<rect x='-140' y='10' width='16' height='120' fill='#6B4A3A'/><rect x='124' y='10' width='16' height='120' fill='#6B4A3A'/></g>")
STAR = f"<circle r='9' fill='#FFE9A8'/><circle r='22' fill='#FFE9A8' opacity='.25'/>"
BIGSTAR = f"<circle r='13' fill='#F4F1FF'/><circle r='34' fill='#9BF6FF' opacity='.3'/>"
HILL = f"<path d='M0 960 L0 800 Q270 700 540 800 L540 960 Z' fill='#E8F1FF' stroke='{INK}' stroke-width='6'/>"
AXIS = (f"<path d='M0 0 L0 -220' stroke='#FFD27A' stroke-width='6' stroke-dasharray='16 10'/>"
        f"<path d='M-14 -206 L0 -232 L14 -206 Z' fill='#FFD27A' stroke='{INK}' stroke-width='3'/>")
TOPRING = "<ellipse cx='0' cy='0' rx='90' ry='24' fill='none' stroke='#9BF6FF' stroke-width='4' stroke-dasharray='10 10' opacity='.8'/>"
SPINTOP = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><path d='M-50 -20 L50 -20 L0 60 Z' fill='#FF6B6B'/>"
           f"<ellipse cx='0' cy='-20' rx='50' ry='14' fill='#FFB547'/><rect x='-5' y='-60' width='10' height='40' fill='#6B4A3A'/></g>")


def label(t, size=26, color="#F4F1FF"):
    return f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='{size}' fill='{color}' stroke='{INK}' stroke-width='3' paint-order='stroke'>{t}</text>"


# Niagara: high river on the left, falls, low river on the right
CLIFF = (f"<path d='M0 560 L300 560 L300 960 L0 960 Z' fill='#7A6A58' stroke='{INK}' stroke-width='6'/>"
         f"<path d='M0 545 L300 545 L300 575 L0 575 Z' fill='#5B9BFF' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M300 820 L540 820 L540 960 L300 960 Z' fill='#5B9BFF' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M0 545 L0 500 Q60 480 120 505 L120 545 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='5'/>")
WATER = ("<rect x='-30' y='-130' width='60' height='260' fill='#9BF6FF' stroke='#141218' stroke-width='5'/>"
         + "".join(f"<path d='M{-18 + 12*i} -120 L{-18 + 12*i} 120' stroke='#E8FBFF' stroke-width='4' stroke-dasharray='20 16'/>" for i in range(4)))
DRYROCK = ("<path d='M-24 -130 L-30 130 L30 130 L18 -130 Z' fill='#6A5A48' stroke='#141218' stroke-width='5'/>"
           "<path d='M-10 -60 L6 -40 M-4 20 L12 40' stroke='#4A3E32' stroke-width='4'/>")
PROFILE = (f"<path d='M0 0 L0 300 L-640 300 L-640 0 Z' fill='#7A6A58' stroke='{INK}' stroke-width='6'/>"
           f"<path d='M-640 -12 L0 -12 L0 4 L-640 4 Z' fill='#5B9BFF'/>")
LAKE = (f"<path d='M400 590 Q470 570 540 590 L540 620 L400 620 Z' fill='#5B9BFF' stroke='{INK}' stroke-width='5'/>")
ARROW = (f"<path d='M0 0 L130 0' stroke='#C8FF4D' stroke-width='7' stroke-dasharray='16 10'/>"
         f"<path d='M126 -16 L150 0 L126 16 Z' fill='#C8FF4D' stroke='{INK}' stroke-width='3'/>")
# Orion
ORION_PTS = {"bet": (190, 360), "bel": (350, 370), "b1": (245, 540), "b2": (275, 530), "b3": (305, 520),
             "sai": (210, 700), "rig": (370, 690), "head": (270, 300)}
ORION_LINES = [("bet", "b1"), ("bel", "b3"), ("b1", "b2"), ("b2", "b3"), ("b1", "sai"), ("b3", "rig"), ("bet", "head"), ("bel", "head")]
ORION = ("".join(f"<path d='M{ORION_PTS[a][0]} {ORION_PTS[a][1]} L{ORION_PTS[b][0]} {ORION_PTS[b][1]}' stroke='#9BF6FF' stroke-width='3' opacity='.55'/>" for a, b in ORION_LINES)
         + "".join(f"<circle cx='{x}' cy='{y}' r='7' fill='#F4F1FF'/>" for k, (x, y) in ORION_PTS.items() if k != "bet"))
BETEL = f"<circle r='16' fill='#FF6B6B' stroke='{INK}' stroke-width='3'/><circle r='34' fill='#FF6B6B' opacity='.3'/>"
BOOM = (f"<circle r='70' fill='#FFFFFF'/><circle r='130' fill='#FFE9A8' opacity='.5'/><circle r='220' fill='#9BF6FF' opacity='.18'/>"
        + "".join(f"<path d='M0 0 L{260*math.cos(a*math.pi/6):.0f} {260*math.sin(a*math.pi/6):.0f}' stroke='#F4F1FF' stroke-width='6' opacity='.5'/>" for a in range(12)))
SHADOW = "<path d='M0 0 L-60 6 L-360 40 L-360 20 L-60 -4 Z' fill='#0A0A12' opacity='.7'/>"
FIRE = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><path d='M-30 0 Q-40 -50 0 -90 Q40 -50 30 0 Z' fill='#FF6B6B'/>"
        f"<path d='M-16 0 Q-20 -30 0 -56 Q20 -30 16 0 Z' fill='#FFD27A'/>"
        f"<rect x='-50' y='-6' width='100' height='14' rx='6' fill='#6B4A3A'/></g>")
COMPASS = (f"<circle r='130' fill='#F4F1FF' stroke='{INK}' stroke-width='8'/><circle r='112' fill='none' stroke='#C9C4D9' stroke-width='4'/>"
           + f"<text x='0' y='-76' text-anchor='middle' {FONT} font-size='40' fill='{INK}'>N</text>"
           + f"<text x='0' y='106' text-anchor='middle' {FONT} font-size='40' fill='{INK}'>S</text>"
           + f"<text x='-92' y='14' text-anchor='middle' {FONT} font-size='34' fill='{INK}'>W</text>"
           + f"<text x='92' y='14' text-anchor='middle' {FONT} font-size='34' fill='{INK}'>E</text>")
NEEDLE = (f"<path d='M0 -96 L16 0 L-16 0 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/>"
          f"<path d='M0 96 L16 0 L-16 0 Z' fill='#5B6C8F' stroke='{INK}' stroke-width='4'/><circle r='10' fill='{INK}'/>")
FIELD = "".join(f"<ellipse cx='{s*(60+28*i)}' cy='0' rx='{60+28*i}' ry='{110+40*i}' fill='none' stroke='#B388FF' stroke-width='4' opacity='.7'/>"
                for i in range(3) for s in (-1, 1))
CLOCK = (f"<circle r='70' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
         + "".join(f"<path d='M{60*math.cos(a*math.pi/6):.0f} {60*math.sin(a*math.pi/6):.0f} L{50*math.cos(a*math.pi/6):.0f} {50*math.sin(a*math.pi/6):.0f}' stroke='{INK}' stroke-width='4'/>" for a in range(12)))
HAND_ = f"<path d='M0 6 L0 -54' stroke='#FF6B6B' stroke-width='6' stroke-linecap='round'/><circle r='7' fill='{INK}'/>"
SIGNPOST = (f"<rect x='-6' y='-120' width='12' height='120' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
            f"<g stroke='{INK}' stroke-width='5'><rect x='-100' y='-170' width='200' height='56' rx='10' fill='#FFD27A'/></g>"
            f"<text x='0' y='-132' text-anchor='middle' {FONT} font-size='22' fill='{INK}'>NIAGARA FALLS</text>")


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def ttl(at, until, text, small=None, color="#FFD27A", size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def marker(at, until, text, label="YEAR", color="#9BF6FF", **kw):
    d = {"type": "marker", "at": at, "until": until, "label": label, "text": text, "color": color}
    d.update(kw)
    return d


def globe_scene(pfx, start=None, transition="none", kids=False):
    s = {"bg": "void", "camera": "push", "transition": transition,
         "fx": ["stars", {"type": "rays", "x": 270, "y": 640, "spin": 10, "opacity": 0.12, "color": "#9BF6FF"}],
         "objects": [{"id": f"{pfx}g", "x": 270, "y": 640, "svg": GLOBE, "anim": {"spin": 40}},
                     {"id": f"{pfx}o", "x": 270, "y": 640, "svg": ORBITERS, "anim": {"spin": 160}}],
         "actors": [hero(270, 522, 0.5, pose="cheer" if kids else "idle", face="happy", shadow=False)]}
    if kids:
        for i, dx in enumerate((-58, -36, 36, 58)):
            y = 640 - math.sqrt(120 ** 2 - dx ** 2) + 2
            s["actors"].append({"id": f"{pfx}k{i}", "char": "extra", "shirt": ["#FFD27A", "#C8FF4D", "#FF6B6B", "#B388FF"][i],
                                "x": 270 + dx, "y": round(y), "scale": 0.3, "rot": round(math.degrees(math.asin(dx / 120))),
                                "pose": "wave", "face": "happy", "shadow": False, "flip": dx > 0})
    if start:
        s["start"] = start
    return s


scenes = [
    # 1. Opening: tiny you on a spinning Earth, Sun and Moon whipping around.
    globe_scene("s1"),
    # 2. Calendar pages fly off; you stay the same.
    {"start": "You never get sick", "bg": "warm_interior", "camera": "push", "transition": "zoom",
     "fx": [{"type": "dust", "n": 14, "color": "#FFE9A8"}],
     "objects": [{"id": f"s2p{i}", "x": 400, "y": 560, "svg": page(n), "scale": 0.9, "front": True,
                  "keys": [{"at": f"You never get sick+{0.6*i:.2f}", "x": 400 + 260 * (1 if i % 2 else -1) * 0.6, "y": 300 - 40 * i,
                            "rot": 140 * (1 if i % 2 else -1), "opacity": 0, "dur": 1.0, "ease": "in"}]}
                 for i, n in enumerate(["MON", "TUE", "WED", "THU", "FRI", "SAT"])]
     + [{"id": "s2q", "x": 400, "y": 560, "svg": page("SUN"), "scale": 0.9}],
     "actors": [hero(170, 812, 1.25, pose="idle", face="smug",
                     keys=[{"at": "you never get old", "pose": "shrug", "face": "happy", "dur": 0.2},
                           {"at": "you're awake", "pose": "cheer", "face": "happy", "dur": 0.2}])]},
    # 3. Open loop: tiny you in a pulse ring, everyone's question marks.
    {"start": "And by the end", "bg": "void", "camera": "reveal", "cx": 270, "cy": 700, "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 700, "r": 40, "period": 1.2, "color": "#FFD27A"}, {"type": "dust", "n": 14}],
     "objects": [{"id": f"s3q{i}", "x": 110 + 105 * i, "y": 460 - 30 * (i % 2), "svg": QMARK, "scale": 0.8,
                  "anim": {"bob": 10, "period": 0.9 + 0.15 * i}} for i, _ in enumerate(range(4))],
     "actors": [hero(270, 790, 0.8, pose="idle", face="worried", shadow=False)]},
    # 4. Year 100: your friends fade out around you.
    {"start": "Year one hundred", "bg": "dusk", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "embers", "n": 12, "color": "#FFE9A8"}],
     "actors": [{"id": f"f{i}", "char": c, "x": x, "y": 815, "scale": 1.0, "pose": "wave", "face": "happy", "flip": x > 270,
                 "keys": [{"at": f"Everyone you grew up+{0.5*i:.2f}", "opacity": 0, "dur": 0.8}]}
                for i, (c, x) in enumerate([("mia", 90), ("leo", 420), ("extra", 470)])]
     + [hero(250, 815, 1.15, pose="idle", face="neutral",
             keys=[{"at": "is gone", "pose": "slump", "face": "sad", "dur": 0.5}])]},
    # 5. New life after new life: walking through the city with a suitcase.
    {"start": "so you start a new life", "bg": "city_day", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.6, "y0": 120}],
     "objects": [{"id": "s5s", "x": 0, "y": 0, "svg": SUITCASE, "front": True, "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": 18}]}]
     + [{"id": f"s5b{i}", "x": 140 + 130 * i, "y": 470, "svg": badge(f"LIFE #{i+2}", c), "opacity": 0, "scale": 0.8,
         "keys": [{"at": a, "opacity": 1, "y": 450, "dur": 0.2, "ease": "back"}], "anim": {"bob": 5, "period": 1.0}}
        for i, (a, c) in enumerate([("start a new life", "#C8FF4D"), ("then another", "#9BF6FF"), ("then another#2", "#FFD27A")])],
     "actors": [hero(40, 815, 1.05, pose="walk_a", face="determined",
                     keys=[{"at": "so you start", "x": 430, "dur": 4.0, "cycle": "walk", "ease": "linear"}])]},
    # 6. Year 1,000: the future crowd talks in glyphs, you shrug.
    {"start": "Year one thousand", "bg": "future_city", "camera": "drift", "transition": "zoom",
     "fx": [{"type": "embers", "n": 14, "color": "#B388FF"}],
     "objects": [{"id": "s6a", "x": 120, "y": 470, "svg": bubble("ŽØ ҂ẞ ∆ʘ?", 40), "scale": 0.75, "anim": {"bob": 6, "flicker": 0.2, "period": 0.5}},
                 {"id": "s6b", "x": 410, "y": 440, "svg": bubble("ʘΞ ЖΔ!", 44), "scale": 0.7, "anim": {"bob": 6, "period": 0.7}}],
     "actors": [{"id": "c1", "char": "extra", "shirt": "#B388FF", "x": 80, "y": 815, "scale": 1.0, "pose": "point", "face": "happy"},
                {"id": "c2", "char": "extra", "shirt": "#9BF6FF", "x": 450, "y": 815, "scale": 1.0, "flip": True, "pose": "wave", "face": "happy"},
                hero(270, 815, 1.05, pose="idle", face="neutral",
                     keys=[{"at": "barely follow", "pose": "shrug", "face": "worried", "dur": 0.2}])]},
    # 7. A thousand years ago: an Old English scroll floating in the dark (no hero).
    {"start": "the same way English", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.16, "color": "#FFB547"}, {"type": "embers", "n": 14, "color": "#FFB547"}],
     "objects": [{"id": "s7s", "x": 270, "y": 560, "svg": SCROLL, "scale": 1.5, "anim": {"bob": 8, "sway": 3, "period": 2.0}},
                 {"id": "s7q", "x": 430, "y": 420, "svg": QMARK, "scale": 0.8, "opacity": 0,
                  "keys": [{"at": "sounds like gibberish", "opacity": 1, "dur": 0.2, "ease": "back"}], "anim": {"bob": 8, "period": 0.8}}]},
    # 8. Learning: books stack up, bubbles in many scripts multiply.
    {"start": "So you learn it", "bg": "cool_interior", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 10}],
     "props": f"<g transform='translate(330 690)'>{DESK}</g>",
     "objects": [{"id": f"s8k{i}", "x": 330, "y": 668 - 24 * i, "svg": book(BOOK_COLORS[i % 6]), "opacity": 0, "rot": (-4 if i % 2 else 4),
                  "keys": [{"at": f"Then you learn forty+{0.25*i:.2f}", "opacity": 1, "dur": 0.15, "ease": "back"}]} for i in range(7)]
     + [{"id": f"s8w{i}", "x": 90 + 90 * (i % 5), "y": 440 + 50 * (i // 5), "svg": bubble(w, 44), "scale": 0.42, "opacity": 0,
         "keys": [{"at": f"Then you learn forty+{0.2*i:.2f}", "opacity": 1, "dur": 0.15, "ease": "back"}], "anim": {"bob": 5, "period": 0.8 + 0.1 * i}}
        for i, w in enumerate(["HOLA", "你好", "СЛАВА", "MERHABA", "ЖΔ!", "سلام", "こんにちは", "JAMBO"])],
     "actors": [hero(150, 812, 1.15, pose="think", face="focused",
                     keys=[{"at": "Then you learn forty", "pose": "cheer", "face": "happy", "dur": 0.2}])]},
    # 9. Year 12,000: tiny you on a snowy hill, the North Star slides away.
    {"start": "Year twelve thousand", "bg": "snow", "camera": "tilt_up", "from_y": 640, "to_y": 420, "zoom": 1.2, "transition": "zoom",
     "fx": ["stars", {"type": "snow", "n": 30}],
     "objects": [{"id": "s9p", "x": 270, "y": 230, "svg": BIGSTAR, "anim": {"pulse": 0.15, "period": 1.2},
                  "keys": [{"at": "has moved", "x": 400, "y": 300, "dur": 1.4, "ease": "inout"}]},
                 {"id": "s9l", "x": 270, "y": 190, "svg": label("NORTH STAR", 22, "#9BF6FF"), "front": True,
                  "keys": [{"at": "has moved", "x": 400, "y": 260, "dur": 1.4, "ease": "inout"}]}],
     "actors": [hero(250, 810, 0.75, pose="point", face="shocked", look=0.4)]},
    # 10. The wobble: a tilted Earth whose axis traces a circle like a spinning top; Vega lights up (no hero).
    {"start": "Earth wobbles", "bg": "void", "camera": "pull", "transition": "cut",
     "fx": [{"type": "stars", "n": 60}],
     "objects": [{"id": "s10r", "x": 270, "y": 420, "svg": TOPRING},
                 {"id": "s10e", "x": 270, "y": 640, "svg": GLOBE, "scale": 0.9, "rot": 23, "anim": {"spin": 30}},
                 {"id": "s10a", "x": 270, "y": 640, "svg": AXIS, "anim": {"sway": 22, "period": 2.4}},
                 {"id": "s10t", "x": 460, "y": 780, "svg": SPINTOP, "scale": 0.8, "anim": {"sway": 14, "period": 0.5}},
                 {"id": "s10v", "x": 270, "y": 330, "svg": BIGSTAR, "scale": 1.4, "opacity": 0, "front": True,
                  "keys": [{"at": "called Vega", "opacity": 1, "dur": 0.3, "ease": "back", "sfx": "chime"}],
                  "anim": {"pulse": 0.2, "period": 0.9}}]},
    # 11. Year 50,000: you lead a long line of great-great-grandkids.
    {"start": "Year fifty thousand", "bg": "day_park", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.6, "y0": 120}],
     "actors": [hero(80, 815, 1.0, pose="walk_a", face="happy",
                     keys=[{"at": "Year fifty thousand", "x": 470, "dur": 5.0, "cycle": "walk", "ease": "linear"}])]
     + [{"id": f"g{i}", "char": "extra", "shirt": c, "x": 40 - 48 * i, "y": 815, "scale": 0.55, "pose": "walk_a",
         "keys": [{"at": "Year fifty thousand", "x": 420 - 48 * i, "dur": 5.0, "cycle": "walk", "ease": "linear"}]}
        for i, c in enumerate(["#FF6B6B", "#FFD27A", "#7FB3FF", "#C8FF4D", "#F4F1FF", "#B388FF", "#FFB547", "#9BF6FF"])]},
    # 12. Niagara Falls... and then the water is gone (no hero).
    {"start": "Except it's gone", "bg": "dusk", "camera": "zoom_in", "zoom": 1.2, "cx": 300, "cy": 660, "transition": "cut",
     "props": CLIFF,
     "fx": [{"type": "dust", "n": 16, "color": "#C9C4D9"}],
     "objects": [{"id": "s12d", "x": 318, "y": 690, "svg": DRYROCK},
                 {"id": "s12w", "x": 318, "y": 690, "svg": WATER, "front": True, "anim": {"flicker": 0.15, "period": 0.15},
                  "keys": [{"at": "Except it's gone+0.2", "opacity": 0, "y": 760, "dur": 0.5, "stop_anim": True}]},
                 {"id": "s12s", "x": 150, "y": 600, "svg": SIGNPOST, "scale": 0.9, "anim": {"sway": 3, "period": 2.0}}]},
    # 13. The falls eat backwards toward Lake Erie (diagram, no hero).
    {"start": "The falls eat", "bg": "void", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "stars", "n": 30}],
     "props": "<path d='M0 620 L540 620 L540 960 L0 960 Z' fill='#5E5040' stroke='#141218' stroke-width='6'/>" + LAKE
              + f"<g transform='translate(470 670)'>{label('LAKE ERIE', 24, '#9BF6FF')}</g>",
     "objects": [{"id": "s13c", "x": 140, "y": 600, "svg": PROFILE,
                  "keys": [{"at": "a little every year", "x": 400, "dur": 5.0, "ease": "inout"}]},
                 {"id": "s13a", "x": 150, "y": 540, "svg": ARROW, "anim": {"pulse": 0.08, "period": 0.6},
                  "keys": [{"at": "a little every year", "x": 250, "dur": 5.0, "ease": "inout"}]}]},
    # 14. Year 100,000: Orion, Betelgeuse swells and explodes (no hero).
    {"start": "Year one hundred thousand", "bg": "space", "camera": "zoom_in", "zoom": 1.3, "cx": 210, "cy": 400, "transition": "zoom",
     "fx": [{"type": "stars", "n": 50}],
     "props": ORION,
     "objects": [{"id": "s14b", "x": 190, "y": 360, "svg": BETEL, "anim": {"pulse": 0.18, "period": 0.8},
                  "keys": [{"at": "the giant red star", "scale": 1.6, "dur": 1.2},
                           {"at": "explode", "opacity": 0, "dur": 0.1}]},
                 {"id": "s14x", "x": 190, "y": 360, "svg": BOOM, "opacity": 0, "scale": 0.2, "front": True,
                  "keys": [{"at": "explode", "opacity": 1, "scale": 1.3, "dur": 0.4, "ease": "out", "sfx": "boom"}],
                  "anim": {"spin": 20}}]},
    # 15. Shadows at midnight: you in the forest under the new light.
    {"start": "so bright it cast", "bg": "forest", "camera": "push", "transition": "flash",
     "fx": [{"type": "rays", "x": 440, "y": 120, "spin": 6, "opacity": 0.25, "color": "#F4F1FF"}, {"type": "dust", "n": 12, "color": "#F4F1FF"}],
     "objects": [{"id": "s15l", "x": 440, "y": 120, "svg": BOOM, "scale": 0.35, "anim": {"pulse": 0.1, "period": 1.0}}],
     "props": f"<g transform='translate(300 822)'>{SHADOW}</g>",
     "actors": [hero(300, 820, 1.1, pose="point", face="shocked", look=0.5, flip=False)]},
    # 16. Year 300,000: the first humans around a campfire (no hero).
    {"start": "Year three hundred thousand", "bg": "desert", "camera": "pan_left", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "embers", "n": 22, "color": "#FFB547"}],
     "objects": [{"id": "s16f", "x": 270, "y": 832, "svg": FIRE, "front": True, "anim": {"flicker": 0.3, "pulse": 0.08, "period": 0.3}}],
     "actors": [{"id": f"p{i}", "char": "extra", "shirt": "#A0785A", "x": x, "y": 830, "scale": 0.95, "pose": p, "face": "neutral", "flip": x > 270}
                for i, (x, p) in enumerate([(110, "sit"), (180, "crouch"), (380, "sit"), (450, "point")])]},
    # 17. You've outlived the whole species: closeup, compare card.
    {"start": "You've now lived longer", "bg": "void", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 12, "opacity": 0.18, "color": "#FFD27A"}, {"type": "pulse", "x": 270, "y": 600, "r": 60, "period": 1.0}],
     "actors": [hero(270, 790, 1.2, pose="idle", face="shocked", shadow=False)]},
    # 18. Year 700,000: a compass needle spins wildly, then points south (no hero).
    {"start": "Year seven hundred thousand", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 600, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 140, "period": 1.4, "color": "#B388FF"}, {"type": "dust", "n": 12}],
     "objects": [{"id": "s18c", "x": 270, "y": 600, "svg": COMPASS, "scale": 1.2},
                 {"id": "s18n", "x": 270, "y": 600, "svg": NEEDLE, "scale": 1.2, "anim": {"spin": 540},
                  "keys": [{"at": "points south", "opacity": 0, "dur": 0.05, "stop_anim": True}]},
                 {"id": "s18m", "x": 270, "y": 600, "svg": NEEDLE, "scale": 1.2, "rot": 180, "opacity": 0,
                  "keys": [{"at": "points south", "opacity": 1, "dur": 0.05, "sfx": "click"}], "anim": {"sway": 4, "period": 0.4}}]},
    # 19. The magnetic field flips: N and S swap on a glowing Earth (no hero).
    {"start": "because the planet's magnetic", "bg": "earth_orbit", "camera": "drift", "transition": "cut",
     "fx": ["stars", "glitch"],
     "objects": [{"id": "s19f", "x": 270, "y": 520, "svg": FIELD, "anim": {"pulse": 0.06, "period": 1.0}},
                 {"id": "s19e", "x": 270, "y": 520, "svg": GLOBE, "scale": 0.8, "anim": {"spin": 30}},
                 {"id": "s19n", "x": 270, "y": 360, "svg": label("N", 48, "#FF6B6B"), "front": True,
                  "keys": [{"at": "flips over", "y": 700, "dur": 0.6, "ease": "inout"}]},
                 {"id": "s19s", "x": 270, "y": 700, "svg": label("S", 48, "#7FB3FF"), "front": True,
                  "keys": [{"at": "flips over", "y": 360, "dur": 0.6, "ease": "inout"}]}]},
    # 20. Year 1,000,000: the Sun crawls across a long day (no hero).
    {"start": "Year one million", "bg": "sky", "camera": "tilt_down", "from_y": 380, "to_y": 560, "zoom": 1.2, "transition": "flash",
     "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.7, "y0": 300}],
     "objects": [{"id": "s20s", "x": 90, "y": 360, "svg": SUN, "scale": 1.6, "anim": {"pulse": 0.05, "period": 1.5},
                  "keys": [{"at": "Earth's spin keeps", "x": 260, "y": 300, "dur": 6.0, "ease": "linear"}]},
                 {"id": "s20c", "x": 270, "y": 640, "svg": CLOCK, "scale": 1.3},
                 {"id": "s20h", "x": 270, "y": 640, "svg": HAND_, "scale": 1.3, "anim": {"spin": 240},
                  "keys": [{"at": "twenty seconds", "stop_anim": True}]}]},
    # 21. People stare: taller future humans point at you in the street.
    {"start": "And people stare", "bg": "future_city", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "embers", "n": 12, "color": "#9BF6FF"}],
     "actors": [{"id": f"u{i}", "char": "extra", "shirt": c, "x": x, "y": 815, "scale": 1.3, "pose": p, "face": "shocked", "flip": x > 270}
                for i, (x, c, p) in enumerate([(80, "#9BF6FF", "point"), (450, "#B388FF", "point"), (390, "#C8FF4D", "think")])]
     + [hero(250, 815, 0.95, pose="idle", face="worried",
             keys=[{"at": "humans look just", "pose": "shrug", "face": "worried", "dur": 0.3}])]},
    # 22. The last original: reveal on you.
    {"start": "and you're the last original", "bg": "night_city", "camera": "reveal", "focus": "hero", "zoom": 2.4, "transition": "cut",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 640, "r": 60, "period": 1.6, "color": "#FFD27A"}],
     "actors": [hero(270, 815, 1.15, pose="idle", face="sad",
                     keys=[{"at": "last original one", "face": "smug", "pose": "shrug", "dur": 0.4}])]},
    # 23. Loop: the opening globe, now with school kids waving next to you.
    globe_scene("s23", start="School trips", transition="zoom", kids=True),
]

hud = [
    ttl(0.05, "You never get sick", "1,000,000 YEARS?", small="WHAT IF YOU LIVED", color="#9BF6FF", size=80, top=150, captions=False),
    marker("Year one hundred", "Everyone you grew up", "100"),
    marker("Year one thousand", "people speak", "1,000"),
    ttl("Then you learn forty", "Year twelve thousand", "40 LANGUAGES", color="#C8FF4D", size=84),
    marker("Year twelve thousand", "You look up", "12,000"),
    ttl("called Vega", "Year fifty thousand", "VEGA", small="THE NEW NORTH STAR", color="#9BF6FF", size=104),
    marker("Year fifty thousand", "you take your", "50,000"),
    ttl("and scientists expect", "Year one hundred thousand", "LAKE ERIE", small="NIAGARA REACHES", sub="IN ~50,000 YEARS", color="#C8FF4D", size=84),
    marker("Year one hundred thousand", "Somewhere along", "100,000", color="#FFB547"),
    ttl("explode", "Year three hundred thousand", "BETELGEUSE", small="SUPERNOVA", color="#FF6B6B", size=84),
    marker("Year three hundred thousand", "Here's the number", "300,000", color="#FFB547"),
    {"type": "compare", "at": "You've now lived longer", "until": "Year seven hundred thousand", "label": "YEARS ALIVE · COMPARE",
     "a": ["All of humanity", "300,000", 0.3], "b": ["You", "1,000,000", 1.0]},
    marker("Year seven hundred thousand", "One morning", "700,000", color="#B388FF"),
    marker("Year one million", "Even the day", "1,000,000", color="#C8FF4D", size=88),
    ttl("about twenty seconds", "And people stare", "+20 SECONDS", small="EVERY DAY IS NOW", color="#FFD27A", size=90),
    ttl("the last original", "School trips", "LAST ORIGINAL HUMAN", color="#FFD27A", size=60),
]

ep.update({
    "ep": 63,
    "voiceover": "voiceover.wav",
    "accent": "#9BF6FF",
    "show_ep": False,
    "thumbnail": "explode+0.35",
    "highlights": {"a million years": "amber", "forty more": "green", "Vega": "green", "Lake Erie": "green",
                   "Betelgeuse": "amber", "our entire species": "amber", "points south": "green",
                   "twenty seconds": "green", "last original": "amber"},
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/ominosity.mp3", "at": "Year one hundred thousand"},
              {"track": "music/home.mp3", "at": "And people stare"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "Except it's gone+0.2", "amp": 12, "dur": 0.4},
               {"at": "explode", "amp": 16, "dur": 0.6},
               {"at": "flips over", "amp": 10, "dur": 0.4, "sfx": "glitch"}],
    "flashes": [{"at": "explode", "dur": 0.18, "color": "#fff"},
                {"at": "Year one million", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
