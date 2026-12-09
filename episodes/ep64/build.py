import json
import math
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"

# --- props -----------------------------------------------------------------
# A handshake: blue sleeve from the left (you), amber sleeve from the right (them).
HANDSHAKE = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
             f"<rect x='-250' y='-34' width='190' height='68' rx='18' fill='#5B9BFF'/>"
             f"<rect x='60' y='-34' width='190' height='68' rx='18' fill='#FFB547'/>"
             f"<path d='M-70 -40 Q0 -70 70 -40 L70 40 Q0 66 -70 40 Z' fill='#F4F1FF'/>"
             f"<path d='M-36 -46 L-36 44 M-6 -52 L-6 52 M24 -48 L24 48' stroke-width='5' fill='none'/>"
             f"<path d='M-70 -40 Q-20 -10 30 -30' stroke-width='5' fill='none'/></g>")
GLOWRING = "<circle r='120' fill='#FFD27A' opacity='.22'/><circle r='70' fill='#FFE9A8' opacity='.3'/>"


def hand(color="#C9C4D9"):
    return (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
            f"<rect x='-22' y='30' width='44' height='70' rx='10' fill='{color}'/>"
            f"<path d='M-30 30 L-30 -20 Q-30 -34 -18 -34 L-18 -60 Q-18 -72 -8 -72 Q2 -72 2 -60 L2 -66 Q2 -78 12 -78 Q22 -78 22 -66 "
            f"L22 -56 Q22 -66 32 -64 Q40 -62 40 -50 L40 20 Q40 34 28 34 L-22 34 Z' fill='#F4F1FF'/></g>")


TINYHAND = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
            f"<path d='M-20 20 L-20 -8 Q-20 -18 -12 -18 L-12 -32 Q-6 -40 0 -32 L0 -36 Q6 -44 12 -36 L12 -30 Q20 -34 22 -24 L22 14 Q22 22 14 22 Z' fill='#FFC9C9'/></g>")
ORB = "<circle r='16' fill='#C8FF4D' stroke='#141218' stroke-width='4'/><circle r='30' fill='#C8FF4D' opacity='.3'/>"
PIANO = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
         f"<rect x='-150' y='-120' width='300' height='150' rx='10' fill='#3A2E44'/>"
         f"<rect x='-140' y='0' width='280' height='40' fill='#F4F1FF'/>"
         + "".join(f"<path d='M{-140 + 28*i} 0 L{-140 + 28*i} 40' stroke-width='3'/>" for i in range(1, 10))
         + "".join(f"<rect x='{-122 + 28*i}' y='0' width='14' height='24' fill='{INK}' stroke-width='2'/>" for i in (0, 1, 3, 4, 5, 7, 8))
         + f"<rect x='-140' y='40' width='16' height='110' fill='#3A2E44'/><rect x='124' y='40' width='16' height='110' fill='#3A2E44'/></g>")
NOTE = (f"<g stroke='{INK}' stroke-width='4'><ellipse cx='-8' cy='14' rx='13' ry='10' fill='#FFD27A'/>"
        f"<path d='M4 12 L4 -30 L22 -22' fill='none' stroke-width='5'/></g>")
BRAIN = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
         f"<path d='M-150 20 Q-170 -70 -100 -110 Q-60 -160 0 -130 Q60 -165 110 -110 Q175 -70 150 20 Q150 90 70 100 Q0 125 -70 100 Q-150 90 -150 20 Z' fill='#FF9EC4'/>"
         f"<path d='M0 -130 L0 110' stroke-width='5' fill='none'/>"
         f"<path d='M-110 -60 Q-70 -40 -90 0 M-60 40 Q-20 20 -40 -30 M60 -70 Q100 -40 70 0 M110 40 Q70 30 90 70' stroke-width='5' fill='none'/></g>")


def paths(color="#C8FF4D", n=6, seed=1):
    out = ""
    for i in range(n):
        a = (i * 137 + seed * 31) % 360
        r = 90 + (i * 23) % 50
        x, y = r * math.cos(math.radians(a)), r * 0.7 * math.sin(math.radians(a))
        out += f"<path d='M0 0 Q{x*0.4:.0f} {y*1.2:.0f} {x:.0f} {y:.0f}' stroke='{color}' stroke-width='5' fill='none' stroke-linecap='round'/>"
        out += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='8' fill='{color}'/>"
    return out


