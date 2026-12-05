import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
HAND = "font-family='Chakra Petch' font-weight='600' font-style='italic'"

# --- props -----------------------------------------------------------------
BED = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
       f"<rect x='-150' y='-60' width='300' height='50' rx='10' fill='#6B4A3A'/>"
       f"<rect x='-140' y='-90' width='280' height='36' rx='14' fill='#F4F1FF'/>"
       f"<rect x='-140' y='-98' width='70' height='30' rx='12' fill='#FFE9A8'/>"
       f"<rect x='-40' y='-92' width='180' height='40' rx='14' fill='#7FB3FF'/>"
       f"<rect x='-160' y='-150' width='22' height='150' rx='6' fill='#6B4A3A'/>"
       f"<path d='M-140 -10 L-140 0 M140 -10 L140 0' stroke-width='10'/></g>")
MOON = (f"<circle r='70' fill='#FFE9A8' stroke='{INK}' stroke-width='6'/><circle cx='-20' cy='-10' r='12' fill='#F0D58A'/>"
        f"<circle cx='22' cy='20' r='9' fill='#F0D58A'/><circle cx='-8' cy='30' r='6' fill='#F0D58A'/>")
ZZZ = f"<text x='0' y='0' {FONT} font-size='44' fill='#9BF6FF' stroke='{INK}' stroke-width='3'>z z z</text>"
WINDOW = (f"<g stroke='{INK}' stroke-width='6'><rect x='-90' y='-110' width='180' height='220' rx='8' fill='#1B2340'/>"
          f"<path d='M0 -110 L0 110 M-90 0 L90 0'/></g><circle cx='40' cy='-60' r='24' fill='#FFE9A8'/>")
NIGHTSTAND = f"<rect x='-60' y='-110' width='120' height='110' rx='8' fill='#6B4A3A' stroke='{INK}' stroke-width='6'/><path d='M-50 -60 L50 -60' stroke='{INK}' stroke-width='4'/>"
PHONE = (f"<g stroke='{INK}' stroke-width='5'><rect x='-30' y='-55' width='60' height='110' rx='10' fill='#2A2633'/></g>")
SCREEN = (f"<rect x='-24' y='-46' width='48' height='88' rx='5' fill='#9BF6FF'/>"
          + "".join(f"<rect x='-18' y='{-38 + i*16}' width='36' height='10' rx='4' fill='#F4F1FF'/>" for i in range(5)))
BADGE = f"<circle r='16' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/><text y='7' text-anchor='middle' {FONT} font-size='18' fill='#fff'>99+</text>"
ALARM = (f"<g stroke='{INK}' stroke-width='5'><circle r='40' fill='#FF6B6B'/><circle r='30' fill='#F4F1FF'/>"
         f"<circle cx='-30' cy='-36' r='12' fill='#FFD27A'/><circle cx='30' cy='-36' r='12' fill='#FFD27A'/>"
         f"<path d='M0 0 L0 -20 M0 0 L14 6' stroke-width='4'/></g>")
HORN = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><rect x='-50' y='-14' width='40' height='28' rx='6' fill='#FF6B6B'/>"
        f"<path d='M-10 -10 L50 -34 L50 34 L-10 10 Z' fill='#FFD27A'/></g>")
WAVES = "".join(f"<path d='M{70+i*22} -30 Q{86+i*22} 0 {70+i*22} 30' stroke='#FFD27A' stroke-width='5' fill='none'/>" for i in range(3))
BUCKET = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><path d='M-36 -40 L36 -40 L28 34 L-28 34 Z' fill='#7FB3FF'/>"
          f"<path d='M-36 -40 Q0 -80 36 -40' fill='none'/><rect x='-22' y='-52' width='16' height='16' fill='#E8FBFF'/><rect x='4' y='-56' width='16' height='16' fill='#E8FBFF'/></g>")
SPLASH = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#9BF6FF' stroke='{INK}' stroke-width='3'/>" for x, y, r in
                 [(-40, 0, 10), (-10, -20, 8), (20, -6, 12), (50, -24, 7), (0, 14, 9), (36, 16, 8)])
MUSEUM = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<path d='M-200 -300 L0 -390 L200 -300 Z' fill='#E8D7C0'/><rect x='-200' y='-300' width='400' height='28' fill='#D9C6AC'/>"
          + "".join(f"<rect x='{-180 + i*80}' y='-272' width='40' height='252' fill='#F4F1FF'/>" for i in range(5))
          + f"<rect x='-220' y='-20' width='440' height='24' fill='#D9C6AC'/>"
          f"<rect x='-30' y='-140' width='60' height='120' fill='#2A2633'/></g>"
          f"<text x='0' y='-316' text-anchor='middle' {FONT} font-size='26' fill='{INK}'>SLEEPER</text>")
