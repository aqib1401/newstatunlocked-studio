import json
import math
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"

# --- props -----------------------------------------------------------------
CLOCK = (f"<circle r='150' fill='#F4F1FF' stroke='{INK}' stroke-width='10'/>"
         f"<circle r='132' fill='none' stroke='#C9C4D9' stroke-width='4'/>"
         + "".join(f"<path d='M{125*math.cos(a*math.pi/6):.0f} {125*math.sin(a*math.pi/6):.0f} "
                   f"L{(100 if a % 3 == 0 else 110)*math.cos(a*math.pi/6):.0f} {(100 if a % 3 == 0 else 110)*math.sin(a*math.pi/6):.0f}' "
                   f"stroke='{INK}' stroke-width='{9 if a % 3 == 0 else 5}' stroke-linecap='round'/>" for a in range(12))
         + f"<path d='M0 8 L0 -95' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
         + f"<path d='M0 8 L0 -70' stroke='{INK}' stroke-width='16' stroke-linecap='round' transform='rotate(-2)'/>")
SECOND = f"<path d='M0 24 L0 -118' stroke='#FF6B6B' stroke-width='6' stroke-linecap='round'/><circle r='11' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/>"
GLOW = "<circle r='210' fill='#9BF6FF' opacity='.10'/><circle r='175' fill='#9BF6FF' opacity='.12'/>"


def car(c):
    return (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
            f"<path d='M-70 0 L-70 -30 Q-66 -40 -50 -42 L-30 -66 L30 -66 L52 -42 Q70 -40 72 -26 L72 0 Z' fill='{c}'/>"
            f"<path d='M-24 -58 L-24 -42 M24 -58 L24 -42' stroke-width='4'/>"
            f"<circle cx='-40' cy='2' r='15' fill='#3A3448'/><circle cx='42' cy='2' r='15' fill='#3A3448'/></g>"
            f"<path d='M72 -24 L180 -36 L180 -6 Z' fill='#FFE9A8' opacity='.45'/>")


CAT = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
       f"<path d='M-60 0 Q-40 -26 10 -22 Q40 -20 52 -6 Q40 14 0 14 Q-46 16 -60 0 Z' fill='#FFB547'/>"
       f"<path d='M-60 -2 Q-96 -14 -104 -48' fill='none' stroke='#FFB547' stroke-width='12' stroke-linecap='round'/>"
       f"<path d='M-60 -2 Q-96 -14 -104 -48' fill='none' stroke-width='3'/>"
       f"<circle cx='62' cy='-14' r='22' fill='#FFB547'/>"
       f"<path d='M48 -30 L50 -50 L62 -36 M70 -36 L82 -50 L80 -30' fill='#FFB547'/>"
       f"<path d='M-40 10 L-62 34 M-20 12 L-30 38 M20 12 L36 34 M36 8 L58 28' stroke-width='7' stroke-linecap='round'/></g>"
       f"<circle cx='68' cy='-18' r='4' fill='{INK}'/>")
COUCH = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
         f"<rect x='-150' y='-60' width='300' height='70' rx='18' fill='#7E5BD6'/>"
         f"<rect x='-170' y='-10' width='340' height='60' rx='16' fill='#8E6BE6'/>"
         f"<rect x='-180' y='-40' width='40' height='90' rx='14' fill='#7E5BD6'/><rect x='140' y='-40' width='40' height='90' rx='14' fill='#7E5BD6'/>"
         f"<rect x='-160' y='50' width='14' height='22' fill='#3A2E44'/><rect x='146' y='50' width='14' height='22' fill='#3A2E44'/></g>")
CAKE = (f"<g stroke='{INK}' stroke-width='5'><rect x='-70' y='-40' width='140' height='70' rx='8' fill='#FF9EC4'/>"
        f"<rect x='-70' y='-40' width='140' height='18' fill='#F4F1FF'/><rect x='-4' y='-70' width='8' height='30' fill='#C8FF4D'/></g>"
        f"<circle cx='0' cy='-78' r='8' fill='#FFD27A'/>")
TABLE = (f"<g stroke='{INK}' stroke-width='6'><rect x='-140' y='-8' width='280' height='16' rx='6' fill='#6B4A3A'/>"
         f"<rect x='-128' y='8' width='14' height='100' fill='#6B4A3A'/><rect x='114' y='8' width='14' height='100' fill='#6B4A3A'/></g>")