# A nerve wire, before and after its coating
WIRE = f"<path d='M-230 0 L230 0' stroke='#F4F1FF' stroke-width='10' stroke-linecap='round'/>"
COAT = "".join(f"<rect x='{-220 + 56*i}' y='-22' width='44' height='44' rx='20' fill='#FFE9A8' stroke='{INK}' stroke-width='5'/>" for i in range(8))
SPARK = "<circle r='12' fill='#C8FF4D'/><circle r='26' fill='#C8FF4D' opacity='.35'/>"
CLOCK = (f"<circle r='80' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
         + "".join(f"<path d='M{68*math.cos(a*math.pi/6):.0f} {68*math.sin(a*math.pi/6):.0f} L{56*math.cos(a*math.pi/6):.0f} {56*math.sin(a*math.pi/6):.0f}' stroke='{INK}' stroke-width='4'/>" for a in range(12)))
CLOCKHAND = f"<path d='M0 6 L0 -60' stroke='#FF6B6B' stroke-width='7' stroke-linecap='round'/><circle r='8' fill='{INK}'/>"
VIOLIN = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
          f"<path d='M0 -70 Q30 -70 30 -40 Q22 -20 32 0 Q44 40 0 70 Q-44 40 -32 0 Q-22 -20 -30 -40 Q-30 -70 0 -70 Z' fill='#C0703D'/>"
          f"<rect x='-6' y='-150' width='12' height='90' fill='#6B4A3A'/></g>")
HOOP = (f"<g stroke='{INK}' stroke-width='6'><rect x='-8' y='0' width='16' height='330' fill='#8A8F99'/>"
        f"<rect x='-70' y='-90' width='110' height='80' rx='6' fill='#F4F1FF'/>"
        f"<path d='M-90 -20 L-30 -20' stroke='#FF6B6B' stroke-width='8'/>"
        f"<path d='M-88 -16 L-80 20 L-40 20 L-32 -16' fill='none' stroke='#F4F1FF' stroke-width='4'/></g>")
BALL = (f"<circle r='18' fill='#FF8A3D' stroke='{INK}' stroke-width='4'/>"
        f"<path d='M-18 0 L18 0 M0 -18 L0 18' stroke='{INK}' stroke-width='3'/>")
JET = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
       f"<path d='M-150 0 Q-150 -26 -110 -26 L120 -22 Q170 -14 170 0 Q170 14 120 22 L-110 26 Q-150 26 -150 0 Z' fill='#F4F1FF'/>"
       f"<path d='M-20 -20 L40 -110 L70 -110 L40 -20 Z' fill='#7FB3FF'/><path d='M-20 20 L40 110 L70 110 L40 20 Z' fill='#7FB3FF'/>"
       f"<path d='M-140 -10 L-170 -80 L-140 -80 L-100 -20 Z' fill='#FF6B6B'/>"
       f"<path d='M120 -16 Q150 -12 158 -2 L118 -2 Z' fill='#5B9BFF'/></g>")
BOARD = ("<g stroke='#141218' stroke-width='6'><rect x='-160' y='-160' width='320' height='320' fill='#F4F1FF'/></g>"
         + "".join(f"<rect x='{-160 + 40*c}' y='{-160 + 40*r}' width='40' height='40' fill='#6B4A3A'/>"
                   for r in range(8) for c in range(8) if (r + c) % 2))
PIECE = f"<g stroke='{INK}' stroke-width='4'><circle r='13' fill='#FFD27A'/><rect x='-14' y='10' width='28' height='8' fill='#FFD27A'/></g>"
DPIECE = f"<g stroke='{INK}' stroke-width='4'><circle r='13' fill='#3A2E44'/><rect x='-14' y='10' width='28' height='8' fill='#3A2E44'/></g>"
PATTERN = ("<path d='M-100 100 L-20 20 L60 60 L100 -60 L-60 -100' stroke='#C8FF4D' stroke-width='6' fill='none' stroke-dasharray='14 8'/>"
           "<path d='M-140 -20 L20 -140 L140 20' stroke='#9BF6FF' stroke-width='6' fill='none' stroke-dasharray='14 8'/>")
SLEEPBAG = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
            f"<rect x='-38' y='-120' width='76' height='130' rx='30' fill='#FF6B6B'/>"
            f"<path d='M-38 -96 L38 -96' stroke-width='4'/></g>")
STATION = (f"<g stroke='{INK}' stroke-width='5'><rect x='-60' y='-24' width='120' height='48' rx='10' fill='#C9C4D9'/>"
           f"<rect x='-200' y='-60' width='120' height='120' fill='#3A6FD8'/><rect x='80' y='-60' width='120' height='120' fill='#3A6FD8'/>"
           f"<path d='M-80 0 L-60 0 M60 0 L80 0' stroke-width='8'/></g>")