COMET = (f"<path d='M0 0 L-320 -70 L-300 -20 L-340 10 L-300 30 L-320 70 Z' fill='#9BF6FF' opacity='.55'/>"
         f"<path d='M0 0 L-220 -36 L-200 0 L-220 36 Z' fill='#E8FBFF' opacity='.8'/>"
         f"<circle r='26' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>")
SUN = f"<circle r='46' fill='#FFD27A' stroke='{INK}' stroke-width='6'/><circle r='64' fill='#FFD27A' opacity='.25'/>"
ORBIT = "<ellipse cx='110' cy='0' rx='230' ry='80' fill='none' stroke='#9BF6FF' stroke-width='4' stroke-dasharray='14 12' opacity='.7'/>"
EARTH = (f"<circle r='20' fill='#5B9BFF' stroke='{INK}' stroke-width='4'/><path d='M-10 -8 Q0 -14 8 -6 Q2 4 -8 2 Z' fill='#3FAE6A'/>")
SMALLCOMET = (f"<path d='M0 0 L60 -14 L60 14 Z' fill='#9BF6FF' opacity='.7'/><circle r='12' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>")
ENVELOPE = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><rect x='-60' y='-40' width='120' height='80' rx='6' fill='#FFE9A8'/>"
            f"<path d='M-60 -40 L0 8 L60 -40' fill='none'/></g><circle cx='0' cy='8' r='10' fill='#FF6B6B' stroke='{INK}' stroke-width='3'/>")
OLDENV = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><rect x='-60' y='-40' width='120' height='80' rx='6' fill='#E0C27A'/>"
          f"<path d='M-60 -40 L0 8 L60 -40' fill='none'/><path d='M-40 26 L-10 30 M10 -20 L30 -10' stroke='#B8964E' stroke-width='3'/></g>"
          f"<circle cx='0' cy='8' r='10' fill='#C0504D' stroke='{INK}' stroke-width='3'/>")
PEN = f"<path d='M0 0 L8 -50 L16 -50 L8 0 Z' fill='#5B6C8F' stroke='{INK}' stroke-width='3'/>"
CASE = (f"<g stroke='{INK}' stroke-width='6'><rect x='-110' y='-20' width='220' height='120' fill='#6B4A3A'/>"
        f"<rect x='-100' y='-200' width='200' height='180' fill='#9BF6FF' opacity='.18'/>"
        f"<rect x='-100' y='-200' width='200' height='180' fill='none'/></g>"
        f"<path d='M-80 -180 L-50 -60' stroke='#F4F1FF' stroke-width='6' opacity='.6'/>"
        f"<rect x='-90' y='14' width='180' height='40' rx='4' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
        f"<text x='0' y='42' text-anchor='middle' {FONT} font-size='18' fill='{INK}'>ANCIENT TECH</text>")
DEADPHONE = f"<g stroke='{INK}' stroke-width='5'><rect x='-30' y='-55' width='60' height='110' rx='10' fill='#2A2633'/><rect x='-24' y='-46' width='48' height='88' rx='5' fill='#3A3644'/></g>"
VASE = f"<path d='M-20 0 Q-34 -40 -14 -70 L14 -70 Q34 -40 20 0 Z' fill='#C0504D' stroke='{INK}' stroke-width='5'/>"
SIGN = (f"<path d='M-30 -150 L0 -180 L30 -150' stroke='{INK}' stroke-width='4' fill='none'/>"
        f"<g stroke='{INK}' stroke-width='5'><rect x='-90' y='-150' width='180' height='80' rx='10' fill='#FFD27A'/></g>"
        f"<text x='0' y='-118' text-anchor='middle' {FONT} font-size='24' fill='{INK}'>DO NOT</text>"
        f"<text x='0' y='-86' text-anchor='middle' {FONT} font-size='24' fill='{INK}'>DISTURB</text>")
HANDUP = f"<rect x='-6' y='-40' width='12' height='40' rx='6' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>"
CASTLE = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round' fill='#8E8AA0'>"
          f"<rect x='-150' y='-200' width='300' height='200'/>"
          f"<rect x='-190' y='-280' width='80' height='280'/><rect x='110' y='-280' width='80' height='280'/>"
          + "".join(f"<rect x='{-190 + i*20}' y='-300' width='12' height='20'/>" for i in range(4))
          + "".join(f"<rect x='{110 + i*20}' y='-300' width='12' height='20'/>" for i in range(4))
          + f"<path d='M-36 0 L-36 -80 Q0 -120 36 -80 L36 0 Z' fill='#2A2633'/></g>")