DROP = f"<path d='M0 -14 Q9 -2 9 5 Q9 13 0 13 Q-9 13 -9 5 Q-9 -2 0 -14 Z' fill='#9BF6FF' stroke='{INK}' stroke-width='2.5' opacity='.9'/>"
BIGDROP = f"<path d='M0 -110 Q70 -16 70 36 Q70 100 0 100 Q-70 100 -70 36 Q-70 -16 0 -110 Z' fill='#9BF6FF' stroke='{INK}' stroke-width='8'/><path d='M-30 30 Q-30 60 -6 70' stroke='#F4F1FF' stroke-width='10' fill='none' stroke-linecap='round'/>"
POP = "".join(f"<path d='M{14*math.cos(a):.0f} {14*math.sin(a):.0f} L{26*math.cos(a):.0f} {26*math.sin(a):.0f}' stroke='#9BF6FF' stroke-width='4' stroke-linecap='round'/>" for a in [i*math.pi/3 for i in range(6)])
JET = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
       f"<path d='M-150 0 Q-150 -26 -110 -26 L120 -22 Q170 -14 170 0 Q170 14 120 22 L-110 26 Q-150 26 -150 0 Z' fill='#F4F1FF'/>"
       f"<path d='M-20 -20 L40 -110 L70 -110 L40 -20 Z' fill='#7FB3FF'/><path d='M-20 20 L40 110 L70 110 L40 20 Z' fill='#7FB3FF'/>"
       f"<path d='M-140 -10 L-170 -80 L-140 -80 L-100 -20 Z' fill='#FF6B6B'/>"
       f"<path d='M120 -16 Q150 -12 158 -2 L118 -2 Z' fill='#5B9BFF'/></g>")
BLINK = "<circle r='9' fill='#FF6B6B'/><circle r='22' fill='#FF6B6B' opacity='.35'/>"


def ruler(w, label, color="#C8FF4D"):
    ticks = "".join(f"<path d='M{-w/2 + w*i/10:.0f} -12 L{-w/2 + w*i/10:.0f} {0 if i % 5 else 8}' stroke='{INK}' stroke-width='3'/>" for i in range(11))
    return (f"<rect x='{-w/2 - 8:.0f}' y='-30' width='{w + 16}' height='40' rx='6' fill='{color}' stroke='{INK}' stroke-width='5'/>" + ticks
            + f"<text x='0' y='-44' text-anchor='middle' {FONT} font-size='40' fill='{color}' stroke='{INK}' stroke-width='2'>{label}</text>")


WAVES = "".join(f"<path d='M{30*i} -{24+14*i} Q{50+30*i} 0 {30*i} {24+14*i}' stroke='#FFD27A' stroke-width='7' fill='none' stroke-linecap='round'/>" for i in range(3))
EARTH = (f"<circle r='170' fill='#3A6FD8' stroke='{INK}' stroke-width='8'/>"
         f"<path d='M-120 -60 Q-80 -110 -20 -90 Q10 -40 -40 -10 Q-90 10 -120 -60 Z M30 20 Q90 0 120 50 Q100 110 50 100 Q20 60 30 20 Z M-60 80 Q-30 60 -10 100 Q-40 130 -60 80 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='5'/>")
ARROW = f"<path d='M-150 -190 Q0 -250 150 -190' stroke='#FFD27A' stroke-width='10' fill='none' stroke-linecap='round'/><path d='M150 -190 L118 -214 M150 -190 L120 -162' stroke='#FFD27A' stroke-width='10' stroke-linecap='round'/>"


def page(n):
    return (f"<g stroke='{INK}' stroke-width='5'><rect x='-55' y='-65' width='110' height='130' rx='10' fill='#F4F1FF'/>"
            f"<rect x='-55' y='-65' width='110' height='34' rx='10' fill='#FF6B6B'/></g>"
            f"<text x='0' y='40' text-anchor='middle' {FONT} font-size='58' fill='{INK}'>{n}</text>")


BOOKC = ["#FF6B6B", "#5B9BFF", "#C8FF4D", "#FFD27A", "#B388FF", "#3FAE6A", "#FF9EC4", "#9BF6FF"]


def book(c):
    return f"<g stroke='{INK}' stroke-width='4'><rect x='-24' y='-32' width='48' height='64' rx='4' fill='{c}'/><path d='M-14 -32 L-14 32' stroke-width='3'/></g>"


SHELF = (f"<g stroke='{INK}' stroke-width='6'><rect x='-120' y='-200' width='240' height='400' fill='#6B4A3A'/>"
         + "".join(f"<rect x='-108' y='{-188 + 98*r}' width='216' height='86' fill='#3A2E44'/>" for r in range(4)) + "</g>"
         + "".join(f"<rect x='{-104 + 22*i}' y='{-180 + 98*r}' width='18' height='78' fill='{BOOKC[(i + r) % 8]}' stroke='{INK}' stroke-width='3'/>"
                   for r in range(4) for i in range(9)))
NOTE = (f"<g stroke='{INK}' stroke-width='4'><ellipse cx='-8' cy='14' rx='13' ry='10' fill='#FFD27A'/>"
        f"<path d='M4 12 L4 -30 L22 -22' fill='none' stroke-width='5'/></g>")
