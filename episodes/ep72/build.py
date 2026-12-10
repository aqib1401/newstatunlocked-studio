import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"


def txt(t, size=40, col="#F4F1FF", y=14):
    return f"<text x='0' y='{y}' text-anchor='middle' {FONT} font-size='{size}' fill='{col}' stroke='{INK}' stroke-width='2'>{t}</text>"


# ---------- props ----------
DIAL = (f"<circle r='150' fill='#2A2140' stroke='{INK}' stroke-width='8'/>"
        f"<circle r='138' fill='none' stroke='#FFD27A' stroke-width='4' stroke-dasharray='6 14'/>"
        + "".join(
            f"<g transform='rotate({i * 36})'><text x='0' y='-92' text-anchor='middle' {FONT} font-size='34' fill='{c}'>{a}</text></g>"
            for i, (a, c) in enumerate([("5", "#C8FF4D"), ("17", "#7FD1FF"), ("28", "#FFD27A"), ("42", "#FF8FA3"), ("55", "#C8FF4D"),
                                        ("63", "#7FD1FF"), ("70", "#FFD27A"), ("81", "#FF8FA3"), ("95", "#C8FF4D"), ("?", "#F4F1FF")]))
        + f"<circle r='34' fill='#FFD27A' stroke='{INK}' stroke-width='6'/>")