SCROLL = (f"<g stroke='{INK}' stroke-width='5'><rect x='-120' y='-70' width='240' height='140' rx='8' fill='#F3E2B8'/>"
          f"<rect x='-134' y='-80' width='28' height='160' rx='14' fill='#D9C08A'/><rect x='106' y='-80' width='28' height='160' rx='14' fill='#D9C08A'/></g>"
          f"<text x='0' y='-18' text-anchor='middle' {HAND} font-size='30' fill='#5A3E2B'>Hwæt! Ic wille</text>"
          f"<text x='0' y='24' text-anchor='middle' {HAND} font-size='30' fill='#5A3E2B'>eow secgan...</text>")
QMARK = f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='90' fill='#FFD27A' stroke='{INK}' stroke-width='4'>?</text>"
BUBBLE = (f"<g stroke='{INK}' stroke-width='5'><rect x='-120' y='-55' width='240' height='110' rx='26' fill='#F4F1FF'/>"
          f"<path d='M-40 50 L-70 90 L-10 50 Z' fill='#F4F1FF'/></g>")


def word(t, size=40, color=INK):
    return f"<text x='0' y='14' text-anchor='middle' {FONT} font-size='{size}' fill='{color}'>{t}</text>"


GLYPHS = (f"<g stroke='{INK}' stroke-width='5'><rect x='-90' y='-40' width='180' height='80' rx='22' fill='#C8FF4D'/>"
          f"<path d='M-70 50 L-90 76 L-50 40 Z' fill='#C8FF4D'/></g>"
          f"<text x='0' y='12' text-anchor='middle' {FONT} font-size='34' fill='{INK}'>ŽØ ҂ẞ ∆ʘ</text>")
VOYAGER = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
           f"<path d='M-70 -10 Q0 -60 70 -10 Z' fill='#F4F1FF'/><rect x='-8' y='-12' width='16' height='70' fill='#C9C4D9'/>"
           f"<rect x='-26' y='20' width='52' height='26' fill='#FFD27A'/>"
           f"<path d='M26 30 L130 40 M-26 30 L-110 60' stroke-width='4'/>"
           f"<circle cx='130' cy='40' r='8' fill='#C9C4D9'/><circle cx='-110' cy='60' r='8' fill='#C9C4D9'/></g>"
           f"<circle cx='-14' cy='33' r='7' fill='#FFE9A8' stroke='{INK}' stroke-width='2'/>")
STAR = f"<circle r='14' fill='#FFE9A8'/><circle r='30' fill='#FFE9A8' opacity='.25'/>"
BIGEARTH = (f"<circle r='120' fill='#5B9BFF' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-70 -40 Q-30 -80 20 -50 Q10 -10 -40 0 Q-80 -10 -70 -40 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M30 30 Q70 10 90 50 Q60 90 20 70 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='4'/>")
RULER = (f"<path d='M0 0 L180 0' stroke='#C8FF4D' stroke-width='5' stroke-dasharray='12 8'/>"
         f"<path d='M180 -14 L196 0 L180 14' stroke='#C8FF4D' stroke-width='5' fill='none'/>")
LETTER = (f"<g stroke='{INK}' stroke-width='5'><rect x='-150' y='-110' width='300' height='220' rx='8' fill='#F3E2B8'/></g>"
          f"<text x='-120' y='-50' {HAND} font-size='30' fill='#3A2A20'>Hey sleepyhead,</text>"
          f"<path d='M-120 -10 L120 -10 M-120 30 L100 30 M-120 70 L60 70' stroke='#B8964E' stroke-width='4'/>"
          f"<text x='60' y='96' {HAND} font-size='26' fill='#3A2A20'>- Mia</text>")
CHAIN_FIG = f"<g stroke='{INK}' stroke-width='4' fill='none'><circle cx='0' cy='-56' r='12' fill='#C9C4D9'/><path d='M0 -44 L0 -14 M0 -14 L-10 0 M0 -14 L10 0 M-14 -34 L14 -34'/></g>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def asleep(x, y, scale, **kw):
    return hero(x, y, scale, pose="idle", face="neutral", rot=-90, shadow=False, **kw)