PIANO = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
         f"<rect x='-120' y='-90' width='240' height='120' rx='10' fill='#3A2E44'/>"
         f"<rect x='-110' y='0' width='220' height='34' fill='#F4F1FF'/>"
         + "".join(f"<path d='M{-110 + 22*i} 0 L{-110 + 22*i} 34' stroke-width='3'/>" for i in range(1, 10))
         + "".join(f"<rect x='{-96 + 22*i}' y='0' width='11' height='20' fill='{INK}' stroke-width='2'/>" for i in (0, 1, 3, 4, 5, 7, 8))
         + "</g>")
GUITAR = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
          f"<rect x='-7' y='-170' width='14' height='120' fill='#6B4A3A'/>"
          f"<path d='M0 -60 Q40 -60 40 -20 Q30 0 46 30 Q50 80 0 80 Q-50 80 -46 30 Q-30 0 -40 -20 Q-40 -60 0 -60 Z' fill='#FF8A3D'/>"
          f"<circle cy='10' r='14' fill='{INK}'/></g>")
CELLO = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
         f"<rect x='-8' y='-230' width='16' height='130' fill='#3A2E44'/>"
         f"<path d='M0 -110 Q50 -110 50 -60 Q36 -30 56 10 Q66 90 0 100 Q-66 90 -56 10 Q-36 -30 -50 -60 Q-50 -110 0 -110 Z' fill='#C0703D'/>"
         f"<path d='M-14 -40 Q-22 -10 -14 20 M14 -40 Q22 -10 14 20' fill='none' stroke-width='4'/><path d='M0 100 L0 140' stroke-width='6'/></g>")
SANDWICH = (f"<g stroke='{INK}' stroke-width='4'><path d='M-30 -10 L30 -10 L30 0 L-30 0 Z' fill='#FFD27A'/>"
            f"<path d='M-32 0 L32 0 L28 6 L-28 6 Z' fill='#3FAE6A'/><path d='M-30 6 L30 6 L30 16 L-30 16 Z' fill='#FFD27A'/></g>")
HEART = (f"<path d='M0 70 Q-150 -20 -100 -100 Q-50 -150 0 -80 Q50 -150 100 -100 Q150 -20 0 70 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='9' stroke-linejoin='round'/>"
         f"<path d='M-60 -70 Q-80 -50 -70 -30' stroke='#FFC9C9' stroke-width='10' fill='none' stroke-linecap='round'/>")
ECG = "<path d='M-240 0 L-90 0 L-70 -40 L-50 50 L-30 -90 L-10 30 L10 0 L240 0' stroke='#C8FF4D' stroke-width='7' fill='none' stroke-linejoin='round'/>"
HOURGLASS = (f"<g stroke='{INK}' stroke-width='8' stroke-linejoin='round'>"
             f"<rect x='-110' y='-190' width='220' height='26' rx='8' fill='#6B4A3A'/><rect x='-110' y='164' width='220' height='26' rx='8' fill='#6B4A3A'/>"
             f"<path d='M-90 -164 L90 -164 Q90 -60 14 0 Q90 60 90 164 L-90 164 Q-90 60 -14 0 Q-90 -60 -90 -164 Z' fill='#F4F1FF' fill-opacity='.35'/></g>"
             f"<path d='M-60 -120 L60 -120 Q40 -50 0 -14 Q-40 -50 -60 -120 Z' fill='#FFD27A'/>"
             f"<path d='M-84 160 L84 160 Q60 80 0 70 Q-60 80 -84 160 Z' fill='#FFD27A'/>")
BEAM = "<path d='M0 0 L300 -40 L300 40 Z' fill='#FFE9A8' opacity='.8'/><circle cx='300' r='14' fill='#FFF6D0' stroke='#141218' stroke-width='3'/>"
ZZ = f"<text {FONT} font-size='46' fill='#9BF6FF' stroke='{INK}' stroke-width='2'>Z z z</text>"
SAND = "<path d='M0 -14 L0 66' stroke='#FFD27A' stroke-width='6' stroke-dasharray='8 6'/>"


def candle_cake(n):
    return (CAKE + f"<text x='0' y='18' text-anchor='middle' {FONT} font-size='40' fill='{INK}'>{n}</text>")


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


def drops(pfx, n, x0=30, x1=510, y0=330, y1=760, seed=3, front=False, pop_at=None):
    out = []
    for i in range(n):
        x = x0 + ((i * 97 + seed * 41) % 1000) / 1000 * (x1 - x0)
        y = y0 + ((i * 61 + seed * 17) % 1000) / 1000 * (y1 - y0)
        o = {"id": f"{pfx}{i}", "x": round(x), "y": round(y), "svg": DROP, "scale": 0.8 + (i % 3) * 0.25, "front": front,
             "anim": {"bob": 1.5, "period": 2.0 + (i % 5) * 0.3}}
        out.append(o)
    return out