POINTER = f"<path d='M-22 0 L22 0 L0 40 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
CLOCK = (f"<circle cx='-52' cy='-62' r='26' fill='#FFD27A' stroke='{INK}' stroke-width='6'/>"
         f"<circle cx='52' cy='-62' r='26' fill='#FFD27A' stroke='{INK}' stroke-width='6'/>"
         f"<circle r='76' fill='#FF6B6B' stroke='{INK}' stroke-width='7'/>"
         f"<circle r='60' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M0 0 L0 -40 M0 0 L28 10' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
         f"<path d='M-50 70 L-62 92 M50 70 L62 92' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
BED = (f"<rect x='150' y='690' width='340' height='70' rx='10' fill='#5A7BD8' stroke='{INK}' stroke-width='5'/>"
       f"<rect x='150' y='640' width='80' height='60' rx='14' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
       f"<rect x='150' y='760' width='18' height='50' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
       f"<rect x='472' y='760' width='18' height='50' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>")
BLANKET = f"<path d='M-150 -30 Q0 -70 170 -30 L170 30 L-150 30 Z' fill='#7FA8FF' stroke='{INK}' stroke-width='5'/>"
QMARK = f"<text x='0' y='30' text-anchor='middle' {FONT} font-size='110' fill='#FFD27A' stroke='{INK}' stroke-width='4'>?</text>"
SUNRISE = (f"<circle r='110' fill='#FFB547' stroke='{INK}' stroke-width='7'/>"
           + "".join(f"<path d='M0 -130 L0 -170' stroke='#FFD27A' stroke-width='10' stroke-linecap='round' transform='rotate({a})'/>" for a in range(0, 360, 30)))
SWITCH = (f"<rect x='370' y='330' width='46' height='70' rx='8' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
          f"<rect x='385' y='348' width='16' height='30' rx='4' fill='#C9C4D8' stroke='{INK}' stroke-width='4'/>")
PJ = (f"<path d='M-110 -120 L-40 -140 Q0 -110 40 -140 L110 -120 L150 0 L100 20 L90 -40 L90 150 L-90 150 L-90 -40 L-100 20 L-150 0 Z' "
      f"fill='#9B7BFF' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.92'/>"
      + "".join(f"<circle cx='{x}' cy='{y}' r='10' fill='#FFD27A'/>" for x, y in [(-50, -60), (40, 0), (-30, 80), (50, 100), (0, -100)]))
KITCHEN = (f"<rect x='0' y='560' width='540' height='18' fill='#C9A24C' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='0' y='578' width='540' height='190' fill='#E8D2A6' stroke='{INK}' stroke-width='5'/>"
           + "".join(f"<rect x='{20 + i * 130}' y='600' width='110' height='150' rx='8' fill='#D9BC86' stroke='{INK}' stroke-width='4'/>" for i in range(4))
           + f"<rect x='60' y='380' width='160' height='120' rx='8' fill='#7FD1FF' stroke='{INK}' stroke-width='5'/>")
PRINT = ("<g fill='none' stroke='#C8FF4D' stroke-width='9' stroke-linecap='round'>"
         + "".join(f"<path d='M{-r} {r * 0.4} Q{-r} {-r * 1.2} 0 {-r * 1.2} Q{r} {-r * 1.2} {r} {r * 0.4}'/>" for r in (20, 45, 70, 95, 120))
         + "<path d='M-145 40 Q-150 -150 0 -165 Q150 -150 145 40'/>"
         + "<path d='M-130 100 Q-120 160 -60 170 M130 100 Q120 160 60 170 M-20 60 L-20 140 M20 60 L20 140'/></g>")


def card(year, col):
    return (f"<rect x='-90' y='-120' width='180' height='240' rx='10' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='scale(0.55) translate(0 -10)'>{PRINT.replace('#C8FF4D', col)}</g>"
            f"<text x='0' y='100' text-anchor='middle' {FONT} font-size='34' fill='{INK}'>{year}</text>")


CHECK = f"<path d='M-40 0 L-10 30 L45 -35' stroke='#C8FF4D' stroke-width='16' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
CANE = f"<path d='M0 -70 L0 90 M0 -70 Q0 -96 22 -96 Q40 -96 40 -78' stroke='#8A5A3A' stroke-width='10' fill='none' stroke-linecap='round'/>"
RULER = (f"<rect x='60' y='420' width='46' height='400' fill='#FFD27A' stroke='{INK}' stroke-width='5'/>"
         + "".join(f"<path d='M60 {430 + i * 20} L{80 if i % 5 else 96} {430 + i * 20}' stroke='{INK}' stroke-width='3'/>" for i in range(20)))


def spine(gap):
    out = ""
    y = -200
    for i in range(6):
        out += f"<rect x='-60' y='{y}' width='120' height='46' rx='12' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
        y += 46
        if i < 5:
            out += f"<ellipse cx='0' cy='{y + gap / 2}' rx='52' ry='{max(gap / 2, 3)}' fill='#FF8FA3' stroke='{INK}' stroke-width='4'/>"
            y += gap
    return out


SPINE_TALL = spine(26)
SPINE_SHORT = spine(8)
PHONE = (f"<rect x='-110' y='-190' width='220' height='380' rx='28' fill='#2A2140' stroke='{INK}' stroke-width='8'/>"
         f"<rect x='-92' y='-160' width='184' height='310' rx='10' fill='#F4F1FF'/>"
         + "".join(f"<rect x='-76' y='{-140 + i * 34}' width='{150 - (i % 3) * 30}' height='14' rx='7' fill='#7A748C' opacity='0.55'/>"
                   f"<rect x='-70' y='{-136 + i * 34}' width='{150 - (i % 3) * 30}' height='14' rx='7' fill='#7A748C' opacity='0.3'/>" for i in range(8)))
EYE = (f"<path d='M-170 0 Q0 -130 170 0 Q0 130 -170 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='8'/>"
       f"<circle r='62' fill='#4F7BFF' stroke='{INK}' stroke-width='6'/><circle r='28' fill='{INK}'/>"
       f"<ellipse rx='40' ry='22' fill='#FFD27A' opacity='0.7' stroke='{INK}' stroke-width='3'/><circle cx='-16' cy='-18' r='9' fill='#F4F1FF'/>")
GLASSES = (f"<g fill='#7FD1FF' fill-opacity='0.35' stroke='{INK}' stroke-width='8'>"
           f"<circle cx='-70' cy='0' r='56'/><circle cx='70' cy='0' r='56'/></g>"
           f"<path d='M-14 -6 Q0 -20 14 -6 M-126 -10 L-170 -30 M126 -10 L170 -30' stroke='{INK}' stroke-width='8' fill='none' stroke-linecap='round'/>")
SOFA = (f"<rect x='300' y='640' width='220' height='110' rx='18' fill='#B8576A' stroke='{INK}' stroke-width='5'/>"
        f"<rect x='300' y='700' width='220' height='60' rx='10' fill='#C9677A' stroke='{INK}' stroke-width='5'/>")
TROPHY = (f"<path d='M-40 -60 L40 -60 L34 0 Q0 30 -34 0 Z' fill='#FFD27A' stroke='{INK}' stroke-width='6'/>"
          f"<rect x='-10' y='14' width='20' height='30' fill='#FFD27A' stroke='{INK}' stroke-width='5'/>"
          f"<rect x='-34' y='44' width='68' height='16' rx='4' fill='#C9A24C' stroke='{INK}' stroke-width='5'/>")


def book(col, w=170):
    return (f"<rect x='{-w / 2}' y='-18' width='{w}' height='36' rx='5' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='{-w / 2 + 12}' y='-8' width='{w - 40}' height='6' fill='#F4F1FF' opacity='0.6'/>")


BIGCLOCK = (f"<circle r='110' fill='#F4F1FF' stroke='{INK}' stroke-width='8'/>"
            + "".join(f"<path d='M0 -92 L0 -78' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<path d='M0 0 L0 -74 M0 0 L0 -56' stroke='{INK}' stroke-width='9' stroke-linecap='round'/><circle r='10' fill='{INK}'/>")
MOON = f"<path d='M0 -60 A60 60 0 1 0 50 34 A48 48 0 1 1 0 -60 Z' fill='#FFE9A8' stroke='{INK}' stroke-width='5'/>"
ROOF = f"<rect x='0' y='780' width='540' height='180' fill='#2A2140' stroke='{INK}' stroke-width='5'/>"
DESK = (f"<rect x='130' y='690' width='280' height='18' rx='4' fill='#C9A24C' stroke='{INK}' stroke-width='5'/>"
        f"<rect x='150' y='708' width='14' height='100' fill='#8A6A2C' stroke='{INK}' stroke-width='4'/>"
        f"<rect x='376' y='708' width='14' height='100' fill='#8A6A2C' stroke='{INK}' stroke-width='4'/>")
BOARD7 = (f"<rect x='40' y='440' width='460' height='150' rx='8' fill='#2F5A46' stroke='{INK}' stroke-width='6'/>"
          f"<text x='270' y='530' text-anchor='middle' {FONT} font-size='52' fill='#F4F1FF' opacity='0.85'>7:00 AM</text>")
ZZZ = f"<text x='0' y='0' {FONT} font-size='54' fill='#7FD1FF' stroke='{INK}' stroke-width='3'>Z z z</text>"
SHOP = (f"<rect x='250' y='440' width='270' height='330' fill='#E8D2A6' stroke='{INK}' stroke-width='6'/>"
        f"<rect x='250' y='420' width='270' height='50' fill='#FF6B6B' stroke='{INK}' stroke-width='6'/>"
        f"<text x='385' y='456' text-anchor='middle' {FONT} font-size='30' fill='#F4F1FF'>SHOP</text>"
        f"<rect x='290' y='520' width='120' height='120' fill='#7FD1FF' stroke='{INK}' stroke-width='5'/>")
SPEAKER = (f"<rect x='-50' y='-60' width='100' height='120' rx='14' fill='#3A3350' stroke='{INK}' stroke-width='6'/>"
           f"<circle cy='-20' r='18' fill='#7A748C' stroke='{INK}' stroke-width='4'/><circle cy='28' r='26' fill='#7A748C' stroke='{INK}' stroke-width='4'/>")
HIWAVE = "".join(f"<path d='M{60 + i * 34} -{30 + i * 14} Q{78 + i * 40} 0 {60 + i * 34} {30 + i * 14}' stroke='#FF8FA3' stroke-width='6' fill='none' stroke-linecap='round'/>" for i in range(5))
FINISH = (f"<rect x='420' y='600' width='14' height='220' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
          f"<rect x='434' y='600' width='70' height='44' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
          + "".join(f"<rect x='{434 + (i % 4) * 17.5}' y='{600 + (i // 4) * 22}' width='17.5' height='22' fill='{INK}'/>" for i in range(8) if (i + i // 4) % 2 == 0))
CHESS = (f"<rect x='190' y='660' width='160' height='16' fill='#8A6A2C' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='262' y='676' width='16' height='130' fill='#8A6A2C' stroke='{INK}' stroke-width='5'/>"
         + "".join(f"<rect x='{200 + (i % 4) * 35}' y='{640 - (i // 4) * 0}' width='35' height='20' fill='{('#F4F1FF' if i % 2 else INK)}'/>" for i in range(4)))
PAWN = (f"<circle cy='-30' r='14' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
        f"<path d='M-14 -16 L14 -16 L20 14 L-20 14 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
CAKE = (f"<rect x='-120' y='-40' width='240' height='100' rx='12' fill='#FF8FA3' stroke='{INK}' stroke-width='7'/>"
        f"<path d='M-120 -20 Q-90 10 -60 -20 Q-30 10 0 -20 Q30 10 60 -20 Q90 10 120 -20' stroke='#F4F1FF' stroke-width='10' fill='none'/>"
        f"<rect x='-130' y='60' width='260' height='16' rx='6' fill='#C9C4D8' stroke='{INK}' stroke-width='5'/>"
        f"<rect x='-10' y='-110' width='20' height='70' fill='#7FD1FF' stroke='{INK}' stroke-width='5'/>"
        f"<path d='M0 -150 Q16 -126 0 -112 Q-16 -126 0 -150 Z' fill='#FFB547' stroke='{INK}' stroke-width='4'/>")
CAL = (f"<rect x='-180' y='-150' width='360' height='300' rx='14' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
       f"<rect x='-180' y='-150' width='360' height='56' rx='14' fill='#FF6B6B' stroke='{INK}' stroke-width='7'/>"
       f"<text x='0' y='-110' text-anchor='middle' {FONT} font-size='30' fill='#F4F1FF'>365 MORNINGS</text>"
       + "".join(f"<rect x='{-160 + (i % 7) * 46}' y='{-80 + (i // 7) * 44}' width='38' height='36' rx='5' fill='{['#C8FF4D', '#7FD1FF', '#FFD27A', '#FF8FA3'][(i * 7) % 4]}' stroke='{INK}' stroke-width='3'/>" for i in range(35)))


def age_badge(n, col):
    return (f"<circle r='54' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<text x='0' y='16' text-anchor='middle' {FONT} font-size='46' fill='{INK}'>{n}</text>")


# ---------- helpers ----------
def hero(x, y, scale, aid="hero", **kw):
    a = {"id": aid, "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#FFD27A", size=74, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def marker(at, until, morning, age, color):
    return {"type": "marker", "at": at, "until": until, "label": f"MORNING {morning}", "text": f"AGE {age}", "color": color}


def pop_in(oid, x, y, svg, at, **kw):
    o = {"id": oid, "x": x, "y": y, "svg": svg, "opacity": 0, "scale": 0.4,
         "keys": [{"at": at, "opacity": 1, "scale": kw.pop("scale", 1.0), "dur": 0.25, "ease": "back"}]}
    o.update(kw)
    return o


def dial_scene(sid, start=None, **kw):
    s = {"bg": "void", "camera": "static",
         "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.14, "color": "#FFD27A"}, {"type": "dust", "n": 16}],
         "objects": [{"id": "dl" + sid, "x": 270, "y": 650, "scale": 1.15, "svg": DIAL, "anim": {"spin": 260}},
                     {"id": "pt" + sid, "x": 270, "y": 452, "svg": POINTER, "anim": {"bob": 4, "period": 0.3}},
                     {"id": "ck" + sid, "x": 420, "y": 800, "scale": 0.8, "svg": CLOCK, "anim": {"sway": 12, "period": 0.12}}]}
    if start:
        s["start"] = start
    s.update(kw)
    return s


def morning_scene(start, bg, sid, **kw):
    s = {"start": start, "bg": bg, "camera": "tilt_up", "from_y": 760, "to_y": 520, "transition": "whip", "whip_dir": "right",
         "fx": [{"type": "rays", "x": 270, "y": 700, "spin": 8, "opacity": 0.16, "color": "#FFD27A"}],
         "objects": [{"id": "sun" + sid, "x": 270, "y": 900, "scale": 0.9, "svg": SUNRISE, "anim": {"spin": 14},
                      "keys": [{"at": start, "y": 680, "dur": 2.0, "ease": "out"}]}]}
    s.update(kw)
    return s


OLD = dict(pose="tired", face="neutral")

scenes = [
    # 1 dial + alarm clock, title
    dial_scene("1", transition="none", cam_start={"zoom": 1.35, "cx": 270, "cy": 600},
               cam=[{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 2.4, "ease": "out"}]),
    # 2 asleep in bed, question mark
    {"start": "Anywhere from five", "bg": "warm_interior", "props": BED, "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 14}],
     "objects": [{"id": "q2", "x": 330, "y": 520, "svg": QMARK, "anim": {"bob": 10, "pulse": 0.08, "period": 1.0}},
                 {"id": "bk2", "x": 340, "y": 716, "svg": BLANKET, "front": True}],
     "actors": [hero(430, 672, 0.95, pose="idle", face="neutral", rot=-90, shadow=False)]},
    # 3 morning one
    morning_scene("Morning one", "dusk", "3"),
    # 4 tiny you in huge pajamas
    {"start": "Your pajamas", "bg": "warm_interior", "props": SWITCH, "camera": "zoom_in", "cx": 300, "cy": 640, "zoom": 1.2,
     "transition": "cut", "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "pj4", "x": 250, "y": 690, "svg": PJ, "front": False, "scale": 0.85, "anim": {"sway": 3, "period": 0.8},
                  "keys": [{"at": "the light switch", "x": 300, "y": 700, "dur": 0.4}]}],
     "actors": [hero(250, 812, 0.72, pose="idle", face="worried",
                     keys=[{"at": "the light switch", "x": 340, "dur": 0.4, "cycle": "walk"},
                           {"at": "way out of reach", "cycle": None, "pose": "reach_up", "face": "determined", "dur": 0.15,
                            "lift": 18, "arc": 30}])]},
    # 5 kitchen, mom screams
    {"start": "and when you run downstairs", "bg": "cool_interior", "props": KITCHEN, "camera": "drift", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 10}],
     "actors": [hero(60, 812, 0.72, pose="run_a", face="happy",
                     keys=[{"at": "run downstairs", "x": 220, "dur": 0.9, "cycle": "run"},
                           {"at": "your mom screams", "cycle": None, "pose": "wave", "face": "happy", "dur": 0.15}]),
                {"id": "mom", "char": "mom", "x": 390, "y": 812, "scale": 1.25, "flip": True, "pose": "hold", "face": "neutral",
                 "keys": [{"at": "your mom screams", "pose": "cheer", "face": "shocked", "dur": 0.1, "lift": 14}]}]},
    # 6 fingerprint swirl
    {"start": "So how do you prove", "bg": "space", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.25, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 80, "period": 1.0, "color": "#C8FF4D"}],
     "objects": [{"id": "fp6", "x": 270, "y": 610, "scale": 1.4, "svg": PRINT, "anim": {"spin": 18, "pulse": 0.04, "period": 1.2}}]},
    # 7 police match across decades
    {"start": "which is how police", "bg": "night_city", "camera": "pan_right", "transition": "cut",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 600, "r": 50, "period": 0.8, "color": "#7FD1FF"}],
     "objects": [{"id": "c7a", "x": 150, "y": 600, "svg": card("1990", "#2F5A46"), "rot": -6, "anim": {"bob": 6, "period": 1.4}},
                 {"id": "c7b", "x": 390, "y": 600, "svg": card("2026", "#2F5A46"), "rot": 6, "anim": {"bob": 6, "period": 1.6}},
                 pop_in("ok7", 270, 600, CHECK, "decades apart", scale=1.6, front=True)]},
    # 8 mom sits down
    {"start": "Your mom checks", "bg": "cool_interior", "props": KITCHEN, "camera": "closeup", "focus": "mom", "zoom": 1.7,
     "transition": "cut", "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "fp8", "x": 160, "y": 600, "scale": 0.4, "svg": PRINT, "anim": {"spin": 30}}],
     "actors": [{"id": "mom", "char": "mom", "x": 330, "y": 812, "scale": 1.3, "flip": True, "pose": "think", "face": "worried",
                 "keys": [{"at": "has to sit down", "pose": "sit", "face": "shocked", "dur": 0.4, "sfx": "thud"}]},
                hero(150, 812, 0.72, pose="point", face="smug")]},
    # 9 morning two
    morning_scene("Morning two", "earth_orbit", "9", fx=["stars"]),
    # 10 old you shrinks by the ruler
    {"start": "You stand up", "bg": "day_park", "props": RULER, "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "cn10", "x": 330, "y": 740, "svg": CANE, "front": True, "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": 60}]}],
     "actors": [hero(250, 812, 1.3, pose="idle", face="neutral",
                     keys=[{"at": "a few centimeters shorter", "scale": 1.18, "pose": "tired", "face": "shocked", "dur": 0.8, "ease": "inout"}])]},
    # 11 spine discs flatten
    {"start": "because the soft pads", "bg": "lab", "camera": "static", "transition": "cut",
     "fx": [{"type": "dust", "n": 16, "color": "#FF8FA3"}],
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 560},
     "cam": [{"at": "slowly flatten", "zoom": 1.15, "cx": 270, "cy": 600, "dur": 1.5}],
     "objects": [{"id": "sp11", "x": 270, "y": 640, "scale": 1.05, "svg": SPINE_TALL, "anim": {"sway": 2, "period": 2.0},
                  "keys": [{"at": "slowly flatten", "opacity": 0, "dur": 1.0}]},
                 {"id": "sp11b", "x": 270, "y": 716, "scale": 1.05, "svg": SPINE_SHORT, "opacity": 0, "anim": {"sway": 2, "period": 2.0},
                  "keys": [{"at": "slowly flatten", "opacity": 1, "dur": 1.0}]}]},
    # 12 blurry phone then the eye
    {"start": "The words on your phone", "bg": "night_city", "camera": "drift", "transition": "cut",
     "fx": ["stars"],
     "objects": [{"id": "ph12", "x": 270, "y": 600, "svg": PHONE, "anim": {"sway": 3, "bob": 4, "period": 0.9},
                  "keys": [{"at": "because the lens", "opacity": 0, "scale": 0.6, "dur": 0.3}]},
                 pop_in("ey12", 270, 600, EYE, "because the lens", scale=1.2, anim={"pulse": 0.05, "period": 0.8})]},
    # 13 reading glasses
    {"start": "That's why most people", "bg": "city_day", "camera": "push", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 8, "opacity": 0.12, "color": "#7FD1FF"}],
     "objects": [{"id": "gl13", "x": 270, "y": 300, "scale": 1.3, "svg": GLASSES, "rot": -20, "anim": {"bob": 8, "period": 1.2},
                  "keys": [{"at": "That's why most people", "y": 620, "rot": 0, "dur": 0.9, "ease": "out"}]}]},
    # 14 quiz night
    {"start": "But that night", "bg": "warm_interior", "props": SOFA, "camera": "pull", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "confetti", "n": 30}],
     "objects": [pop_in("tr14", 160, 470, TROPHY, "crush your whole family", scale=1.3, anim={"bob": 6, "period": 0.8}, front=True)],
     "actors": [hero(160, 812, 1.18, pose="tired", face="smug",
                     keys=[{"at": "crush your whole family", "pose": "cheer", "face": "happy", "dur": 0.15}]),
                {"id": "mom", "char": "mom", "x": 360, "y": 790, "scale": 1.0, "flip": True, "pose": "sit", "face": "shocked"},
                {"id": "ex14", "char": "extra", "shirt": "#7FA8FF", "x": 460, "y": 790, "scale": 1.0, "flip": True, "pose": "sit", "face": "sad"}]},
    # 15 books stack up
    {"start": "People tend to know", "bg": "sky", "camera": "tilt_up", "from_y": 760, "to_y": 520, "transition": "cut",
     "fx": [{"type": "embers", "n": 20, "color": "#FFD27A"}],
     "objects": [{"id": f"bk15{i}", "x": 270 + ((i % 3) - 1) * 14, "y": 820 - i * 40, "svg": book(["#FF6B6B", "#4F7BFF", "#C8FF4D", "#FFD27A", "#9B7BFF", "#FF8FA3"][i % 6]),
                  "opacity": 0, "keys": [{"at": f"People tend to know+{0.25 * i:.2f}", "opacity": 1, "dur": 0.15}],
                  "anim": {"sway": 2, "period": 1.5 + i * 0.1}} for i in range(7)]},
    # 16 morning three
    morning_scene("Morning three", "desert", "16"),
    # 17 midnight rooftop, wide awake
    {"start": "Your body clock", "bg": "night_city", "props": ROOF, "camera": "pan_left", "transition": "cut",
     "fx": ["stars"],
     "objects": [{"id": "cl17", "x": 380, "y": 440, "scale": 0.9, "svg": BIGCLOCK, "anim": {"pulse": 0.03, "period": 1.0}},
                 {"id": "mn17", "x": 110, "y": 430, "svg": MOON, "anim": {"bob": 5, "period": 2.0}}],
     "actors": [hero(200, 790, 1.2, pose="idle", face="happy",
                     keys=[{"at": "wide awake", "pose": "cheer", "face": "happy", "dur": 0.15, "lift": 12, "arc": 20}])]},
    # 18 7 a.m. zombie at desk
    {"start": "and at seven", "bg": "cool_interior", "props": BOARD7 + DESK, "camera": "closeup", "focus": "hero", "zoom": 1.5,
     "transition": "cut", "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "z18", "x": 350, "y": 640, "svg": ZZZ, "front": True, "anim": {"bob": 8, "drift": [0, -10], "period": 1.0}}],
     "actors": [hero(270, 812, 1.2, pose="slump", face="bored",
                     keys=[{"at": "basically a zombie", "face": "sad", "dur": 0.2}])]},
    # 19 shop whine
    {"start": "Outside a shop", "bg": "city_day", "props": SHOP, "camera": "drift", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.4, "y0": 120},
            {"type": "pulse", "x": 420, "y": 470, "r": 30, "period": 0.35, "color": "#FF8FA3"}],
     "objects": [{"id": "spk19", "x": 450, "y": 480, "scale": 0.5, "svg": SPEAKER, "anim": {"pulse": 0.08, "period": 0.15}}],
     "actors": [hero(130, 812, 1.15, pose="idle", face="neutral",
                     keys=[{"at": "buzzing whine", "pose": "facepalm", "face": "worried", "dur": 0.12}]),
                {"id": "tch", "char": "drlee", "x": 300, "y": 812, "scale": 1.15, "flip": True, "pose": "idle", "face": "neutral",
                 "keys": [{"at": "can't hear at all", "pose": "shrug", "face": "bored", "dur": 0.2}]}]},
    # 20 speaker waves in the void
    {"start": "Some shops really", "bg": "void", "camera": "zoom_in", "cx": 220, "cy": 600, "zoom": 1.2, "transition": "flash",
     "fx": [{"type": "alarm", "period": 0.6, "color": "#FF8FA3"}],
     "objects": [{"id": "spk20", "x": 170, "y": 620, "scale": 1.4, "svg": SPEAKER, "anim": {"pulse": 0.06, "period": 0.12}},
                 {"id": "wv20", "x": 180, "y": 620, "scale": 1.4, "svg": HIWAVE, "anim": {"pulse": 0.12, "period": 0.25}}]},
    # 21 morning twenty: race
    {"start": "Morning twenty", "bg": "stadium", "props": FINISH, "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "right", "speed": 1.4}],
     "actors": [hero(40, 812, 1.2, pose="run_a", face="determined",
                     keys=[{"at": "so you finally beat", "x": 390, "dur": 1.6, "cycle": "run"},
                           {"at": "in a race", "cycle": None, "pose": "cheer", "face": "happy", "dur": 0.15}]),
                {"id": "gym", "char": "drlee", "x": 120, "y": 812, "scale": 1.2, "pose": "run_a", "face": "focused",
                 "keys": [{"at": "so you finally beat", "x": 300, "dur": 1.9, "cycle": "run"},
                          {"at": "in a race", "cycle": None, "pose": "tired", "face": "shocked", "dur": 0.2}]}]},
    # 22 morning forty: chess with grandpa
    {"start": "Morning forty", "bg": "day_park", "props": CHESS, "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5, "y0": 120}],
     "objects": [{"id": "pw22", "x": 240, "y": 630, "scale": 0.8, "svg": PAWN,
                  "keys": [{"at": "playing chess", "x": 300, "dur": 0.4, "arc": 20, "sfx": "click"}]}],
     "actors": [hero(150, 812, 1.15, pose="sit", face="happy"),
                {"id": "gpa", "char": "extra", "shirt": "#C9A24C", "x": 400, "y": 812, "scale": 1.15, "flip": True, "pose": "sit", "face": "happy",
                 "keys": [{"at": "two old friends", "face": "smug", "dur": 0.2}]}]},
    # 23 birthday cake
    {"start": "But the strangest part", "bg": "dusk", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "dust", "n": 14}],
     "objects": [{"id": "ck23", "x": 270, "y": 640, "scale": 1.2, "svg": CAKE, "anim": {"bob": 3, "period": 1.2}},
                 {"id": "q23", "x": 270, "y": 420, "scale": 0.8, "svg": QMARK, "anim": {"bob": 8, "period": 0.9}}]},
    # 24 calendar + ages orbiting
    {"start": "After a whole year", "bg": "future_city", "camera": "push", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 6, "opacity": 0.12}],
     "objects": [{"id": "cal24", "x": 270, "y": 620, "svg": CAL, "anim": {"bob": 4, "period": 1.6}},
                 pop_in("a24", 110, 420, age_badge(5, "#C8FF4D"), "been five", scale=1.0, anim={"bob": 8, "period": 1.0}, front=True),
                 pop_in("b24", 430, 420, age_badge(95, "#FF8FA3"), "ninety-five about", scale=1.0, anim={"bob": 8, "period": 1.1}, front=True),
                 pop_in("c24", 120, 820, age_badge(17, "#7FD1FF"), "every age", scale=0.8, anim={"bob": 8, "period": 1.2}, front=True),
                 pop_in("d24", 270, 840, age_badge(28, "#FFD27A"), "every age+0.2", scale=0.8, anim={"bob": 8, "period": 1.3}, front=True),
                 pop_in("e24", 420, 820, age_badge(70, "#9B7BFF"), "every age+0.4", scale=0.8, anim={"bob": 8, "period": 1.4}, front=True)]},
    # 25 three yous
    {"start": "You never got", "bg": "space", "camera": "reveal", "focus": "kid", "zoom": 2.2, "transition": "cut",
     "fx": ["stars"],
     "actors": [hero(120, 760, 0.72, aid="kid", pose="wave", face="happy", shadow=False),
                hero(270, 760, 1.15, aid="hero", pose="idle", face="smug", shadow=False,
                     keys=[{"at": "every age at once", "pose": "cheer", "dur": 0.15}]),
                hero(420, 760, 1.2, aid="old", pose="tired", face="happy", shadow=False)]},
    # 26 loop: dial again
    dial_scene("26", start="So tonight", transition="flash"),
]