def ttl(at, until, text, small=None, color="#FFD27A", size=90, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def marker(at, until, text, label="YEAR", color="#9BF6FF", **kw):
    d = {"type": "marker", "at": at, "until": until, "label": label, "text": text, "color": color}
    d.update(kw)
    return d


def zzz(pfx, x, y):
    return {"id": pfx, "x": x, "y": y, "svg": ZZZ, "front": True, "anim": {"bob": 8, "drift": [10, -14], "period": 1.4}}


def bedroom_opening(pfx, start=None, transition="none"):
    s = {"bg": "night_city", "camera": "push", "transition": transition,
         "fx": ["stars", {"type": "pulse", "x": 270, "y": 650, "r": 50, "period": 2.4, "color": "#9BF6FF"}],
         "objects": [{"id": f"{pfx}m", "x": 420, "y": 470, "svg": MOON, "anim": {"pulse": 0.04, "period": 3, "drift": [3, 0]}},
                     {"id": f"{pfx}b", "x": 270, "y": 815, "svg": BED},
                     zzz(f"{pfx}z", 250, 590)],
         "actors": [asleep(410, 728, 1.05)]}
    if start:
        s["start"] = start
    return s


scenes = [
    # 1. Opening: you asleep in bed under the Moon, z's rising, stars drifting.
    bedroom_opening("s1"),
    # 2. Body pauses: void, floating sleeper, a clock whose hands spin wildly.
    {"start": "You don't age", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 600, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 8, "opacity": 0.14, "color": "#9BF6FF"}, {"type": "dust", "n": 18}],
     "objects": [{"id": "s2c", "x": 270, "y": 560, "scale": 2.6, "svg": ALARM.replace("#FF6B6B", "#5B6C8F"), "anim": {"spin": 180}},
                 zzz("s2z", 300, 600)],
     "actors": [asleep(360, 700, 1.0, lift=0, keys=[{"at": "your body just pauses", "face": "neutral", "dur": 0.2}])]},
    # 3. Night one: the nightstand, the phone buzzing, then the battery dies (close).
    {"start": "Night one", "bg": "warm_interior", "camera": "zoom_in", "zoom": 1.45, "cx": 250, "cy": 660, "transition": "cut",
     "fx": [{"type": "pulse", "x": 140, "y": 600, "r": 30, "period": 0.5, "color": "#FF6B6B"}],
     "props": "<rect x='0' y='815' width='540' height='145' fill='#3A2A30'/>",
     "objects": [{"id": "s3b", "x": 330, "y": 815, "svg": BED},
                 {"id": "s3n", "x": 120, "y": 815, "svg": NIGHTSTAND},
                 {"id": "s3a", "x": 90, "y": 665, "svg": ALARM, "scale": 0.8, "anim": {"sway": 14, "period": 0.12},
                  "keys": [{"at": "your phone fills", "stop_anim": True}]},
                 {"id": "s3p", "x": 150, "y": 650, "svg": PHONE, "scale": 0.7, "rot": 90, "anim": {"bob": 2, "period": 0.1}},
                 {"id": "s3s", "x": 150, "y": 650, "svg": SCREEN, "scale": 0.7, "rot": 90, "opacity": 0, "front": True,
                  "keys": [{"at": "your phone fills", "opacity": 1, "dur": 0.2},
                           {"at": "the battery dies", "opacity": 0, "dur": 0.4, "sfx": "click"}]},
                 {"id": "s3g", "x": 180, "y": 610, "svg": BADGE, "opacity": 0, "front": True,
                  "keys": [{"at": "fills with messages", "opacity": 1, "dur": 0.2, "sfx": "ding"},
                           {"at": "the battery dies", "opacity": 0, "dur": 0.3}]}],
     "actors": [asleep(420, 728, 1.0)]},
    # 4. Week one: doctors with an air horn and a bucket of ice water.
    {"start": "Week one", "bg": "cool_interior", "camera": "drift", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "pulse", "x": 150, "y": 560, "r": 40, "period": 0.4, "color": "#FFD27A"}],
     "objects": [{"id": "s4b", "x": 300, "y": 815, "svg": BED, "scale": 0.9},
                 {"id": "s4h", "x": 130, "y": 560, "svg": HORN, "front": True, "anim": {"sway": 6, "period": 0.1}},
                 {"id": "s4w", "x": 130, "y": 560, "svg": WAVES, "front": True, "anim": {"pulse": 0.25, "period": 0.2}},
                 {"id": "s4k", "x": 440, "y": 520, "svg": BUCKET, "front": True,
                  "keys": [{"at": "to ice water", "rot": -120, "x": 400, "dur": 0.3, "ease": "back"}]},
                 {"id": "s4s", "x": 360, "y": 640, "svg": SPLASH, "front": True, "opacity": 0,
                  "keys": [{"at": "to ice water+0.25", "opacity": 1, "y": 690, "dur": 0.4, "sfx": "swish"},
                           {"at": "and you just keep", "opacity": 0, "dur": 0.4}]},
                 zzz("s4z", 260, 620)],
     "actors": [{"id": "doc", "char": "drlee", "x": 90, "y": 812, "scale": 1.0, "pose": "hold", "face": "determined"},
                {"id": "doc2", "char": "extra", "shirt": "#F4F1FF", "x": 470, "y": 812, "scale": 1.0, "flip": True, "pose": "hold", "face": "focused",
                 "keys": [{"at": "and you just keep", "pose": "facepalm", "face": "bored", "dur": 0.3}]},
                asleep(420, 726, 0.95)]},
    # 5. Year one: the queue around the block (wide, no hero).
    {"start": "Year one,", "bg": "city_day", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.6, "y0": 120}],
     "objects": [{"id": "s5m", "x": 380, "y": 815, "svg": MUSEUM.replace("SLEEPER", "SLEEP CLINIC"), "scale": 0.7}],
     "actors": [{"id": f"q{i}", "char": "extra", "shirt": c, "x": -40 - 46 * i, "y": 815, "scale": 0.55, "pose": "walk_a",
                 "keys": [{"at": 0, "x": 300 - 46 * i, "dur": 4.5, "cycle": "walk", "ease": "linear"}]}
                for i, c in enumerate(["#FF6B6B", "#FFD27A", "#7FB3FF", "#C8FF4D", "#F4F1FF", "#B388FF", "#FFB547"])]},
    # 6. Year 35: Halley's Comet streaks across space (no hero).
    {"start": "Year thirty-five", "bg": "space", "camera": "pan_left", "transition": "zoom",
     "fx": ["stars"],
     "objects": [{"id": "s6c", "x": -150, "y": 380, "svg": COMET, "rot": 20,
                  "keys": [{"at": "Year thirty-five+0.2", "x": 520, "y": 620, "dur": 4.5, "ease": "linear", "sfx": "whoosh"}]}]},
    # 7. Halley's orbit: the comet loops round the Sun again and again (diagram, no hero).
    {"start": "It only comes back", "bg": "void", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 600, "transition": "cut",
     "fx": [{"type": "stars", "n": 40}],
     "objects": [{"id": "s7o", "x": 200, "y": 600, "svg": ORBIT},
                 {"id": "s7s", "x": 140, "y": 600, "svg": SUN, "anim": {"pulse": 0.06, "period": 1.2}},
                 {"id": "s7e", "x": 140, "y": 600, "svg": f"<g transform='translate(90 0)'>{EARTH}</g>", "anim": {"spin": 90}},
                 {"id": "s7k", "x": 140, "y": 600, "svg": f"<g transform='translate(320 0)'>{SMALLCOMET}</g>", "anim": {"spin": 160}}]},
    # 8. Year 60: old Mia sits by your bed writing the letter.
    {"start": "Year sixty", "bg": "dusk", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 16, "color": "#FFE9A8"}, {"type": "rays", "x": 420, "y": 600, "spin": 4, "opacity": 0.1}],
     "objects": [{"id": "s8b", "x": 330, "y": 820, "svg": BED, "scale": 0.95},
                 {"id": "s8e", "x": 160, "y": 640, "svg": ENVELOPE, "scale": 0.6, "front": True, "opacity": 0,
                  "keys": [{"at": "writes you a letter", "opacity": 1, "dur": 0.3}],
                  "anim": {"bob": 3, "period": 1.0}},
                 {"id": "s8p", "x": 190, "y": 630, "svg": PEN, "front": True, "opacity": 0,
                  "keys": [{"at": "writes you a letter", "opacity": 1, "dur": 0.3}], "anim": {"sway": 18, "period": 0.3}}],
     "actors": [{"id": "mia", "char": "mia", "x": 120, "y": 815, "scale": 1.05, "pose": "tired", "face": "sad",
                 "keys": [{"at": "She sits by your bed", "pose": "sit", "face": "happy", "dur": 0.5},
                          {"at": "makes her grandkids", "pose": "point", "face": "determined", "dur": 0.3}]},
                asleep(450, 732, 0.95)]},
    # 9. The envelope glows: the promise (no hero).
    {"start": "give this to them", "bg": "void", "camera": "closeup", "focus_y": 560, "zoom": 1.3, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.2, "color": "#FFE9A8"}, {"type": "embers", "n": 16, "color": "#FFE9A8"}],
     "objects": [{"id": "s9e", "x": 270, "y": 560, "svg": ENVELOPE, "scale": 2.0, "anim": {"bob": 8, "sway": 3, "period": 2.0}}]},
    # 10. Year 200: the museum, you in a glass case, visitors walk by (wide, tiny hero).
    {"start": "Year two hundred", "bg": "void", "camera": "reveal", "cx": 270, "cy": 700, "zoom": 1.9, "transition": "whip", "whip_dir": "right",
     "props": ("<rect x='0' y='820' width='540' height='140' fill='#3A3644'/>"
               + "".join(f"<rect x='{x}' y='420' width='40' height='400' fill='#C9C4D9' stroke='{INK}' stroke-width='5'/>" for x in (20, 480))
               + f"<path d='M120 770 Q270 800 420 770' stroke='#C0504D' stroke-width='6' fill='none'/>"),
     "fx": [{"type": "dust", "n": 14, "speed": 0.4}],
     "objects": [{"id": "s10b", "x": 270, "y": 760, "svg": BED, "scale": 0.8},
                 {"id": "s10g", "x": 270, "y": 790, "svg": "<rect x='-140' y='-180' width='280' height='180' fill='#9BF6FF' opacity='.16' stroke='#141218' stroke-width='5'/>", "front": True},
                 zzz("s10z", 250, 600)],
     "actors": [asleep(370, 690, 0.8),
                {"id": "v1", "char": "extra", "shirt": "#FFB547", "x": -40, "y": 860, "scale": 0.8, "pose": "walk_a",
                 "keys": [{"at": "Year two hundred", "x": 600, "dur": 6.5, "cycle": "walk", "ease": "linear"}]}]},
    # 11. Your old phone in its own glass case (no hero).
    {"start": "and your old phone", "bg": "void", "camera": "zoom_in", "zoom": 1.3, "cx": 270, "cy": 560, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 500, "spin": 5, "opacity": 0.12}, {"type": "dust", "n": 12}],
     "objects": [{"id": "s11c", "x": 270, "y": 640, "svg": CASE, "scale": 1.4},
                 {"id": "s11p", "x": 270, "y": 520, "svg": DEADPHONE, "scale": 1.3, "anim": {"spin": 20}},
                 {"id": "s11v", "x": 90, "y": 760, "svg": VASE, "scale": 0.9}]},
    # 12. Year 300: the scientists vote (lab, once).
    {"start": "Year three hundred", "bg": "lab", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 40, "period": 1.0, "color": "#C8FF4D"}],
     "objects": [{"id": "s12q", "x": 270, "y": 520, "svg": QMARK, "anim": {"bob": 8, "period": 0.8}, "opacity": 1,
                  "keys": [{"at": "They let you sleep", "opacity": 0, "dur": 0.3}]}],
     "actors": [{"id": f"sc{i}", "char": "extra", "shirt": "#F4F1FF", "x": 90 + 120 * i, "y": 830, "scale": 0.95, "pose": "think",
                 "face": "focused", "flip": i > 1,
                 "keys": [{"at": f"or let you finish+{0.15*i:.2f}", "pose": "reach_up", "face": "happy", "dur": 0.2}]}
                for i in range(4)]},
    # 13. DO NOT DISTURB sign swinging over your sleeping face (close).
    {"start": "They let you sleep", "bg": "night_city", "camera": "zoom_in", "zoom": 1.35, "cx": 280, "cy": 680, "transition": "cut",
     "fx": ["stars"],
     "objects": [{"id": "s13b", "x": 270, "y": 815, "svg": BED},
                 {"id": "s13s", "x": 230, "y": 700, "svg": SIGN, "scale": 0.8, "front": True, "opacity": 0,
                  "keys": [{"at": "and hang a sign", "opacity": 1, "dur": 0.2, "sfx": "click"}],
                  "anim": {"sway": 10, "period": 1.2}},
                 zzz("s13z", 320, 600)],
     "actors": [asleep(410, 728, 1.05)]},
    # 14. The problem: a speech bubble whose words glitch away (no hero).
    {"start": "But here's the problem", "bg": "void", "camera": "drift", "transition": "flash",
     "fx": ["glitch", {"type": "dust", "n": 16}],
     "objects": [{"id": "s14b", "x": 270, "y": 560, "svg": BUBBLE + word("HELLO!", 52), "scale": 1.4, "anim": {"bob": 6, "period": 1.6}},
                 {"id": "s14g", "x": 270, "y": 560, "svg": BUBBLE + word("ҺЄԼԼΘ?", 52, "#5B6C8F"), "scale": 1.4, "opacity": 0, "front": True,
                  "keys": [{"at": "nobody thinks about", "opacity": 1, "dur": 0.15, "sfx": "glitch"}], "anim": {"flicker": 0.4, "period": 0.2}}]},
    # 15. A thousand years ago: a castle and an Old English scroll (no hero).
    {"start": "A thousand years ago", "bg": "dusk", "camera": "tilt_down", "from_y": 420, "to_y": 600, "zoom": 1.2, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 0.5, "opacity": 0.5, "y0": 160}, {"type": "embers", "n": 10, "color": "#FFB547"}],
     "objects": [{"id": "s15c", "x": 270, "y": 820, "svg": CASTLE, "scale": 0.9},
                 {"id": "s15s", "x": 270, "y": 560, "svg": SCROLL, "scale": 1.2, "front": True, "opacity": 0,
                  "keys": [{"at": "spoke Old English", "opacity": 1, "y": 540, "dur": 0.4}], "anim": {"bob": 5, "period": 1.5}}]},
    # 16. Your words going out of date: bubbles above the sleeper fade one by one.
    {"start": "So while you sleep", "bg": "night_city", "camera": "pan_left", "transition": "cut",
     "fx": ["stars", {"type": "glitch"}],
     "objects": [{"id": "s16b", "x": 270, "y": 815, "svg": BED, "scale": 0.9}]
     + [{"id": f"s16w{i}", "x": 110 + 105 * i, "y": 520 - 40 * (i % 2), "svg": BUBBLE + word(w, 46), "scale": 0.55,
         "anim": {"bob": 6, "period": 1.2 + 0.2 * i},
         "keys": [{"at": f"slowly going+{0.35*i:.2f}", "opacity": 0.15, "dur": 0.5}]}
        for i, w in enumerate(["OK", "LOL", "COOL", "BRO"])],
     "actors": [asleep(400, 734, 0.95)]},
    # 17. Year 500: Voyager drifts through the dark (no hero).
    {"start": "Year five hundred", "bg": "space", "camera": "push", "transition": "zoom",
     "fx": [{"type": "stars", "speed": 1.6, "dx": -1}],
     "objects": [{"id": "s17v", "x": 340, "y": 560, "svg": VOYAGER, "scale": 1.6, "anim": {"drift": [-14, -4], "sway": 4, "period": 4}}]},
    # 18. Forty thousand years to the nearest close pass (no hero).
    {"start": "It won't pass close", "bg": "void", "camera": "pull", "transition": "cut",
     "fx": [{"type": "stars", "n": 70}, {"type": "pulse", "x": 430, "y": 380, "r": 30, "period": 1.6, "color": "#FFE9A8"}],
     "objects": [{"id": "s18v", "x": 120, "y": 680, "svg": VOYAGER, "scale": 0.35, "anim": {"drift": [6, -3]}},
                 {"id": "s18s", "x": 430, "y": 380, "svg": STAR, "anim": {"pulse": 0.15, "period": 1.6}},
                 {"id": "s18d", "x": 140, "y": 660, "svg": "<path d='M0 0 L280 -270' stroke='#9BF6FF' stroke-width='4' stroke-dasharray='10 14' opacity='.6'/>"}]},
    # 19. Year 900: the Moon slips away from Earth (no hero).
    {"start": "Year nine hundred", "bg": "earth_orbit", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "s19m", "x": 270, "y": 460, "svg": MOON, "scale": 0.9, "anim": {"spin": 6},
                  "keys": [{"at": "drifted about", "x": 360, "dur": 4.0, "ease": "inout"}]},
                 {"id": "s19r", "x": 120, "y": 600, "svg": RULER, "opacity": 0, "front": True,
                  "keys": [{"at": "farther from Earth", "opacity": 1, "dur": 0.3}], "anim": {"pulse": 0.06, "period": 0.8}}]},
    # 20. Year 1000: your eyes snap open (closeup, flash).
    {"start": "Year one thousand", "bg": "future_city", "camera": "zoom_in", "zoom": 1.7, "cx": 300, "cy": 700, "transition": "flash",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 60, "period": 1.0, "color": "#C8FF4D"}],
     "objects": [{"id": "s20b", "x": 270, "y": 815, "svg": BED}],
     "actors": [asleep(410, 728, 1.05, keys=[{"at": "Your eyes open", "face": "shocked", "dur": 0.1, "sfx": "chime"}])]},
    # 21. A crowd of the future, talking fast; you sit up confused.
    {"start": "A crowd is staring", "bg": "future_city", "camera": "drift", "transition": "cut",
     "fx": [{"type": "embers", "n": 14, "color": "#B388FF"}],
     "objects": [{"id": "s21b", "x": 300, "y": 815, "svg": BED, "scale": 0.9},
                 {"id": "s21g", "x": 110, "y": 480, "svg": GLYPHS, "scale": 0.8, "anim": {"bob": 6, "flicker": 0.2, "period": 0.5}},
                 {"id": "s21h", "x": 420, "y": 450, "svg": GLYPHS, "scale": 0.7, "anim": {"bob": 6, "period": 0.7}}],
     "actors": [{"id": "c1", "char": "extra", "shirt": "#B388FF", "x": 70, "y": 815, "scale": 0.95, "pose": "point", "face": "shocked"},
                {"id": "c2", "char": "extra", "shirt": "#9BF6FF", "x": 470, "y": 815, "scale": 0.95, "flip": True, "pose": "think", "face": "focused"},
                hero(300, 772, 1.0, pose="sit", face="shocked",
                     keys=[{"at": "you can't understand", "pose": "shrug", "face": "worried", "dur": 0.25}])]},
    # 22. A girl who looks just like Mia steps forward with the old envelope (reveal).
    {"start": "Then a girl steps forward", "bg": "future_city", "camera": "reveal", "focus": "girl", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "rays", "x": 160, "y": 560, "spin": 6, "opacity": 0.14, "color": "#FFE9A8"}],
     "objects": [{"id": "s22e", "x": 0, "y": 0, "svg": OLDENV, "scale": 0.55, "front": True,
                  "keys": [{"at": 0, "attach": "girl.hand", "dx": 10, "dy": -10}]}],
     "actors": [{"id": "girl", "char": "mia", "x": -40, "y": 815, "scale": 1.05, "pose": "walk_a", "face": "happy",
                 "keys": [{"at": "Then a girl", "x": 160, "dur": 1.2, "cycle": "walk"},
                          {"at": "holding an old", "cycle": None, "pose": "hold", "dur": 0.2}]},
                hero(400, 815, 1.0, flip=True, pose="idle", face="worried",
                     keys=[{"at": "holding an old", "face": "shocked", "dur": 0.15}])]},
    # 23. Forty generations: the envelope passes hand to hand along a line of ancestors (no hero).
    {"start": "Her family has passed it down", "bg": "void", "camera": "pan_left", "transition": "zoom",
     "fx": [{"type": "dust", "n": 14, "color": "#FFE9A8"}],
     "objects": [{"id": f"s23f{i}", "x": 30 + 60 * i, "y": 720, "svg": CHAIN_FIG, "scale": 1.3} for i in range(9)]
     + [{"id": "s23e", "x": 30, "y": 640, "svg": OLDENV, "scale": 0.45, "front": True, "anim": {"bob": 6, "period": 0.4},
         "keys": [{"at": "Her family has passed", "x": 510, "dur": 3.0, "ease": "linear"}]}]},
    # 24. It's Mia's letter: the envelope glows open.
    {"start": "It's Mia's letter", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.2, "color": "#FFE9A8"}, {"type": "embers", "n": 20, "color": "#FFE9A8"}],
     "objects": [{"id": "s24e", "x": 270, "y": 560, "svg": OLDENV, "scale": 2.0, "anim": {"bob": 6, "period": 1.6},
                  "keys": [{"at": "She unfolds it", "opacity": 0, "scale": 2.4, "dur": 0.3}]},
                 {"id": "s24l", "x": 270, "y": 560, "svg": LETTER, "scale": 0.4, "opacity": 0, "front": True,
                  "keys": [{"at": "She unfolds it", "opacity": 1, "scale": 1.3, "dur": 0.4, "ease": "back", "sfx": "swish"}],
                  "anim": {"bob": 4, "period": 2.0}}]},
    # 25. Loop: back to the opening bedroom shot as the punch line lands.
    dict(bedroom_opening("s25", start="I told you", transition="zoom")),
]
# final scene: same frame as the opening, the letter fluttering on the nightstand side
scenes[-1]["objects"].append({"id": "s25l", "x": 120, "y": 640, "svg": LETTER, "scale": 0.35, "front": True, "anim": {"sway": 4, "bob": 4, "period": 1.6}})