def clock_scene(pfx, start=None, transition="none", freeze_at=None, resume_at=None):
    sec_keys = []
    hand = {"id": f"{pfx}s", "x": 270, "y": 600, "svg": SECOND, "scale": 1.4, "rot": -18, "anim": {"spin": 360}}
    if freeze_at:
        hand["keys"] = [{"at": freeze_at, "stop_anim": True, "sfx": "thud"}]
    s = {"bg": "void", "camera": "push", "transition": transition,
         "fx": ["stars", {"type": "rays", "x": 270, "y": 600, "spin": 6, "opacity": 0.12, "color": "#9BF6FF"},
                {"type": "pulse", "x": 270, "y": 600, "r": 150, "period": 1.6, "color": "#9BF6FF"}],
         "objects": [{"id": f"{pfx}g", "x": 270, "y": 600, "svg": GLOW, "anim": {"pulse": 0.08, "period": 1.2}},
                     {"id": f"{pfx}c", "x": 270, "y": 600, "svg": CLOCK, "scale": 1.4},
                     hand]}
    if start:
        s["start"] = start
    return s


scenes = [
    # 1. Opening: a giant clock, its second hand sweeping... then it stops dead.
    clock_scene("s1", freeze_at="for everyone but you"),
    # 2. Night street: cars driving, then stop dead.
    {"start": "At midnight, the cars", "bg": "night_city", "camera": "pan_right", "transition": "zoom",
     "fx": ["stars", {"type": "speedlines", "dir": "right", "speed": 1.2, "n": 8}],
     "objects": [{"id": f"s2c{i}", "x": -120 - 200 * i, "y": 790, "svg": car(c), "scale": 1.0,
                  "keys": [{"at": 0, "x": 160 + 210 * (1 - i), "dur": 1.6, "ease": "linear"},
                           {"at": "stop dead", "x": 170 + 210 * (1 - i), "dur": 0.12, "sfx": "thud" if i == 0 else None}]}
                 for i, c in enumerate(["#FF6B6B", "#FFD27A"])]},
    # 3. The cat, frozen mid-jump above the couch (no hero).
    {"start": "Your cat hangs", "bg": "warm_interior", "camera": "zoom_in", "zoom": 1.3, "cx": 270, "cy": 600, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 16, "color": "#FFE9A8", "speed": 0.15}],
     "props": f"<g transform='translate(270 742)'>{COUCH}</g>",
     "objects": [{"id": "s3cat", "x": 150, "y": 690, "svg": CAT, "rot": -10, "scale": 1.1,
                  "keys": [{"at": "Your cat hangs", "x": 290, "y": 520, "rot": 8, "dur": 0.6, "ease": "out", "arc": 60},
                           {"at": "halfway through", "x": 296, "y": 518, "dur": 3.0, "ease": "linear"}]}]},
    # 4. You walk in, the only thing moving, and wave a hand under the cat.
    {"start": "And you're the only thing", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 1.6, "focus_y": 600, "transition": "cut",
     "fx": [{"type": "dust", "n": 14, "color": "#FFE9A8", "speed": 0.15}],
     "props": f"<g transform='translate(330 742)'>{COUCH}</g>",
     "objects": [{"id": "s4cat", "x": 356, "y": 518, "svg": CAT, "rot": 8, "scale": 1.1}],
     "actors": [hero(80, 812, 1.15, pose="walk_a", face="shocked",
                     keys=[{"at": "And you're the only", "x": 210, "dur": 1.6, "cycle": "walk"},
                           {"at": "still moving", "cycle": None, "pose": "reach_up", "face": "happy", "dur": 0.15}])]},
    # 5. The hour ends: flash, the cat drops onto the couch.
    {"start": "When your hour is up", "bg": "warm_interior", "camera": "pan_left", "transition": "flash",
     "fx": ["glitch", {"type": "dust", "n": 12, "color": "#FFE9A8"}],
     "props": f"<g transform='translate(300 742)'>{COUCH}</g>",
     "objects": [{"id": "s5cat", "x": 330, "y": 518, "svg": CAT, "rot": 8, "scale": 1.1,
                  "keys": [{"at": "your cat lands", "x": 300, "y": 676, "rot": 0, "dur": 0.35, "ease": "in", "sfx": "boing"}]}],
     "actors": [hero(110, 812, 1.1, pose="idle", face="smug",
                     keys=[{"at": "your cat lands", "pose": "shrug", "dur": 0.2},
                           {"at": "like nothing happened", "face": "happy", "dur": 0.2}])]},
    # 6. Night one: a whole cake, shrinking slice by slice.
    {"start": "Night one", "bg": "cool_interior", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "confetti", "n": 8}],
     "props": f"<g transform='translate(330 700)'>{TABLE}</g>",
     "objects": [{"id": "s6k", "x": 330, "y": 662, "svg": CAKE, "scale": 1.0,
                  "keys": [{"at": "an entire cake", "scale": 0.7, "dur": 0.8},
                           {"at": "and nobody", "scale": 0.0, "opacity": 0, "dur": 1.0}]},
                 {"id": "s6f", "x": 0, "y": 0, "svg": "<rect x='-3' y='-30' width='6' height='36' fill='#C9C4D9' stroke='#141218' stroke-width='2'/>",
                  "front": True, "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": -12}], "anim": {"sway": 25, "period": 0.35}}],
     "actors": [hero(170, 812, 1.15, pose="hold", face="happy",
                     keys=[{"at": "nobody ever finds out", "pose": "cheer", "face": "smug", "dur": 0.2}])]},
    # 7. Night ten: you step outside, the rain hangs in the air.
    {"start": "Night ten", "bg": "night_city", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 1.8, "transition": "zoom",
     "fx": ["stars"],
     "objects": drops("s7d", 70, seed=2),
     "actors": [hero(60, 812, 0.9, pose="walk_a", face="shocked",
                     keys=[{"at": "you step outside", "x": 200, "dur": 2.0, "cycle": "walk"},
                           {"at": "just hanging there", "cycle": None, "pose": "idle", "face": "shocked", "look": 0.6, "dur": 0.2}])]},
    # 8. Closeup: drops pop against your jacket as you push through.
    {"start": "Millions of drops", "bg": "night_city", "camera": "closeup", "focus": "hero", "zoom": 1.9, "focus_y": 620, "transition": "cut",
     "fx": [{"type": "pulse", "x": 300, "y": 640, "r": 40, "period": 0.7, "color": "#9BF6FF"}],
     "objects": drops("s8d", 50, x0=60, x1=500, y0=420, y1=760, seed=7, front=True)
     + [{"id": f"s8p{i}", "x": 300 + 10 * i, "y": 600 + 28 * i, "svg": POP, "opacity": 0, "front": True,
         "keys": [{"at": f"popping against+{0.3*i:.2f}", "opacity": 1, "scale": 1.4, "dur": 0.15, "sfx": "pop" if i == 0 else None},
                  {"at": f"popping against+{0.3*i + 0.3:.2f}", "opacity": 0, "dur": 0.2}]} for i in range(4)],
     "actors": [hero(180, 812, 1.2, pose="walk_a", face="happy",
                     keys=[{"at": "Millions of drops", "x": 300, "dur": 4.0, "cycle": "walk", "ease": "linear"}])]},
    # 9. You look up: a jet parked over the neon city, its light blinking... frozen (no hero).
    {"start": "Then you look up", "bg": "future_city", "camera": "tilt_up", "from_y": 720, "to_y": 480, "zoom": 1.35, "transition": "whip", "whip_dir": "left",
     "fx": ["stars", {"type": "clouds", "speed": 0.4, "opacity": 0.35, "y0": 200, "h": 200}],
     "objects": drops("s9d", 26, y0=420, y1=760, seed=5)
     + [{"id": "s9j", "x": 270, "y": 480, "svg": JET, "scale": 0.8, "rot": -4},
        {"id": "s9b", "x": 190, "y": 460, "svg": BLINK, "anim": {"flicker": 0.9, "period": 0.5},
         "keys": [{"at": "frozen mid-blink", "stop_anim": True, "opacity": 1}]}]},
    # 10. Stare long enough: the jet creeps forward.
    {"start": "But stare at it", "bg": "future_city", "camera": "zoom_in", "zoom": 1.5, "cx": 300, "cy": 540, "transition": "cut",
     "fx": [{"type": "pulse", "x": 300, "y": 520, "r": 120, "period": 1.4, "color": "#FFD27A"}],
     "objects": [{"id": "s10j", "x": 250, "y": 520, "svg": JET, "scale": 0.8, "rot": -4,
                  "keys": [{"at": "it creeps forward", "x": 300, "dur": 1.6, "ease": "linear"}]}]},
    # 11. The reveal: time isn't stopped, the clock's hand crawls (no hero).
    {"start": "Because time never", "bg": "void", "camera": "reveal", "cx": 270, "cy": 600, "zoom": 2.2, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 600, "r": 160, "period": 2.4, "color": "#C8FF4D"}],
     "objects": [{"id": "s11c", "x": 270, "y": 600, "svg": CLOCK, "scale": 1.3},
                 {"id": "s11s", "x": 270, "y": 600, "svg": SECOND, "scale": 1.3, "rot": 0, "anim": {"spin": 2}}]},
    # 12. The jet moves one meter (diagram at dusk, no hero).
    {"start": "So in your whole secret hour", "bg": "dusk", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 0.5, "opacity": 0.5, "y0": 160}],
     "objects": [{"id": "s12j", "x": 230, "y": 470, "svg": JET, "scale": 0.75,
                  "keys": [{"at": "that jet moves", "x": 290, "dur": 2.2, "ease": "linear"}]},
                 {"id": "s12r", "x": 270, "y": 640, "svg": ruler(160, "1 METER"), "opacity": 0,
                  "keys": [{"at": "about one meter", "opacity": 1, "dur": 0.2, "ease": "back", "sfx": "pop"}]}]},
    # 13. A raindrop falls three centimeters (sky, no hero).
    {"start": "A big raindrop", "bg": "sky", "camera": "closeup", "focus_y": 560, "zoom": 1.25, "transition": "cut",
     "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.6, "y0": 140}],
     "objects": [{"id": "s13d", "x": 230, "y": 520, "svg": BIGDROP, "scale": 0.9,
                  "keys": [{"at": "falls about", "y": 556, "dur": 1.6, "ease": "linear"}], "anim": {"sway": 2, "period": 1.5}},
                 {"id": "s13r", "x": 380, "y": 540, "svg": ruler(70, "3 CM", "#FFD27A"), "rot": 90, "opacity": 0,
                  "keys": [{"at": "three centimeters", "opacity": 1, "dur": 0.2, "ease": "back"}]}]},
    # 14. You shout; the sound crawls one step and waits (snow, hero).
    {"start": "If you shout", "bg": "snow", "camera": "pan_left", "transition": "zoom",
     "fx": [{"type": "snow", "n": 20, "speed": 0.05}],
     "objects": [{"id": "s14w", "x": 230, "y": 600, "svg": WAVES, "opacity": 0, "scale": 0.7,
                  "keys": [{"at": "the sound crawls", "opacity": 1, "x": 300, "scale": 1.0, "dur": 2.0, "ease": "linear"}],
                  "anim": {"pulse": 0.08, "period": 0.8}}],
     "actors": [hero(150, 808, 1.2, pose="idle", face="happy",
                     keys=[{"at": "If you shout", "pose": "cheer", "face": "shocked", "dur": 0.12},
                           {"at": "and waits there", "pose": "shrug", "face": "bored", "dur": 0.3}])]},
    # 15. Earth itself barely turns (earth orbit, no hero).
    {"start": "Even Earth itself", "bg": "earth_orbit", "camera": "pull", "transition": "whip", "whip_dir": "left",
     "fx": ["stars"],
     "objects": [{"id": "s15e", "x": 270, "y": 660, "svg": EARTH, "scale": 1.0, "anim": {"spin": 40},
                  "keys": [{"at": "turns less than", "stop_anim": True, "rot": 0, "dur": 0.4}]},
                 {"id": "s15a", "x": 270, "y": 670, "svg": ARROW, "scale": 1.0, "anim": {"pulse": 0.06, "period": 0.6}}]},
    # 15b. Even sunlight crawls: a beam creeping out from the huge desert sun (no hero).
    {"start": "Even sunlight", "bg": "desert", "camera": "reveal", "cx": 270, "cy": 520, "zoom": 1.9, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 520, "spin": 3, "opacity": 0.2, "color": "#FFD27A"}, {"type": "dust", "n": 12, "color": "#FFE9A8"}],
     "objects": [{"id": "s15bb", "x": 270, "y": 560, "svg": BEAM, "scale": 0.6, "opacity": 0.95,
                  "keys": [{"at": "almost sixteen years", "scale": 0.75, "dur": 2.5, "ease": "linear"}], "anim": {"flicker": 0.2, "period": 0.4}}]},
    # 16. Fifteen extra days a year: calendar pages fly (space, no hero).
    {"start": "One hour a night", "bg": "space", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 580, "transition": "zoom",
     "fx": [{"type": "warp", "x": 270, "y": 580, "n": 40, "speed": 1.0, "color": "#FFD27A"}],
     "objects": [{"id": f"s16p{i}", "x": 270, "y": 600, "svg": page(i + 1), "scale": 0.3, "opacity": 0,
                  "keys": [{"at": f"until you add+{0.12*i:.2f}", "opacity": 1, "x": 80 + (i % 5) * 95, "y": 470 + (i // 5) * 170,
                            "scale": 0.9, "dur": 0.35, "ease": "back"}],
                  "anim": {"bob": 5, "sway": 6, "period": 0.9 + 0.07 * i}} for i in range(15)]},
    # 17. The library: books fly off the shelf around you.
    {"start": "You read every book", "bg": "cool_interior", "camera": "pull", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 12, "color": "#FFE9A8"}],
     "props": f"<g transform='translate(400 600)'>{SHELF}</g>",
     "objects": [{"id": f"s17b{i}", "x": 400, "y": 560, "svg": book(BOOKC[i]), "opacity": 0,
                  "keys": [{"at": f"every book+{0.18*i:.2f}", "opacity": 1, "x": 110 + 40 * (i % 4), "y": 420 + 60 * (i // 4), "arc": 50, "dur": 0.5}],
                  "anim": {"spin": 40 * (1 if i % 2 else -1), "period": 1}} for i in range(8)],
     "actors": [hero(170, 812, 1.0, pose="sit", face="focused")]},
    # 18. Piano, then guitar, then cello pop in around you.
    {"start": "You learn piano", "bg": "cool_interior", "camera": "closeup", "focus": "hero", "zoom": 1.5, "focus_y": 620, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 10, "opacity": 0.14, "color": "#FFD27A"}],
     "objects": [{"id": "s18p", "x": 160, "y": 600, "svg": PIANO, "scale": 0.7, "opacity": 0, "keys": [{"at": "learn piano", "opacity": 1, "dur": 0.15, "ease": "back"}]},
                 {"id": "s18g", "x": 400, "y": 520, "svg": GUITAR, "scale": 0.8, "opacity": 0, "anim": {"sway": 8, "period": 0.8},
                  "keys": [{"at": "then guitar", "opacity": 1, "dur": 0.15, "ease": "back"}]},
                 {"id": "s18c", "x": 270, "y": 470, "svg": CELLO, "scale": 0.75, "opacity": 0, "anim": {"bob": 6, "period": 0.9},
                  "keys": [{"at": "then the cello", "opacity": 1, "dur": 0.15, "ease": "back", "sfx": "ding"}]}]
     + [{"id": f"s18n{i}", "x": 270, "y": 600, "svg": NOTE, "opacity": 0, "front": True,
         "keys": [{"at": f"You learn piano+{0.5*i:.2f}", "opacity": 1, "x": 120 + 80 * i, "y": 380, "dur": 1.2, "ease": "out"}],
         "anim": {"sway": 14, "period": 0.5}} for i in range(4)]
     + [{"id": "s18z", "x": 330, "y": 470, "svg": ZZ, "opacity": 0, "front": True, "anim": {"bob": 8, "period": 1.0},
         "keys": [{"at": "practice in your sleep", "opacity": 1, "dur": 0.3}]}],
     "actors": [hero(270, 812, 1.1, pose="idle", face="happy",
                     keys=[{"at": "then the cello", "pose": "cheer", "dur": 0.15},
                           {"at": "practice in your sleep", "pose": "tired", "face": "smug", "dur": 0.3}])]},
    # 19. Across the city: a frozen crowd, you walk through.
    {"start": "You walk across", "bg": "stadium", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 10}],
     "objects": drops("s19d", 24, y0=380, y1=740, seed=9)
     + [{"id": "s19s", "x": 0, "y": 0, "svg": SANDWICH, "front": True, "keys": [{"at": 0, "attach": "s19e2.hand", "dx": 0, "dy": -10}]}],
     "actors": [extra("s19e1", 120, 830, 0.95, "#FF6B6B", pose="cheer", face="happy"),
                extra("s19e2", 300, 830, 0.95, "#3FAE6A", pose="hold", face="happy", flip=True),
                hero(-40, 830, 0.95, pose="walk_a", face="happy",
                     keys=[{"at": "You walk across", "x": 440, "dur": 5.5, "cycle": "walk", "ease": "linear"}])]},
    # 20. Night one hundred: someone else is walking (reveal).
    {"start": "And then, on night", "bg": "stadium", "camera": "reveal", "focus": "s20w", "zoom": 2.3, "transition": "flash",
     "fx": [{"type": "pulse", "x": 380, "y": 700, "r": 60, "period": 1.2, "color": "#FFD27A"}, "glitch"],
     "objects": drops("s20d", 24, y0=380, y1=740, seed=4),
     "actors": [extra("s20a", 110, 830, 0.95, "#5B9BFF", pose="cheer", face="happy"),
                extra("s20w", 520, 830, 0.95, "#C9C4D9", pose="walk_a", face="happy", flip=True,
                      keys=[{"at": "someone else is walking", "x": 380, "dur": 2.5, "cycle": "walk", "ease": "linear"}]),
                hero(220, 830, 0.95, pose="idle", face="shocked", look=0.8)]},
    # 21. The old woman stepping between the drops, closeup.
    {"start": "An old woman", "bg": "future_city", "camera": "closeup", "focus": "s21w", "zoom": 1.7, "focus_y": 620, "transition": "cut",
     "fx": ["stars"],
     "objects": drops("s21d", 40, x0=100, x1=480, y0=440, y1=760, seed=11),
     "actors": [extra("s21w", 140, 812, 1.15, "#C9C4D9", pose="walk_a", face="happy",
                      keys=[{"at": "An old woman", "x": 300, "dur": 3.0, "cycle": "walk", "ease": "linear"},
                            {"at": "smiling like", "cycle": None, "pose": "wave", "face": "smug", "dur": 0.25}])]},
    # 22. She tells you: two figures, small, on snowy mountains at night.
    {"start": "She's had the hour", "bg": "snow", "camera": "drift", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "snow", "n": 24, "speed": 0.05}],
     "actors": [extra("s22w", 330, 808, 1.0, "#C9C4D9", pose="point", face="neutral", flip=True,
                      keys=[{"at": "And she tells you", "pose": "think", "face": "worried", "dur": 0.3}]),
                hero(190, 808, 1.0, pose="idle", face="happy",
                     keys=[{"at": "never warns you", "face": "worried", "dur": 0.25}])]},
    # 23. Your body doesn't pause: a beating heart over a heartbeat line (lab, no hero).
    {"start": "The world pauses", "bg": "lab", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 120, "period": 0.8, "color": "#FF6B6B"}],
     "objects": [{"id": "s23h", "x": 270, "y": 540, "svg": HEART, "scale": 1.2, "anim": {"pulse": 0.1, "period": 0.8}},
                 {"id": "s23e", "x": 270, "y": 720, "svg": ECG, "anim": {"drift": [-30, 0]}, "front": True}]},
    # 24. Seventy years: an hourglass drains in the desert (no hero).
    {"start": "Seventy years of it", "bg": "desert", "camera": "tilt_down", "from_y": 420, "to_y": 600, "zoom": 1.25, "transition": "cut",
     "fx": [{"type": "dust", "n": 16, "color": "#FFD27A"}],
     "objects": [{"id": "s24g", "x": 270, "y": 560, "svg": HOURGLASS, "scale": 1.0, "anim": {"sway": 2, "period": 2.0}},
                 {"id": "s24s", "x": 270, "y": 560, "svg": SAND, "anim": {"flicker": 0.4, "period": 0.2}}]},
    # 25. Twins: same birthday, she's nearly three years older.
    {"start": "She and her twin", "bg": "dusk", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "embers", "n": 12, "color": "#FFE9A8"}],
     "objects": [{"id": "s25k1", "x": 160, "y": 520, "svg": candle_cake(""), "scale": 0.7, "anim": {"bob": 4, "period": 1.0}},
                 {"id": "s25k2", "x": 380, "y": 520, "svg": candle_cake(""), "scale": 0.7, "anim": {"bob": 4, "period": 1.1}}],
     "actors": [extra("s25a", 160, 815, 1.1, "#C9C4D9", pose="idle", face="neutral",
                      keys=[{"at": "almost three years older", "pose": "tired", "face": "smug", "dur": 0.3}]),
                extra("s25b", 380, 815, 1.1, "#B388FF", pose="idle", face="happy", flip=True,
                      keys=[{"at": "almost three years older", "face": "shocked", "dur": 0.2}])]},
    # 26. She smiles... and the clock hits midnight again (loop to the opening).
    clock_scene("s26", start="Then she smiles", transition="zoom"),
]
def strip_sfx(o):
    if isinstance(o, dict):
        if "sfx" in o and o["sfx"] is None:
            del o["sfx"]
        for v in o.values():
            strip_sfx(v)
    elif isinstance(o, list):
        for v in o:
            strip_sfx(v)