FLAG_COLORS = [("#FF6B6B", "#F4F1FF"), ("#3FAE6A", "#FFD27A"), ("#5B9BFF", "#F4F1FF"), ("#FFD27A", "#FF6B6B"), ("#B388FF", "#C8FF4D")]


def flag(a, b):
    return (f"<rect x='-3' y='-70' width='6' height='70' fill='#6B4A3A' stroke='{INK}' stroke-width='3'/>"
            f"<g stroke='{INK}' stroke-width='4'><rect x='3' y='-70' width='54' height='36' fill='{a}'/></g>"
            f"<rect x='5' y='-58' width='50' height='12' fill='{b}'/>")


PODIUM = (f"<g stroke='{INK}' stroke-width='6'><rect x='-90' y='0' width='180' height='120' fill='#FFD27A'/></g>"
          f"<text x='0' y='80' text-anchor='middle' {FONT} font-size='64' fill='{INK}'>1</text>")
APP_COLORS = ["#FF6B6B", "#5B9BFF", "#C8FF4D", "#FFD27A", "#B388FF", "#9BF6FF", "#FFB547", "#3FAE6A", "#FF9EC4"]
APP_ICONS = ["♪", "✈", "♞", "✚", "★", "⚽", "☕", "✎", "⚙"]


def app(i):
    return (f"<rect x='-38' y='-38' width='76' height='76' rx='18' fill='{APP_COLORS[i]}' stroke='{INK}' stroke-width='5'/>"
            f"<text x='0' y='16' text-anchor='middle' font-size='44' fill='{INK}'>{APP_ICONS[i]}</text>")


PHONE = (f"<g stroke='{INK}' stroke-width='8'><rect x='-160' y='-280' width='320' height='560' rx='40' fill='#2A2533'/></g>"
         f"<rect x='-140' y='-250' width='280' height='500' rx='20' fill='#3A3448'/>")
BALLOON = (f"<path d='M0 40 Q6 80 -4 120' stroke='{INK}' stroke-width='3' fill='none'/>"
           f"<ellipse cx='0' cy='0' rx='30' ry='38' stroke='{INK}' stroke-width='5'/>")


def balloon(c):
    return BALLOON.replace("stroke-width='5'/>", f"stroke-width='5' fill='{c}'/>")


CAKE = (f"<g stroke='{INK}' stroke-width='5'><rect x='-50' y='-30' width='100' height='50' rx='6' fill='#FF9EC4'/>"
        f"<rect x='-50' y='-30' width='100' height='14' fill='#F4F1FF'/><rect x='-4' y='-56' width='8' height='26' fill='#C8FF4D'/></g>"
        f"<circle cx='0' cy='-64' r='7' fill='#FFD27A'/>")
TABLE = (f"<g stroke='{INK}' stroke-width='6'><rect x='-120' y='-8' width='240' height='16' rx='6' fill='#6B4A3A'/>"
         f"<rect x='-110' y='8' width='14' height='100' fill='#6B4A3A'/><rect x='96' y='8' width='14' height='100' fill='#6B4A3A'/></g>")
BUBBLE = (f"<g stroke='{INK}' stroke-width='5'><rect x='-110' y='-50' width='220' height='100' rx='26' fill='#F4F1FF'/>"
          f"<path d='M-40 46 L-60 84 L-10 46 Z' fill='#F4F1FF'/></g>")


def bubble(t, size=46):
    return BUBBLE + f"<text x='0' y='15' text-anchor='middle' {FONT} font-size='{size}' fill='{INK}'>{t}</text>"


WAVE = "".join(f"<path d='M{-150 + 300*k/1:.0f} 0' />" for k in range(1)) + \
    "<path d='M-160 0 Q-140 -40 -120 0 Q-100 40 -80 0 Q-60 -60 -40 0 Q-20 60 0 0 Q20 -70 40 0 Q60 50 80 0 Q100 -40 120 0 Q140 30 160 0' stroke='#9BF6FF' stroke-width='6' fill='none'/>"
QMARK = f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='90' fill='#FFD27A' stroke='{INK}' stroke-width='4'>?</text>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def extra(i, x, y, scale, shirt, **kw):
    a = {"id": i, "char": "extra", "shirt": shirt, "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def ttl(at, until, text, small=None, color="#FFD27A", size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def shake_scene(pfx, start=None, transition="none", tiny=False):
    s = {"bg": "void", "camera": "push", "transition": transition,
         "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 12, "opacity": 0.16, "color": "#FFD27A"},
                {"type": "pulse", "x": 270, "y": 600, "r": 70, "period": 1.0, "color": "#C8FF4D"}, "stars"],
         "objects": [{"id": f"{pfx}g", "x": 270, "y": 600, "svg": GLOWRING, "anim": {"pulse": 0.15, "period": 0.8}},
                     {"id": f"{pfx}h", "x": 270, "y": 600, "svg": HANDSHAKE, "scale": 1.0,
                      "anim": {"bob": 14, "period": 0.45}}]}
    if start:
        s["start"] = start
    return s