hud = [
    {"type": "title", "at": 0.05, "until": "You don't age", "small": "WHAT IF YOU SLEPT FOR", "text": "1,000 YEARS?",
     "color": "#9BF6FF", "size": 92, "top": 150},
    marker("Year one,", "people line up", "1"),
    marker("Year thirty-five", "It only comes back", "35"),
    ttl("about thirteen times", "Year sixty", "13 TIMES", small="HALLEY'S COMET, MISSED", color="#9BF6FF", size=96),
    marker("Year sixty", "She sits by", "60", color="#FFE9A8"),
    marker("Year two hundred", "and your old phone", "200"),
    marker("Year three hundred", "the scientists hold", "300"),
    ttl("spoke Old English", "So while you sleep", "OLD ENGLISH", small="1,000 YEARS AGO", color="#FFB547", size=84),
    marker("Year five hundred", "the spacecraft", "500"),
    ttl("seventeen kilometers", "It won't pass", "17 KM/S", small="VOYAGER 1", color="#C8FF4D", size=96),
    ttl("forty thousand years", "Year nine hundred", "40,000 YEARS", small="TO PASS CLOSE TO A STAR", color="#FFE9A8", size=80),
    ttl("almost four centimeters", "Year one thousand", "3.8 CM", small="MOON DRIFTS AWAY EACH YEAR", color="#C8FF4D", size=96),
    marker("Year one thousand", "Your eyes open", "1,000", color="#C8FF4D", size=96),
    ttl("forty generations", "and she learned", "40 GENERATIONS", color="#FFE9A8", size=76),
]

ep.update({
    "ep": 56,
    "voiceover": "voiceover.wav",
    "accent": "#9BF6FF",
    "show_ep": False,
    "thumbnail": "Your eyes open+0.4",
    "highlights": {"a thousand years": "amber", "thirteen times": "green", "Old English": "amber",
                   "forty thousand years": "green", "forty generations": "amber", "oversleep": "green"},
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "But here's the problem"},
              {"track": "music/home.mp3", "at": "Year one thousand"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "to ice water+0.3", "amp": 10, "dur": 0.4},
               {"at": "Your eyes open", "amp": 14, "dur": 0.5}],
    "flashes": [{"at": "Year one thousand", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