strip_sfx(scenes)

hud = [
    ttl(0.05, "At midnight, the cars", "TIME FROZE?", small="WHAT IF EVERY NIGHT", color="#9BF6FF", size=90, top=150, captions=False),
    ttl("a million times slower", "So in your whole", "1,000,000x", small="SLOWER THAN YOU", color="#C8FF4D", size=96),
    ttl("seventeen hundred", "Even sunlight", "1,670 KM/H", small="EARTH'S SPIN", sub="YOUR HOUR: UNDER 2 METERS", color="#FFD27A", size=78),
    ttl("almost sixteen years", "One hour a night", "16 YEARS", small="SUNLIGHT'S TRIP, IN YOUR TIME", color="#FFE9A8", size=96),
    {"type": "marker", "at": "That's more than fifteen", "until": "You read every", "label": "EVERY YEAR", "text": "+15 DAYS", "color": "#FFD27A"},
    {"type": "marker", "at": "on night one hundred", "until": "An old woman", "label": "NIGHT", "text": "100", "color": "#9BF6FF"},
    ttl("The world pauses", "Every secret hour", "YOUR BODY", small="THE WORLD PAUSES.", sub="DOESN'T.", color="#FF6B6B", size=88),
    ttl("almost three extra years", "She and her twin", "+3 YEARS", small="70 YEARS OF SECRET HOURS", color="#FFD27A", size=96),
]

ep.update({
    "ep": 68,
    "voiceover": "voiceover.wav",
    "accent": "#9BF6FF",
    "show_ep": False,
    "thumbnail": "just hanging there+0.6",
    "highlights": {"time froze": "green", "a million times slower": "green", "one meter": "amber",
                   "three centimeters": "amber", "one big step": "amber", "less than two meters": "amber",
                   "fifteen extra days": "green", "someone else is walking": "amber",
                   "your body doesn't": "amber", "almost three years older": "green"},
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/now-or-never.mp3", "at": "And then, on night"},
              {"track": "music/leaving-millie-live-piano.mp3", "at": "The world pauses"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "stop dead", "amp": 12, "dur": 0.4},
               {"at": "someone else is walking", "amp": 10, "dur": 0.5},
               {"at": "almost three years older", "amp": 8, "dur": 0.4}],
    "flashes": [{"at": "When your hour is up", "dur": 0.15, "color": "#fff"},
                {"at": "And then, on night", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