scenes = [
    # 1. Opening: a glowing handshake pumping up and down.
    shake_scene("s1"),
    # 2. You shake a stranger's hand; a green orb jumps from them to your head.
    {"start": "One handshake, one second", "bg": "day_park", "camera": "push", "transition": "zoom",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.6, "y0": 120}],
     "objects": [{"id": "s2o", "x": 360, "y": 560, "svg": ORB, "opacity": 0,
                  "keys": [{"at": "one second", "opacity": 1, "dur": 0.1},
                           {"at": "whatever they can do", "x": 175, "y": 520, "arc": 90, "dur": 0.6, "ease": "inout"},
                           {"at": "now you can do too", "opacity": 0, "scale": 2.5, "dur": 0.3, "sfx": "chime"}]}],
     "actors": [hero(170, 815, 1.2, pose="hold", face="neutral",
                     keys=[{"at": "now you can do too", "pose": "cheer", "face": "happy", "dur": 0.15}]),
                extra("s2x", 370, 815, 1.2, "#FFB547", flip=True, pose="hold", face="happy")]},
    # 3. Open loop: a row of mystery hands bobbing, one is a question mark (no hero).
    {"start": "And the most powerful", "bg": "dusk", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "embers", "n": 14, "color": "#FFE9A8"}],
     "objects": [{"id": f"s3h{i}", "x": 80 + 95 * i, "y": 640, "svg": hand(c), "scale": 0.9,
                  "anim": {"bob": 10, "period": 0.8 + 0.12 * i}}
                 for i, c in enumerate(["#FFB547", "#B388FF", "#9BF6FF", "#3FAE6A"])]
     + [{"id": "s3q", "x": 460, "y": 600, "svg": QMARK, "scale": 1.2, "anim": {"pulse": 0.15, "period": 0.6}}]},
    # 4. Piano teacher: handshake next to the piano.
    {"start": "You start with your piano", "bg": "warm_interior", "camera": "pan_left", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 12, "color": "#FFE9A8"}],
     "props": f"<g transform='translate(400 660)'>{PIANO}</g>",
     "actors": [{"id": "s4t", "char": "mom", "x": 300, "y": 812, "scale": 1.15, "flip": True, "pose": "hold", "face": "happy"},
                hero(130, 812, 1.15, pose="walk_a", face="happy",
                     keys=[{"at": "You start with", "x": 190, "dur": 0.8, "cycle": "walk"},
                           {"at": "piano teacher", "cycle": None, "pose": "hold", "dur": 0.15}])]},
    # 5. You play: notes fly out (hero at the piano).
    {"start": "One shake, you sit down", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "rays", "x": 300, "y": 560, "spin": 10, "opacity": 0.15, "color": "#FFD27A"}],
     "props": f"<g transform='translate(330 660)'>{PIANO}</g>",
     "objects": [{"id": f"s5n{i}", "x": 300 + 40 * (i % 3), "y": 600, "svg": NOTE, "opacity": 0, "front": True,
                  "keys": [{"at": f"your fingers fly+{0.35*i:.2f}", "opacity": 1, "x": 200 + 70 * i, "y": 380 - 20 * (i % 2), "dur": 1.2, "ease": "out"},
                           {"at": f"your fingers fly+{0.35*i + 1.3:.2f}", "opacity": 0, "dur": 0.4}],
                  "anim": {"sway": 14, "period": 0.5}} for i, _ in enumerate(range(5))],
     "actors": [hero(250, 812, 1.15, pose="sit", face="focused",
                     keys=[{"at": "your fingers fly", "face": "happy", "dur": 0.2}])]},
    # 6. Skills live in the brain: a big brain with glowing pathways (no hero).
    {"start": "Because a skill isn't", "bg": "void", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 120, "period": 1.2, "color": "#FF9EC4"}, {"type": "dust", "n": 12}],
     "objects": [{"id": "s6b", "x": 270, "y": 560, "svg": BRAIN, "scale": 1.3, "anim": {"pulse": 0.04, "period": 1.0}},
                 {"id": "s6p", "x": 270, "y": 560, "svg": paths("#C8FF4D", 7, 2), "opacity": 0, "front": True,
                  "keys": [{"at": "as pathways", "opacity": 1, "dur": 0.4}], "anim": {"flicker": 0.3, "period": 0.3}}]},
    # 7. The coating: a wire gets wrapped, sparks race faster (lab, no hero).
    {"start": "Every time you practice", "bg": "lab", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "dust", "n": 10, "color": "#9BF6FF"}],
     "objects": [{"id": "s7w", "x": 270, "y": 600, "svg": WIRE},
                 {"id": "s7c", "x": 270, "y": 600, "svg": COAT, "opacity": 0,
                  "keys": [{"at": "get a coating", "opacity": 1, "dur": 0.5, "ease": "back", "sfx": "pop"}]},
                 {"id": "s7s", "x": 40, "y": 600, "svg": SPARK, "front": True, "anim": {"drift": [220, 0], "flicker": 0.2, "period": 0.2},
                  "keys": [{"at": "fire faster", "stop_anim": True, "x": 500, "dur": 0.4, "ease": "in", "sfx": "swish"}]}]},
    # 8. Thousands of hours: clock hands blur over a violin, in space (no hero).
    {"start": "Top musicians spend", "bg": "space", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "stars", "n": 50}],
     "objects": [{"id": "s8v", "x": 140, "y": 640, "svg": VIOLIN, "rot": -20, "anim": {"sway": 6, "period": 1.2}},
                 {"id": "s8c", "x": 330, "y": 560, "svg": CLOCK, "scale": 1.3},
                 {"id": "s8h", "x": 330, "y": 560, "svg": CLOCKHAND, "scale": 1.3, "anim": {"spin": 900},
                  "keys": [{"at": "You just skipped", "stop_anim": True, "opacity": 0, "dur": 0.1}]},
                 {"id": "s8x", "x": 330, "y": 560, "svg": "<path d='M-90 -90 L90 90 M90 -90 L-90 90' stroke='#FF6B6B' stroke-width='18' stroke-linecap='round'/>",
                  "opacity": 0, "scale": 0.4, "front": True,
                  "keys": [{"at": "You just skipped", "opacity": 1, "scale": 1, "dur": 0.2, "ease": "back", "sfx": "thud"}]}]},
    # 9. Greedy: coach handshake, then every shot swishes.
    {"start": "So you get greedy", "bg": "stadium", "camera": "push", "transition": "zoom",
     "fx": [{"type": "confetti", "n": 10}],
     "props": f"<g transform='translate(450 520)'>{HOOP}</g>",
     "objects": [{"id": "s9b", "x": 0, "y": 0, "svg": BALL, "front": True,
                  "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": -10},
                           {"at": "every shot", "attach": None, "x": 395, "y": 500, "arc": 160, "dur": 0.8, "ease": "linear"},
                           {"at": "swishes", "y": 600, "dur": 0.3, "ease": "in", "sfx": "ding"}]}],
     "actors": [extra("s9c", 80, 812, 1.0, "#3FAE6A", pose="cheer", face="happy",
                      keys=[{"at": "swishes", "pose": "cheer", "face": "shocked", "dur": 0.15}]),
                hero(210, 812, 1.15, pose="hold", face="determined",
                     keys=[{"at": "every shot", "pose": "throw", "face": "happy", "dur": 0.15}])]},
    # 10. The dunk fails: you barely leave the ground.
    {"start": "Then you try to dunk", "bg": "city_day", "camera": "closeup", "focus": "hero", "zoom": 1.5, "focus_y": 650, "transition": "cut",
     "fx": [{"type": "dust", "n": 10}],
     "props": f"<g transform='translate(430 520)'>{HOOP}</g>",
     "objects": [{"id": "s10b", "x": 0, "y": 0, "svg": BALL, "front": True,
                  "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": -16}]}],
     "actors": [hero(300, 815, 1.2, pose="crouch", face="determined",
                     keys=[{"at": "and you barely", "pose": "jump", "lift": 14, "face": "determined", "dur": 0.2},
                           {"at": "leave the ground", "lift": 0, "pose": "slump", "face": "worried", "dur": 0.3},
                           {"at": "not the legs", "pose": "facepalm", "face": "sad", "dur": 0.2}])]},
    # 11. Word spreads: rings of news across the night city (no hero).
    {"start": "Still, word spreads", "bg": "night_city", "camera": "pull", "transition": "whip", "whip_dir": "right",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 700, "r": 100, "period": 0.9, "color": "#C8FF4D"}],
     "objects": [{"id": f"s11b{i}", "x": 110 + 160 * i, "y": 470 + 40 * (i % 2), "svg": bubble(w, 40), "scale": 0.6, "opacity": 0,
                  "keys": [{"at": f"word spreads+{0.25*i:.2f}", "opacity": 1, "dur": 0.15, "ease": "back"}], "anim": {"bob": 6, "period": 0.8 + 0.1 * i}}
                 for i, w in enumerate(["DID YOU", "HEAR?!", "WOW"])]},
    # 12. Landing a jet in a crosswind (no hero).
    {"start": "A pilot shakes", "bg": "sky", "camera": "drift", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 2.2, "opacity": 0.8, "y0": 200}, {"type": "speedlines", "dir": "left", "speed": 1.4, "n": 14}],
     "objects": [{"id": "s12j", "x": 540, "y": 380, "svg": JET, "scale": 0.9, "rot": 12, "anim": {"sway": 6, "period": 0.7},
                  "keys": [{"at": "an hour later", "x": 270, "y": 560, "rot": 4, "dur": 2.0, "ease": "out"},
                           {"at": "in a crosswind", "rot": -6, "y": 620, "dur": 0.8}]}]},
    # 13. Chess: patterns light up across the board (no hero).
    {"start": "A chess champion", "bg": "cool_interior", "camera": "zoom_in", "zoom": 1.3, "cx": 270, "cy": 580, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 580, "r": 90, "period": 1.1, "color": "#9BF6FF"}],
     "objects": [{"id": "s13b", "x": 270, "y": 580, "svg": BOARD, "scale": 0.95}]
     + [{"id": f"s13p{i}", "x": 270 + dx, "y": 580 + dy, "svg": (PIECE if i % 2 else DPIECE), "anim": {"bob": 3, "period": 0.6 + 0.1 * i}}
        for i, (dx, dy) in enumerate([(-100, 100), (-20, 20), (60, 60), (100, -60), (-60, -100), (20, -140), (140, 20)])]
     + [{"id": "s13l", "x": 270, "y": 580, "svg": PATTERN, "opacity": 0, "front": True,
         "keys": [{"at": "in patterns", "opacity": 1, "dur": 0.4}], "anim": {"flicker": 0.3, "period": 0.4}}]},
    # 14. Astronaut: you sleep strapped to the station wall, Earth below.
    {"start": "An astronaut", "bg": "earth_orbit", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": ["stars"],
     "objects": [{"id": "s14s", "x": 270, "y": 330, "svg": STATION, "scale": 0.9, "anim": {"sway": 2, "period": 3.0}},
                 {"id": "s14z", "x": 330, "y": 520, "svg": f"<text {FONT} font-size='44' fill='#9BF6FF'>Z z</text>", "opacity": 0, "front": True,
                  "keys": [{"at": "how to sleep", "opacity": 1, "dur": 0.3}], "anim": {"bob": 10, "period": 1.2}},
                 {"id": "s14b", "x": 250, "y": 560, "svg": SLEEPBAG, "front": True, "keys": [{"at": "floating in a", "y": 568, "dur": 1.0}]}],
     "actors": [hero(250, 540, 0.75, pose="idle", face="happy", shadow=False,
                     keys=[{"at": "how to sleep", "face": "bored", "dur": 0.3},
                           {"at": "floating in a", "y": 548, "dur": 1.0}])]},
    # 15. Countries fly their best people in: a line with flags walks toward you.
    {"start": "Soon countries", "bg": "city_day", "camera": "pan_right", "transition": "zoom",
     "fx": [{"type": "confetti", "n": 12}],
     "actors": [hero(420, 815, 0.9, pose="wave", face="smug", flip=True)]
     + [extra(f"s15e{i}", -30 - 70 * i, 815, 0.85, ["#FF6B6B", "#3FAE6A", "#5B9BFF", "#FFD27A", "#B388FF"][i], pose="walk_a", face="happy",
              keys=[{"at": "Soon countries", "x": 380 - 70 * i, "dur": 3.6, "cycle": "walk", "ease": "linear"},
                    {"at": "just to meet you", "cycle": None, "pose": "wave", "dur": 0.2}])
        for i in range(5)],
     "objects": [{"id": f"s15f{i}", "x": 0, "y": 0, "svg": flag(*FLAG_COLORS[i]), "front": True,
                  "keys": [{"at": 0, "attach": f"s15e{i}.hand", "dx": 0, "dy": 0}]} for i in range(5)]},
    # 16. Most skilled human ever... and bored.
    {"start": "You become the most", "bg": "future_city", "camera": "reveal", "focus": "hero", "zoom": 2.2, "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 14, "opacity": 0.2, "color": "#FFD27A"}, {"type": "confetti", "n": 14}],
     "props": f"<g transform='translate(270 692)'>{PODIUM}</g>",
     "actors": [hero(270, 694, 1.1, pose="cheer", face="happy",
                     keys=[{"at": "and somehow", "pose": "slump", "face": "bored", "dur": 0.5}])]},
    # 17. Apps you never open: icons pile up on a giant phone (no hero).
    {"start": "Every new skill feels", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 580, "transition": "cut",
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "s17p", "x": 270, "y": 580, "svg": PHONE}]
     + [{"id": f"s17a{i}", "x": 175 + 95 * (i % 3), "y": 420 + 100 * (i // 3), "svg": app(i), "opacity": 0, "scale": 0.3,
         "keys": [{"at": f"Every new skill+{0.22*i:.2f}", "opacity": 1, "scale": 1.0, "dur": 0.2, "ease": "back", **({"sfx": "pop"} if i == 0 else {})},
                  {"at": "never open", "opacity": 0.35, "dur": 0.4}],
         "anim": {"bob": 3, "period": 0.7 + 0.08 * i}} for i in range(9)]},
    # 18. Family party: your two-year-old cousin holds out a sticky hand.
    {"start": "Then, at a family party", "bg": "warm_interior", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "confetti", "n": 14}],
     "props": f"<g transform='translate(400 700)'>{TABLE}</g><g transform='translate(400 692)'>{CAKE}</g>",
     "objects": [{"id": f"s18b{i}", "x": x, "y": 420, "svg": balloon(c), "anim": {"bob": 10, "sway": 5, "period": 1.4 + 0.2 * i}}
                 for i, (x, c) in enumerate([(70, "#FF6B6B"), (130, "#5B9BFF"), (470, "#FFD27A")])],
     "actors": [hero(160, 812, 1.2, pose="idle", face="bored",
                     keys=[{"at": "You shake it", "pose": "hold", "face": "smug", "dur": 0.2}]),
                {"id": "s18k", "char": "sam", "x": 300, "y": 812, "scale": 0.8, "flip": True, "pose": "idle", "face": "happy",
                 "keys": [{"at": "holds out", "pose": "hold", "face": "happy", "dur": 0.2}]}]},
    # 19. Everything changes: warp around your face.
    {"start": "And everything changes", "bg": "void", "camera": "closeup", "focus": "hero", "zoom": 2.4, "transition": "flash",
     "fx": [{"type": "warp", "x": 270, "y": 560, "n": 60, "speed": 2.0, "color": "#C8FF4D"}, "glitch"],
     "actors": [hero(270, 800, 1.2, pose="idle", face="shocked", shadow=False)]},
    # 20. Every language: speech bubbles and sound waves bloom around you.
    {"start": "Suddenly you can hear", "bg": "dusk", "camera": "pull", "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 80, "period": 0.9, "color": "#9BF6FF"}],
     "objects": [{"id": f"s20b{i}", "x": 110 + 110 * (i % 4), "y": 430 + 90 * (i // 4), "svg": bubble(w, 40), "scale": 0.45, "opacity": 0,
         "keys": [{"at": f"every language+{0.18*i:.2f}", "opacity": 1, "dur": 0.15, "ease": "back"}], "anim": {"bob": 5, "period": 0.8 + 0.1 * i}}
        for i, w in enumerate(["HOLA", "你好", "ПРИВЕТ", "JAMBO", "سلام", "こんにちは", "OLÁ", "नमस्ते"])],
     "actors": [hero(270, 815, 1.0, pose="idle", face="focused",
                     keys=[{"at": "every language", "face": "happy", "dur": 0.2}])]},
    # 21. You trip and laugh and get back up, again and again.
    {"start": "You trip, and", "bg": "day_park", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.6, "y0": 120}],
     "actors": [hero(80, 815, 1.1, pose="walk_a", face="happy",
                     keys=[{"at": "You trip", "pose": "fall", "rot": 60, "face": "shocked", "dur": 0.2, "sfx": "boing"},
                           {"at": "you just laugh", "face": "happy", "pose": "sit", "rot": 0, "dur": 0.3},
                           {"at": "get back up", "pose": "cheer", "dur": 0.2},
                           {"at": "the way toddlers", "x": 420, "dur": 3.5, "cycle": "walk", "pose": "walk_a", "ease": "linear"}]),
                {"id": "s21k", "char": "sam", "x": 20, "y": 815, "scale": 0.7, "pose": "walk_a", "face": "happy",
                 "keys": [{"at": "the way toddlers", "x": 330, "dur": 3.5, "cycle": "walk", "ease": "linear"},
                          {"at": "seventeen times", "pose": "fall", "rot": 70, "dur": 0.2, "cycle": None, "sfx": "boing"},
                          {"at": "and never quit", "pose": "cheer", "rot": 0, "dur": 0.3}]}]},
    # 22. A million connections a second: the brain lights up in space (no hero).
    {"start": "Your brain feels wide", "bg": "space", "camera": "zoom_in", "zoom": 1.35, "cx": 270, "cy": 580, "transition": "zoom",
     "fx": [{"type": "warp", "x": 270, "y": 580, "n": 50, "speed": 1.4, "color": "#FF9EC4"}],
     "objects": [{"id": "s22b", "x": 270, "y": 580, "svg": BRAIN, "scale": 1.1, "anim": {"pulse": 0.05, "period": 0.7}}]
     + [{"id": f"s22p{i}", "x": 270, "y": 580, "svg": paths(c, 7, i + 3), "opacity": 0, "scale": 1.0 + 0.25 * i, "front": True,
         "keys": [{"at": f"a million new+{0.3*i:.2f}", "opacity": 1, "dur": 0.2}], "anim": {"spin": 20 * (1 if i % 2 else -1), "flicker": 0.3, "period": 0.3}}
        for i, c in enumerate(["#C8FF4D", "#9BF6FF", "#FFD27A"])]},
    # 23. The reveal: you and your cousin, closeup on you.
    {"start": "You didn't copy a skill", "bg": "night_city", "camera": "reveal", "focus": "hero", "zoom": 2.3, "transition": "cut",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 600, "r": 60, "period": 1.4, "color": "#FFD27A"}],
     "actors": [hero(210, 815, 1.2, pose="idle", face="shocked",
                     keys=[{"at": "You copied the thing", "face": "happy", "pose": "point", "dur": 0.3}]),
                {"id": "s23k", "char": "sam", "x": 360, "y": 815, "scale": 0.75, "flip": True, "pose": "wave", "face": "happy"}]},
    # 24. Loop: the opening handshake, now with a tiny hand glowing.
    shake_scene("s24", start="and the best hand", transition="zoom"),
]
scenes[-1]["objects"].append({"id": "s24t", "x": 270, "y": 735, "svg": TINYHAND, "scale": 1.4, "opacity": 0, "front": True,
                              "keys": [{"at": "the smallest one", "opacity": 1, "dur": 0.3, "ease": "back"}],
                              "anim": {"bob": 8, "period": 0.6}})