hud = [
    mtitle(0.05, "Anywhere from five", "RANDOM EVERY MORNING?", small="WHAT IF YOUR AGE WAS", size=52, captions=False),
    mtitle("Anywhere from five", "Morning one", "5 TO 95", small="YOUR AGE TODAY", color="#C8FF4D", size=80),
    marker("Morning one", "Your pajamas", 1, 5, "#C8FF4D"),
    mtitle("Your fingerprints", "which is how police", "FINGERPRINTS", small="THE ONE THING THAT NEVER CHANGES", color="#C8FF4D", size=66),
    marker("Morning two", "You stand up", 2, 95, "#FF8FA3"),
    {"type": "note", "at": "That's why most people", "until": "But that night", "label": "REAL SCIENCE", "text": "The eye's lens stiffens with age."},
    mtitle("People tend to know", "Morning three", "AGE ~70", small="WHEN YOU KNOW THE MOST WORDS", color="#FFD27A", size=74),
    marker("Morning three", "Your body clock", 3, 17, "#7FD1FF"),
    mtitle("Some shops really", "Morning twenty", "ONLY TEENS HEAR IT", small="THE HIGH WHINE", color="#FF8FA3", size=58),
    marker("Morning twenty", "close to when", 20, 28, "#FFD27A"),
    marker("Morning forty", "the exact same age", 40, 70, "#9B7BFF"),
    mtitle("every age in between", "You never got", "EVERY AGE x4", small="ONE YEAR OF MORNINGS", color="#C8FF4D", size=70),
    {"type": "endcard", "at": "which age are you", "text": "Which age are you hoping for?"},
]

ep.update({
    "voiceover": "voiceover.wav",
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/syntheticity.mp3", "at": "Morning three"},
              {"track": "music/home.mp3", "at": "But the strangest part"}],
    "music_db_below_voice": 20,
    "thumbnail": "your mom screams",
    "accent": "#C8FF4D",
    "highlights": {"ninety-five": "amber", "fingerprints": "green", "every age at once": "green"},
    "shakes": [{"at": "your mom screams", "amp": 14, "dur": 0.45},
               {"at": "a few centimeters shorter", "amp": 8, "dur": 0.4, "sfx": ""},
               {"at": "buzzing whine", "amp": 10, "dur": 0.5, "sfx": ""}],
    "flashes": [{"at": "every age at once", "dur": 0.15, "color": "#fff"}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