hud = [
    ttl(0.05, "One handshake", "COPY ANY SKILL?", small="WHAT IF YOU COULD", color="#C8FF4D", size=80, top=150, captions=False),
    ttl("Top musicians", "So you get greedy", "THOUSANDS OF HOURS", small="SKIPPED", color="#FFD27A", size=66),
    ttl("Skills move", "Still, word spreads", "SKILLS MOVE.", sub="MUSCLES DON'T.", color="#FF6B6B", size=84),
    {"type": "level", "at": "You become the most", "until": "Every new skill", "label": "NEW RECORD", "text": "MOST SKILLED HUMAN EVER", "color": "#FFD27A"},
    ttl("seventeen times", "Your brain feels", "17 FALLS AN HOUR", small="TODDLERS LEARNING TO WALK", color="#9BF6FF", size=70),
    ttl("a million new", "You didn't copy", "1,000,000", small="NEW CONNECTIONS", sub="EVERY SECOND", color="#C8FF4D", size=96),
    ttl("You copied the thing", "and the best hand", "LEARNING ITSELF", color="#FFD27A", size=80),
    {"type": "endcard", "at": "So whose hand", "text": "Whose hand would you shake first?"},
]

ep.update({
    "ep": 64,
    "voiceover": "voiceover.wav",
    "accent": "#C8FF4D",
    "show_ep": False,
    "thumbnail": "And everything changes+0.4",
    "highlights": {"one handshake": "green", "twenty years": "amber", "thousands of hours": "amber",
                   "not the legs": "amber", "crosswind": "green", "tens of thousands": "green",
                   "most skilled human": "amber", "two-year-old cousin": "green", "seventeen times an hour": "green",
                   "a million new connections": "green", "the smallest one": "amber"},
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/crossroads.mp3", "at": "Still, word spreads"},
              {"track": "music/remember.mp3", "at": "Then, at a family party"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "You just skipped", "amp": 10, "dur": 0.35},
               {"at": "And everything changes", "amp": 16, "dur": 0.6},
               {"at": "a million new", "amp": 10, "dur": 0.4}],
    "flashes": [{"at": "And everything changes", "dur": 0.18, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
