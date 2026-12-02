import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FLOAT = {"shadow": False}
BACK = lambda c: f"<rect x='-20' y='-20' width='580' height='1000' fill='{c}'/>"
GLOW = lambda r, c, o=0.18: "".join(f"<circle r='{r*k:.0f}' fill='{c}' opacity='{o}'/>" for k in (1.0, 0.75, 0.5))

# ---------- props ----------
BRAIN = (GLOW(190, "#FF9ECF", 0.10)
         + f"<path d='M-120 10 C-150 -60 -110 -130 -40 -135 C0 -165 70 -150 95 -110 C150 -100 165 -30 140 15 C160 70 110 120 50 110 "
           f"C20 140 -50 140 -70 105 C-130 110 -150 55 -120 10 Z' fill='#FF9ECF' stroke='{INK}' stroke-width='7'/>"
         + "".join(f"<path d='{d}' stroke='#D9649F' stroke-width='7' fill='none' stroke-linecap='round'/>" for d in [
             "M-90 -40 Q-60 -80 -20 -60 Q10 -40 -10 -10", "M10 -110 Q30 -70 70 -80 Q110 -85 105 -40",
             "M-100 40 Q-60 20 -40 60 Q-20 95 20 70", "M30 10 Q70 -10 90 30 Q110 70 70 85", "M-30 -110 Q-60 -100 -70 -70"])
         + f"<path d='M2 -150 L2 128' stroke='#D9649F' stroke-width='5' opacity='.6'/>")

ICONS = {
    "star": f"<path d='M0 -28 L8 -9 L28 -8 L12 5 L18 26 L0 14 L-18 26 L-12 5 L-28 -8 L-8 -9 Z' fill='#FFD27A' stroke='{INK}' stroke-width='3'/>",
    "ghost": f"<path d='M-22 26 L-22 -6 Q-22 -30 0 -30 Q22 -30 22 -6 L22 26 L12 18 L4 26 L-4 18 L-12 26 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>"
             f"<circle cx='-8' cy='-8' r='4' fill='{INK}'/><circle cx='8' cy='-8' r='4' fill='{INK}'/><ellipse cy='6' rx='5' ry='7' fill='{INK}'/>",
    "tooth": f"<path d='M-20 -24 Q0 -32 20 -24 Q28 -6 18 8 L12 28 Q6 30 4 18 L0 8 L-4 18 Q-6 30 -12 28 L-18 8 Q-28 -6 -20 -24 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>",
    "mom": f"<rect x='-30' y='-20' width='60' height='36' rx='12' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/><path d='M-10 16 L-16 28 L2 16 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>"
           f"<text y='6' font-size='18' font-weight='900' text-anchor='middle' font-family='Arial' fill='{INK}'>MOM?</text>",
    "test": f"<rect x='-20' y='-28' width='40' height='54' rx='4' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/><text y='14' font-size='34' font-weight='900' text-anchor='middle' font-family='Arial' fill='#FF4D4D'>F</text>",
    "ball": f"<circle r='24' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/><path d='M0 -10 L10 -3 L6 9 L-6 9 L-10 -3 Z' fill='{INK}'/>",
    "bolt": f"<path d='M6 -30 L-16 4 L-2 4 L-8 30 L16 -6 L2 -6 Z' fill='#FFD27A' stroke='{INK}' stroke-width='3'/>",
    "flame": f"<path d='M0 -30 Q20 -6 16 10 Q12 28 0 28 Q-12 28 -16 10 Q-18 -4 -4 -12 Q-2 -2 4 0 Q8 -14 0 -30 Z' fill='#FF8A3D' stroke='{INK}' stroke-width='3'/>",
    "bottle": f"<rect x='-12' y='-12' width='24' height='40' rx='8' fill='#BFE3FF' stroke='{INK}' stroke-width='3'/><rect x='-9' y='-22' width='18' height='12' rx='3' fill='#FFB547' stroke='{INK}' stroke-width='3'/><path d='M-5 -22 Q0 -34 5 -22' fill='#FFB547' stroke='{INK}' stroke-width='3'/>",
    "cloud": f"<g fill='#8E879C' stroke='{INK}' stroke-width='3'><circle cx='-12' cy='-4' r='14'/><circle cx='8' cy='-10' r='16'/><circle cx='18' cy='4' r='11'/></g><path d='M-10 16 L-14 28 M2 16 L-2 28 M14 16 L10 28' stroke='#5BA8FF' stroke-width='4' stroke-linecap='round'/>",
    "sun": "".join(f"<rect x='-3' y='-30' width='6' height='10' rx='3' fill='#FFD27A' transform='rotate({i*45})'/>" for i in range(8)) + f"<circle r='16' fill='#FFD27A' stroke='{INK}' stroke-width='3'/>",
    "person": f"<circle cy='-14' r='11' fill='#7AA8FF' stroke='{INK}' stroke-width='3'/><path d='M-18 26 Q-18 0 0 0 Q18 0 18 26 Z' fill='#7AA8FF' stroke='{INK}' stroke-width='3'/>",
    "heart": f"<path d='M0 24 L-22 0 Q-30 -22 -12 -24 Q-2 -24 0 -12 Q2 -24 12 -24 Q30 -22 22 0 Z' fill='#FF6B9A' stroke='{INK}' stroke-width='3'/>",
    "car": f"<rect x='-26' y='-4' width='52' height='18' rx='6' fill='#5BA8FF' stroke='{INK}' stroke-width='3'/><path d='M-16 -4 L-10 -16 L12 -16 L18 -4' fill='#BFE3FF' stroke='{INK}' stroke-width='3'/><circle cx='-14' cy='16' r='6' fill='{INK}'/><circle cx='14' cy='16' r='6' fill='{INK}'/>",
}
BUB_COL = {"star": "#FFD27A", "ghost": "#B9A6FF", "tooth": "#7FE0FF", "mom": "#FFB547", "test": "#FF6B6B", "ball": "#6BCB77", "bolt": "#FFD27A",
           "flame": "#FF8A3D", "bottle": "#BFE3FF", "cloud": "#8E879C", "sun": "#FFD27A", "person": "#7AA8FF", "heart": "#FF6B9A", "car": "#5BA8FF"}


def bubble(icon, r=46):
    c = BUB_COL[icon]
    k = r / 46
    return (f"<circle r='{r}' fill='{c}' opacity='.22'/><circle r='{r}' fill='none' stroke='{c}' stroke-width='4'/>"
            f"<path d='M{-r*0.6:.0f} {-r*0.35:.0f} A{r*0.7:.0f} {r*0.7:.0f} 0 0 1 {-r*0.2:.0f} {-r*0.72:.0f}' stroke='#FFFFFF' stroke-width='5' fill='none' opacity='.7' stroke-linecap='round'/>"
            f"<g transform='scale({k:.2f})'>{ICONS[icon]}</g>")


def bub(oid, icon, x, y, r=46, pop=None, period=2.0, sfx=None, extra=None):
    o = {"id": oid, "x": x, "y": y, "svg": bubble(icon, r), "anim": {"bob": 8, "sway": 4, "period": period}}
    keys = []
    if pop:
        k = {"at": pop, "scale": 1.5, "opacity": 0, "dur": 0.25, "ease": "out"}
        if sfx:
            k["sfx"] = sfx
        keys.append(k)
    if extra:
        keys = extra + keys
    if keys:
        o["keys"] = keys
    return o


ORBIT = [("star", 80, 500), ("ghost", 460, 500), ("tooth", 60, 660), ("heart", 475, 680), ("ball", 130, 800), ("sun", 410, 810), ("bolt", 270, 840)]


def brain_shot(prefix, pulse=True):
    objs = [{"id": f"{prefix}br", "x": 270, "y": 580, "svg": BRAIN, "anim": {"pulse": 0.04 if pulse else 0, "period": 1.6, "sway": 2}}]
    for i, (ic, x, y) in enumerate(ORBIT):
        objs.append({"id": f"{prefix}b{i}", "x": x, "y": y, "svg": bubble(ic, 40), "anim": {"bob": 12, "sway": 5, "period": 1.6 + i * 0.25, "drift": [0, 0]}})
    return objs


CURTAINS = (f"<rect x='-20' y='-20' width='580' height='1000' fill='#1A0F1F'/>"
            + "".join(f"<path d='M{x} 120 Q{x+25} 440 {x} 800' stroke='#8E1F3A' stroke-width='60' fill='none'/>" for x in (-10, 40, 90))
            + "".join(f"<path d='M{x} 120 Q{x-25} 440 {x} 800' stroke='#8E1F3A' stroke-width='60' fill='none'/>" for x in (450, 500, 550))
            + f"<rect x='-20' y='100' width='580' height='60' fill='#A8264A' stroke='{INK}' stroke-width='5'/>"
            + f"<path d='M-20 160 Q30 200 80 160 T180 160 T280 160 T380 160 T480 160 T580 160' fill='#A8264A' stroke='{INK}' stroke-width='5'/>")
STAGE_FLOOR = (f"<rect x='-20' y='800' width='580' height='200' fill='#8B5E3C' stroke='{INK}' stroke-width='5'/>"
               + "".join(f"<path d='M{x} 800 L{x-40} 1000' stroke='#6B4A3A' stroke-width='4'/>" for x in range(40, 560, 80)))
SPOT = f"<path d='M270 100 L120 820 L420 820 Z' fill='#FFF3A8' opacity='.16'/><ellipse cx='270' cy='815' rx='150' ry='22' fill='#FFF3A8' opacity='.25'/>"
CROWD = "".join(f"<circle cx='{x}' cy='{y}' r='26' fill='#2A2238' stroke='{INK}' stroke-width='3'/>" for x, y in [(40, 930), (120, 945), (200, 925), (280, 950), (360, 930), (440, 945), (520, 925)])

TABLE = (f"<rect x='20' y='690' width='500' height='22' rx='6' fill='#B07A4F' stroke='{INK}' stroke-width='4'/>"
         f"<rect x='50' y='712' width='16' height='100' fill='#6B4A3A'/><rect x='474' y='712' width='16' height='100' fill='#6B4A3A'/>")
TRAY = f"<rect x='-30' y='-8' width='60' height='14' rx='4' fill='#7FC0FF' stroke='{INK}' stroke-width='3'/><circle cx='-8' cy='-12' r='9' fill='#FFB547' stroke='{INK}' stroke-width='2'/>"

KITCHEN = (BACK("#3A2A30") + f"<rect x='-20' y='-20' width='580' height='520' fill='#4A3440'/>"
           + "".join(f"<rect x='{x}' y='{y}' width='58' height='38' fill='none' stroke='#5C4452' stroke-width='3'/>" for x in range(0, 540, 60) for y in range(260, 500, 40))
           + f"<rect x='-20' y='640' width='580' height='360' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/>"
           + f"<rect x='-20' y='620' width='580' height='26' fill='#D8D4E6' stroke='{INK}' stroke-width='4'/>")
STOVE = (f"<rect x='-110' y='-30' width='220' height='190' rx='8' fill='#D8D4E6' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='-80' y='40' width='160' height='90' rx='8' fill='#2A2238' stroke='{INK}' stroke-width='4'/>"
         f"<ellipse cx='-50' cy='-34' rx='42' ry='12' fill='#FF4D2E' stroke='{INK}' stroke-width='4'/><ellipse cx='50' cy='-34' rx='42' ry='12' fill='#3A3448' stroke='{INK}' stroke-width='4'/>"
         + "".join(f"<circle cx='{x}' cy='12' r='9' fill='#8E879C' stroke='{INK}' stroke-width='3'/>" for x in (-70, -35, 35, 70)))
BURNER_GLOW = GLOW(70, "#FF6B3D", 0.25)
BANDAGE = (f"<rect x='-26' y='-10' width='52' height='20' rx='9' fill='#F2C9A0' stroke='{INK}' stroke-width='3' transform='rotate(-20)'/>"
           f"<rect x='-9' y='-8' width='18' height='16' rx='3' fill='#E0A878' transform='rotate(-20)'/>")
STAMP = (f"<rect x='-60' y='-30' width='120' height='60' rx='8' fill='none' stroke='#FF4D4D' stroke-width='8'/>"
         f"<text y='16' font-size='40' font-weight='900' text-anchor='middle' font-family='Arial' fill='#FF4D4D'>DANGER</text>")
STAMP_HANDLE = (f"<rect x='-18' y='-130' width='36' height='80' rx='10' fill='#8B5E3C' stroke='{INK}' stroke-width='4'/>"
                f"<rect x='-55' y='-55' width='110' height='30' rx='6' fill='#5C3A2A' stroke='{INK}' stroke-width='4'/>")
CAR = (f"<rect x='-150' y='-20' width='300' height='70' rx='22' fill='#5BA8FF' stroke='{INK}' stroke-width='6'/>"
       f"<path d='M-90 -20 L-60 -80 L60 -80 L100 -20 Z' fill='#BFE3FF' stroke='{INK}' stroke-width='6'/>"
       f"<path d='M0 -80 L0 -20' stroke='{INK}' stroke-width='6'/>"
       f"<circle cx='-80' cy='52' r='30' fill='{INK}'/><circle cx='-80' cy='52' r='12' fill='#8E879C'/>"
       f"<circle cx='85' cy='52' r='30' fill='{INK}'/><circle cx='85' cy='52' r='12' fill='#8E879C'/>"
       f"<circle cx='-40' cy='-50' r='14' fill='#7AA8FF' stroke='{INK}' stroke-width='3'/>")
CLOCK = (f"<circle r='150' fill='#F4F1FF' stroke='{INK}' stroke-width='10'/>"
         + "".join(f"<rect x='-5' y='-140' width='10' height='26' rx='4' fill='{INK}' transform='rotate({i*30})'/>" for i in range(12)))
HAND_LONG = f"<rect x='-6' y='-125' width='12' height='135' rx='6' fill='{INK}'/>"
HAND_SHORT = f"<rect x='-8' y='-80' width='16' height='90' rx='8' fill='#FF6B6B' stroke='{INK}' stroke-width='3'/><circle r='14' fill='{INK}'/>"
PHONE = (f"<rect x='-120' y='-230' width='240' height='460' rx='34' fill='#2A2238' stroke='{INK}' stroke-width='8'/>"
         f"<rect x='-104' y='-200' width='208' height='400' rx='10' fill='#0D0B1A'/>"
         f"<rect x='-30' y='-220' width='60' height='10' rx='5' fill='#141218'/>")


def beach_photo(w=190, h=150):
    return (f"<rect x='{-w/2}' y='{-h/2}' width='{w}' height='{h}' rx='8' fill='#7FC0FF' stroke='#F4F1FF' stroke-width='6'/>"
            f"<circle cx='{w*0.25:.0f}' cy='{-h*0.2:.0f}' r='18' fill='#FFD27A'/>"
            f"<path d='M{-w/2} {h*0.05:.0f} Q0 {-h*0.05:.0f} {w/2} {h*0.05:.0f} L{w/2} {h*0.25:.0f} L{-w/2} {h*0.25:.0f} Z' fill='#2F6FD6'/>"
            f"<path d='M{-w/2} {h*0.25:.0f} L{w/2} {h*0.25:.0f} L{w/2} {h/2} L{-w/2} {h/2} Z' fill='#F2D27A'/>"
            f"<path d='M{-w*0.3:.0f} {h*0.35:.0f} L{-w*0.32:.0f} {-h*0.15:.0f}' stroke='#6B4A3A' stroke-width='6'/>"
            f"<path d='M{-w*0.32:.0f} {-h*0.15:.0f} q-30 -6 -40 14 M{-w*0.32:.0f} {-h*0.15:.0f} q30 -8 40 12 M{-w*0.32:.0f} {-h*0.15:.0f} q-6 -26 -26 -30' stroke='#3E9A4E' stroke-width='7' fill='none' stroke-linecap='round'/>"
            f"<text x='{w*0.42:.0f}' y='{h*0.44:.0f}' font-size='26' font-weight='900' text-anchor='end' font-family='Arial' fill='#FF4D4D'>?</text>")


DOG_BODY = (f"<ellipse cx='0' cy='0' rx='70' ry='38' fill='#E0A050' stroke='{INK}' stroke-width='5'/>"
            + "".join(f"<rect x='{x}' y='20' width='16' height='52' rx='7' fill='#E0A050' stroke='{INK}' stroke-width='4'/>" for x in (-55, -30, 22, 46))
            + f"<circle cx='68' cy='-38' r='36' fill='#E0A050' stroke='{INK}' stroke-width='5'/>"
            + f"<ellipse cx='60' cy='-62' rx='14' ry='26' fill='#A86A30' stroke='{INK}' stroke-width='4' transform='rotate(-20 60 -62)'/>"
            + f"<circle cx='80' cy='-44' r='6' fill='{INK}'/><ellipse cx='102' cy='-30' rx='9' ry='7' fill='{INK}'/>"
            + f"<path d='M84 -16 Q92 -4 100 -16' stroke='{INK}' stroke-width='4' fill='#FF6B9A'/>")
DOG_TAIL = f"<path d='M0 0 Q-30 -30 -20 -60' stroke='#E0A050' stroke-width='14' fill='none' stroke-linecap='round'/><path d='M0 0 Q-30 -30 -20 -60' stroke='{INK}' stroke-width='3' fill='none' opacity='.5'/>"
HALL = (f"<rect x='330' y='420' width='120' height='390' fill='#5C6A9A' stroke='{INK}' stroke-width='5'/><circle cx='432' cy='620' r='7' fill='#FFD27A'/>"
        + "".join(f"<rect x='{x}' y='450' width='70' height='56' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>" for x in (60, 170)))

BED = (f"<rect x='30' y='700' width='480' height='70' rx='12' fill='#5B6CC9' stroke='{INK}' stroke-width='5'/>"
       f"<rect x='30' y='770' width='20' height='40' fill='#6B4A3A'/><rect x='490' y='770' width='20' height='40' fill='#6B4A3A'/>"
       f"<rect x='10' y='560' width='26' height='250' rx='6' fill='#8B5E3C' stroke='{INK}' stroke-width='4'/>")
PILLOW = f"<path d='M-120 -40 Q0 -70 120 -40 Q140 0 120 40 Q0 70 -120 40 Q-140 0 -120 -40 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
NOTE_SMALL = (f"<rect x='-34' y='-24' width='68' height='48' rx='3' fill='#FFF3C4' stroke='{INK}' stroke-width='4'/>"
              f"<path d='M-22 -8 L22 -8 M-22 4 L14 4 M-22 14 L18 14' stroke='#5C4452' stroke-width='3'/>")
TALLY = "".join(f"<path d='M{x} 70 L{x+4} 130' stroke='#2F3FA8' stroke-width='6' stroke-linecap='round'/>" for x in (-170, -150, -130, -110)) + \
        f"<path d='M-180 120 L-95 80' stroke='#2F3FA8' stroke-width='6' stroke-linecap='round'/>" + \
        "".join(f"<path d='M{x} 70 L{x+4} 130' stroke='#2F3FA8' stroke-width='6' stroke-linecap='round'/>" for x in (-60, -40, -20, 0)) + \
        f"<path d='M-70 120 L15 80' stroke='#2F3FA8' stroke-width='6' stroke-linecap='round'/>" + \
        f"<path d='M50 70 L54 130' stroke='#2F3FA8' stroke-width='6' stroke-linecap='round'/>"
NOTE_BIG = (f"<rect x='-210' y='-170' width='420' height='340' rx='6' fill='#FFF3C4' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-210 -60 L210 -60' stroke='#E8D9A0' stroke-width='4'/><path d='M-210 -100 L210 -100 M-210 -20 L210 -20 M-210 20 L210 20 M-210 60 L210 60' stroke='#E8D9A0' stroke-width='3'/>"
            f"<text x='0' y='-110' font-size='40' font-weight='700' text-anchor='middle' font-family='Comic Sans MS, Comic Neue, cursive' fill='#2F3FA8' transform='rotate(-3)'>DON'T DELETE</text>"
            f"<text x='0' y='-55' font-size='40' font-weight='700' text-anchor='middle' font-family='Comic Sans MS, Comic Neue, cursive' fill='#2F3FA8' transform='rotate(-3)'>THIS NOTE!</text>"
            f"<text x='0' y='20' font-size='26' font-weight='700' text-anchor='middle' font-family='Comic Sans MS, Comic Neue, cursive' fill='#2F3FA8'>times deleted:</text>")
NET_LINES = "".join(f"<path d='M{a} L{b}' stroke='#B9A6FF' stroke-width='4' opacity='.55' stroke-dasharray='8 6'/>" for a, b in [
    ("120 430", "270 580"), ("420 440", "270 580"), ("90 650", "270 580"), ("450 680", "270 580"), ("120 430", "90 650"),
    ("420 440", "450 680"), ("270 360", "120 430"), ("270 360", "420 440"), ("90 650", "270 780"), ("450 680", "270 780")])


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#FFD27A", size=78, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def marker(at, until, label, text, color="#FFD27A"):
    return {"type": "marker", "at": at, "until": until, "label": label, "text": text, "color": color}


scenes = [
    # 1. Opening: glowing brain with memory bubbles bobbing, camera eases out.
    {"bg": "void", "transition": "none",
     "fx": [{"type": "stars", "n": 70, "speed": 0.6}, {"type": "pulse", "x": 270, "y": 580, "r": 150, "period": 1.6, "color": "#FF9ECF"}],
     "cam_start": {"zoom": 1.35, "cx": 270, "cy": 620},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 580, "dur": 3.0, "ease": "out"}],
     "objects": brain_shot("a")},
    # 2. One tap on your temple: closeup, a bubble pops beside the head.
    {"start": "One tap on your temple", "bg": "night_city", "camera": "closeup", "focus": "hero", "zoom": 2.1, "transition": "cut",
     "fx": [{"type": "pulse", "x": 300, "y": 545, "r": 40, "period": 0.9, "color": "#FF9ECF"}, {"type": "stars", "n": 40}],
     "objects": [bub("b2", "star", 345, 500, 34, pop="gone forever", sfx="pop")],
     "actors": [hero(250, 812, 1.2, pose="idle", face="neutral", look=0.4,
                     keys=[{"at": "One tap", "pose": "think", "face": "focused", "dur": 0.15},
                           {"at": "gone forever", "face": "happy", "dur": 0.2}])]},
    # 3. Delete the wrong one: a bubble fades out with a glitch.
    {"start": "Delete the wrong one", "bg": "void", "camera": "drift", "transition": "cut",
     "fx": ["glitch", {"type": "dust", "n": 25, "color": "#B9A6FF"}],
     "props": BACK("#140E26"),
     "objects": [bub("b3a", "heart", 150, 520, 60, period=1.8), bub("b3b", "person", 390, 470, 60, pop="never even know", period=2.2),
                 bub("b3c", "sun", 280, 700, 60, period=2.0)]},
    # 4. Day one: you trip on stage.
    {"start": "Day one", "bg": "void", "camera": "pan_right", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 100, "spin": 4, "opacity": 0.12, "color": "#FFF3A8"}, {"type": "dust", "n": 20, "color": "#FFF3A8"}],
     "props": CURTAINS + SPOT + STAGE_FLOOR, "front_props": CROWD,
     "actors": [hero(150, 812, 1.15, pose="walk_a", face="happy", look=0.5,
                     keys=[{"at": "Day one", "x": 250, "dur": 1.0, "cycle": "walk"},
                           {"at": "You trip", "cycle": None, "pose": "fall", "face": "shocked", "rot": 70, "dur": 0.25, "sfx": "thud"},
                           {"at": "the whole school", "pose": "lie", "face": "sad", "rot": 90, "dur": 0.3}])]},
    # 5. Tap: the stage dissolves, you're alone in the dark.
    {"start": "Tap#2", "bg": "void", "transition": "flash",
     "cam_start": {"zoom": 1.25, "cx": 270, "cy": 640},
     "cam": [{"at": "Tap#2", "zoom": 1.0, "cx": 270, "cy": 560, "dur": 2.0, "ease": "out"}],
     "fx": [{"type": "dust", "n": 30, "color": "#A8264A"}],
     "objects": [{"id": "cur5", "x": 0, "y": 0, "svg": CURTAINS + STAGE_FLOOR,
                  "keys": [{"at": "and so is the stage", "opacity": 0, "dur": 1.0}]}],
     "actors": [hero(270, 812, 1.2, pose="idle", face="happy", look=0.3,
                     keys=[{"at": "even remember being", "pose": "shrug", "face": "neutral", "dur": 0.3}])]},
    # 6. Week one: memories pop in the dark sky.
    {"start": "Week one", "bg": "space", "camera": "pan_left", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "stars", "n": 80}],
     "objects": [bub("g6", "ghost", 130, 480, 62, pop="a horror movie+0.5", period=1.7),
                 bub("t6", "tooth", 390, 560, 62, pop="the dentist+0.3", period=2.1),
                 bub("m6", "mom", 230, 700, 66, pop="teacher mom+0.2", period=1.9)]},
    # 7. Month one: greedy deleting at school, Mia turns away.
    {"start": "Month one", "bg": "cool_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 18}],
     "objects": [bub("t7", "test", 110, 470, 44, pop="A lost game", period=1.6),
                 bub("b7", "ball", 270, 440, 44, pop="A fight with", period=1.8),
                 bub("f7", "bolt", 410, 470, 44, pop="After all", period=2.0)],
     "actors": [hero(170, 812, 1.15, pose="idle", face="smug", look=0.5,
                     keys=[{"at": "You get greedy", "pose": "cheer", "face": "happy", "dur": 0.2},
                           {"at": "A fight with", "pose": "point", "face": "focused", "dur": 0.2}]),
                {"id": "mia", "char": "mia", "x": 380, "y": 812, "scale": 1.1, "flip": True, "pose": "idle", "face": "neutral",
                 "keys": [{"at": "your best friend Mia", "face": "sad", "pose": "slump", "dur": 0.4}]}]},
    # 8. Your brain already threw away almost everything before three.
    {"start": "After all", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "cut",
     "fx": [{"type": "bubbles", "n": 30, "speed": 0.6, "color": "#BFE3FF"}],
     "props": BACK("#101A2E"),
     "objects": [bub("bo8", "bottle", 270, 580, 90, extra=[{"at": "from before you were three", "opacity": 0.25, "dur": 1.2}], period=2.4)]
     + [{"id": f"sm8{i}", "x": x, "y": y, "svg": bubble(ic, 26), "anim": {"drift": [0, -40], "bob": 5, "period": 1.5}, "keys": [{"at": "threw away", "opacity": 0, "dur": 1.5}]}
        for i, (ic, x, y) in enumerate([("star", 120, 700), ("ball", 420, 720), ("heart", 160, 470), ("sun", 400, 440)])]},
    # 9. Not separate boxes: the brain revealed in the lab.
    {"start": "But your brain", "bg": "lab", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 160, "period": 1.4, "color": "#B9A6FF"}],
     "objects": [{"id": "br9", "x": 270, "y": 560, "svg": BRAIN, "anim": {"pulse": 0.05, "period": 1.2}}]
     + [{"id": f"bx9{i}", "x": x, "y": 760, "svg": f"<rect x='-38' y='-30' width='76' height='60' fill='#B07A4F' stroke='{INK}' stroke-width='4'/><path d='M-38 -10 L38 -10' stroke='{INK}' stroke-width='3'/>",
         "anim": {"bob": 4, "period": 1.3 + i * 0.2}, "keys": [{"at": "separate boxes", "rot": 25 * (1 if i % 2 else -1), "opacity": 0, "y": 860, "dur": 0.6, "ease": "in"}]}
        for i, x in enumerate((110, 220, 330, 440))]},
    # 10. Memories rebuilt from shared pieces: a glowing network.
    {"start": "Every time you remember", "bg": "void", "camera": "static", "transition": "cut",
     "cam_start": {"zoom": 0.9, "cx": 270, "cy": 500},
     "cam": [{"at": "Every time you remember", "zoom": 1.05, "cx": 270, "cy": 500, "dur": 4.0, "ease": "inout"}],
     "fx": [{"type": "stars", "n": 50}],
     "props": BACK("#120C24") + NET_LINES,
     "objects": [{"id": "core10", "x": 270, "y": 580, "svg": GLOW(60, "#FF9ECF", 0.3), "anim": {"pulse": 0.2, "period": 0.8}}]
     + [{"id": f"n10{i}", "x": x, "y": y, "svg": bubble(ic, 40), "anim": {"pulse": 0.08, "period": 0.9 + i * 0.15}}
        for i, (ic, x, y) in enumerate([("star", 120, 430), ("ghost", 420, 440), ("heart", 90, 650), ("ball", 450, 680), ("bolt", 270, 360), ("person", 270, 780)])]},
    # 11. Pull one out and it drags others with it.
    {"start": "Pull one out", "bg": "space", "camera": "drift", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "stars", "n": 60}],
     "objects": [{"id": "chain11", "x": 200, "y": 560,
                  "svg": f"<path d='M0 0 L-110 -90 M0 0 L-120 110' stroke='#B9A6FF' stroke-width='5'/>"
                         f"<g transform='translate(-110 -90)'>{bubble('heart', 44)}</g><g transform='translate(-120 110)'>{bubble('star', 44)}</g>{bubble('bolt', 56)}",
                  "anim": {"sway": 3, "period": 0.6},
                  "keys": [{"at": "Pull one out", "x": 330, "dur": 0.4, "ease": "back"},
                           {"at": "drags others", "x": 720, "dur": 1.0, "ease": "in", "sfx": "whoosh"}]},
                 bub("s11a", "sun", 420, 420, 40, period=1.4), bub("s11b", "tooth", 440, 720, 40, period=1.7)]},
    # 12. Delete the fight with Mia: now she sits far away.
    {"start": "You delete the fight", "bg": "warm_interior", "transition": "cut",
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 600},
     "cam": [{"at": "and now you", "zoom": 2.0, "cx": 150, "cy": 600, "dur": 1.2, "ease": "inout"}],
     "fx": [{"type": "dust", "n": 16}],
     "props": TABLE,
     "objects": [{"id": "tr12a", "x": 150, "y": 680, "svg": TRAY}, {"id": "tr12b", "x": 420, "y": 680, "svg": TRAY},
                 bub("f12", "bolt", 270, 470, 40, pop="the fight with Mia+0.3", period=1.5)],
     "actors": [hero(140, 812, 1.15, pose="sit", face="neutral", look=0.6,
                     keys=[{"at": "and now you", "face": "worried", "pose": "think", "dur": 0.4}]),
                {"id": "mia", "char": "mia", "x": 430, "y": 812, "scale": 1.1, "flip": True, "pose": "sit", "face": "sad", "look": 0.2}]},
    # 13. Month three: delete burning your hand on the stove.
    {"start": "Month three", "bg": "void", "camera": "push", "transition": "cut",
     "fx": [{"type": "embers", "n": 25, "color": "#FF8A3D"}],
     "props": KITCHEN,
     "objects": [{"id": "glow13", "x": 330, "y": 560, "svg": BURNER_GLOW, "anim": {"pulse": 0.15, "period": 0.7}},
                 {"id": "st13", "x": 380, "y": 650, "svg": STOVE},
                 bub("fl13", "flame", 150, 470, 46, pop="on the stove", period=1.5)],
     "actors": [hero(150, 812, 1.15, pose="idle", face="neutral", look=0.5,
                     keys=[{"at": "burning your hand", "pose": "think", "face": "focused", "dur": 0.2}])]},
    # 14. Next morning: you touch it again.
    {"start": "So the next morning", "bg": "void", "camera": "closeup", "focus": "hero", "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "embers", "n": 30, "color": "#FF8A3D", "speed": 1.3}],
     "props": KITCHEN,
     "objects": [{"id": "glow14", "x": 330, "y": 616, "svg": BURNER_GLOW, "anim": {"pulse": 0.15, "period": 0.7}},
                 {"id": "st14", "x": 380, "y": 650, "svg": STOVE}],
     "actors": [hero(225, 812, 1.2, pose="idle", face="happy", look=0.6,
                     keys=[{"at": "you touch", "pose": "point", "x": 245, "dur": 0.4},
                           {"at": "the stove again", "pose": "shrug", "face": "shocked", "x": 200, "dur": 0.12, "sfx": "buzz"}])]},
    # 15. Your brain stamps scary moments extra deep.
    {"start": "Your brain stamps", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": [{"type": "alarm", "period": 1.0}],
     "props": BACK("#1A0E14"),
     "objects": [{"id": "br15", "x": 270, "y": 600, "svg": BRAIN, "anim": {"sway": 2, "period": 1.5}},
                 {"id": "sm15", "x": 270, "y": 580, "front": True, "svg": STAMP, "rot": -12,
                  "keys": [{"at": 0, "opacity": 0}, {"at": "scary moments+0.2", "opacity": 1, "dur": 0.05},
                           {"at": "peeling off the stamps", "y": 900, "rot": 40, "opacity": 0, "dur": 1.0, "ease": "in"}]},
                 {"id": "hd15", "x": 270, "y": 300, "front": True, "svg": STAMP_HANDLE,
                  "keys": [{"at": "scary moments", "y": 560, "dur": 0.2, "ease": "in", "sfx": "thud"},
                           {"at": "extra deep", "y": 250, "dur": 0.5, "ease": "out"}]}]},
    # 16. Weird: a bandage you can't explain.
    {"start": "Weird, though", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 2.2, "transition": "cut",
     "fx": ["glitch", {"type": "dust", "n": 14}],
     "objects": [{"id": "band16", "x": 0, "y": 0, "front": True, "svg": BANDAGE, "attach": "hero.hand", "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": 0}]}],
     "actors": [hero(240, 812, 1.2, pose="hold", face="neutral", look=0.3,
                     keys=[{"at": "a bandage", "face": "worried", "look": -0.3, "dur": 0.3},
                           {"at": "no idea", "face": "shocked", "dur": 0.15}])]},
    # 17. Month six: delete boredom; the car ride streaks past.
    {"start": "Month six", "bg": "city_day", "camera": "pan_left", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "left", "speed": 2}, {"type": "rain", "n": 40}],
     "objects": [{"id": "car17", "x": -200, "y": 740, "svg": CAR, "anim": {"bob": 3, "period": 0.3},
                  "keys": [{"at": "Every car ride", "x": 270, "dur": 1.0, "ease": "out"},
                           {"at": "every rainy Sunday", "x": 800, "dur": 1.2, "ease": "in", "sfx": "whoosh"}]}]},
    # 18. The year shrinks to a blur: spinning clock.
    {"start": "Looking back", "bg": "void", "camera": "static", "transition": "cut",
     "fx": [{"type": "warp", "x": 270, "y": 580, "n": 60, "speed": 1.2, "color": "#B9A6FF"}],
     "objects": [{"id": "ck18", "x": 270, "y": 580, "svg": CLOCK, "anim": {"sway": 2, "period": 0.8},
                  "keys": [{"at": "shrinks to a blur", "scale": 0.25, "opacity": 0.3, "dur": 1.2, "ease": "in"}]},
                 {"id": "hl18", "x": 270, "y": 580, "svg": HAND_LONG, "anim": {"spin": 720},
                  "keys": [{"at": "shrinks to a blur", "scale": 0.25, "opacity": 0.3, "dur": 1.2, "ease": "in"}]},
                 {"id": "hs18", "x": 270, "y": 580, "svg": HAND_SHORT, "anim": {"spin": 90},
                  "keys": [{"at": "shrinks to a blur", "scale": 0.25, "opacity": 0.3, "dur": 1.2, "ease": "in"}]}]},
    # 18b. A week somewhere new feels longer than a month of school: you trek across a desert, calendar pages flying.
    {"start": "same reason one week", "bg": "desert", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 30, "color": "#F2D27A"}, {"type": "rays", "x": 270, "y": 380, "spin": 5, "opacity": 0.12, "color": "#FFD27A"}],
     "objects": [{"id": f"cal{i}", "x": x, "y": y, "rot": r,
                  "svg": f"<rect x='-30' y='-34' width='60' height='68' rx='5' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/><rect x='-30' y='-34' width='60' height='18' rx='5' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/>"
                         f"<text y='24' font-size='28' font-weight='900' text-anchor='middle' font-family='Arial' fill='{INK}'>{d}</text>",
                  "anim": {"drift": [-60, -25], "spin": 40 * (1 if i % 2 else -1), "bob": 8, "period": 1.2}}
                 for i, (x, y, r, d) in enumerate([(420, 470, 10, 1), (500, 560, -15, 2), (380, 640, 20, 3), (560, 430, -5, 4), (470, 700, 12, 5)])],
     "actors": [hero(60, 828, 1.0, pose="walk_a", face="happy", look=0.5,
                     keys=[{"at": "same reason one week", "x": 300, "dur": 3.5, "cycle": "walk", "ease": "linear"},
                           {"at": "ordinary school days", "cycle": None, "pose": "cheer", "dur": 0.3}])]},
    # 19. Year one: bigger deletions pop.
    {"start": "Year one", "bg": "dusk", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 1.8, "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.14, "color": "#FFB547"}],
     "objects": [bub("c19", "cloud", 130, 470, 70, pop="A whole summer", period=1.6),
                 bub("s19", "sun", 400, 520, 70, pop="A person", period=1.9),
                 bub("p19", "person", 260, 690, 80, pop="At dinner-0.3", period=2.2)]},
    # 20. At dinner: you don't know you have a cousin.
    {"start": "At dinner", "bg": "warm_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 14}],
     "props": TABLE,
     "objects": [{"id": "tr20", "x": 320, "y": 680, "svg": TRAY}],
     "actors": [hero(150, 812, 1.15, pose="sit", face="happy", look=0.6,
                     keys=[{"at": "have a cousin", "face": "shocked", "pose": "shrug", "dur": 0.15}]),
                {"id": "mom", "char": "mom", "x": 400, "y": 812, "scale": 1.15, "flip": True, "pose": "sit", "face": "happy",
                 "keys": [{"at": "your mom asks", "pose": "point", "dur": 0.2}]}]},
    # 21. Your phone: a beach you've never seen.
    {"start": "Your phone is full", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 580, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 580, "spin": 5, "opacity": 0.1, "color": "#7FC0FF"}],
     "props": BACK("#0F1630"),
     "objects": [{"id": "ph21", "x": 270, "y": 590, "svg": PHONE, "anim": {"sway": 1.5, "period": 2}},
                 {"id": "pa21", "x": 270, "y": 500, "svg": beach_photo(), "keys": [{"at": "a beach", "x": -200, "dur": 0.5, "ease": "in"}]},
                 {"id": "pb21", "x": 270, "y": 680, "svg": beach_photo(), "keys": [{"at": "a beach", "y": 500, "dur": 0.5}, {"at": "never seen", "x": -200, "dur": 0.5, "ease": "in"}]},
                 {"id": "pc21", "x": 700, "y": 500, "svg": beach_photo(), "keys": [{"at": "never seen", "x": 270, "dur": 0.5, "ease": "out"}]}]},
    # 22. A dog you've never met.
    {"start": "and a dog", "bg": "cool_interior", "camera": "pan_right", "transition": "cut",
     "props": HALL,
     "fx": [{"type": "dust", "n": 14}],
     "objects": [{"id": "dg22", "x": 170, "y": 740, "svg": DOG_BODY, "anim": {"bob": 4, "period": 0.4}},
                 {"id": "tl22", "x": 104, "y": 730, "svg": DOG_TAIL, "anim": {"sway": 30, "period": 0.25}},
                 {"id": "q22", "x": 400, "y": 470, "svg": f"<text font-size='70' font-weight='900' text-anchor='middle' font-family='Arial' fill='#FFD27A' stroke='{INK}' stroke-width='3'>?</text>",
                  "anim": {"bob": 8, "period": 0.9}}],
     "actors": [hero(390, 812, 1.15, flip=True, pose="idle", face="worried", look=0.2,
                     keys=[{"at": "wagging at you", "pose": "shrug", "dur": 0.3}])]},
    # 22b. Friends laugh at a joke you've never heard; you laugh along.
    {"start": "Your friends laugh", "bg": "day_park", "camera": "push", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 3, "opacity": 0.7}],
     "objects": [{"id": "hb22", "x": 360, "y": 470, "svg": f"<text font-size='52' font-weight='900' text-anchor='middle' font-family='Arial' fill='#FFD27A' stroke='{INK}' stroke-width='3'>HA HA</text>",
                  "anim": {"bob": 10, "sway": 5, "period": 0.5}}],
     "actors": [hero(140, 815, 1.1, pose="idle", face="neutral", look=0.5,
                     keys=[{"at": "never heard", "pose": "shrug", "face": "worried", "dur": 0.3},
                           {"at": "You laugh along", "pose": "cheer", "face": "happy", "dur": 0.3}]),
                {"id": "mia", "char": "mia", "x": 300, "y": 815, "scale": 1.05, "flip": True, "pose": "cheer", "face": "happy"},
                {"id": "leo", "char": "leo", "x": 420, "y": 815, "scale": 1.05, "flip": True, "pose": "cheer", "face": "happy"}]},
    # 23. Inside your pillowcase: a glowing note.
    {"start": "inside your pillowcase", "bg": "night_city", "camera": "reveal", "cx": 300, "cy": 640, "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "stars", "n": 40}, {"type": "pulse", "x": 300, "y": 640, "r": 50, "period": 1.2, "color": "#FFF3C4"}],
     "props": BED,
     "objects": [{"id": "pl23", "x": 250, "y": 670, "svg": PILLOW},
                 {"id": "nt23", "x": 300, "y": 660, "svg": NOTE_SMALL, "anim": {"pulse": 0.08, "period": 1.0},
                  "keys": [{"at": "a folded note", "y": 600, "rot": -8, "dur": 0.6, "ease": "out", "sfx": "swish"}]}]},
    # 24. The note, close: tally of eleven deletions.
    {"start": "your handwriting", "bg": "void", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 600, "transition": "zoom",
     "fx": [{"type": "dust", "n": 20, "color": "#FFF3C4"}],
     "props": BACK("#1A1430"),
     "objects": [{"id": "nb24", "x": 270, "y": 600, "rot": -3, "svg": NOTE_BIG, "anim": {"sway": 1.5, "period": 2.0}},
                 {"id": "ta24", "x": 270, "y": 600, "rot": -3, "svg": TALLY, "keys": [{"at": 0, "opacity": 0}, {"at": "eleven times", "opacity": 1, "dur": 0.4}]}]},
    # 25. Every time, you felt happier.
    {"start": "you felt happier", "bg": "night_city", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "stars", "n": 50}],
     "props": BED,
     "objects": [{"id": "nt25", "x": 0, "y": 0, "front": True, "svg": NOTE_SMALL, "keys": [{"at": 0, "attach": "hero.hand", "dx": 10, "dy": -20}]}],
     "actors": [hero(260, 812, 1.2, pose="hold", face="worried", look=0.4,
                     keys=[{"at": "you felt happier", "face": "sad", "dur": 0.5}])]},
    # 26. Your thumb is already on your temple (echo of shot 2).
    {"start": "Your thumb", "bg": "void", "camera": "drift", "transition": "cut",
     "cam_start": {"zoom": 2.2, "cx": 260, "cy": 560},
     "cam": [{"at": "Your thumb", "zoom": 2.4, "cx": 260, "cy": 555, "dur": 3.0, "ease": "inout"}],
     "fx": [{"type": "pulse", "x": 300, "y": 545, "r": 40, "period": 0.8, "color": "#FF9ECF"}, {"type": "stars", "n": 30}],
     "props": BACK("#140E26"),
     "actors": [hero(250, 812, 1.2, pose="think", face="worried", look=0.3, **FLOAT,
                     keys=[{"at": "gone forever#2", "face": "focused", "dur": 0.3}])]},
    # 27. Loop: back to the brain and its bubbles.
    {"start": "So tomorrow", "bg": "void", "transition": "zoom",
     "fx": [{"type": "stars", "n": 70, "speed": 0.6}, {"type": "pulse", "x": 270, "y": 580, "r": 150, "period": 1.6, "color": "#FF9ECF"}],
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 580},
     "cam": [{"at": "So tomorrow", "zoom": 1.35, "cx": 270, "cy": 620, "dur": 3.5, "ease": "inout"}],
     "objects": brain_shot("z")},
]

hud = [
    {"type": "title", "at": 0.05, "until": "One tap", "small": "WHAT IF YOU COULD", "text": "DELETE ANY MEMORY?", "color": "#FF9ECF", "size": 66, "top": 150},
    mtitle("no trace at all", "Day one", "NO TRACE", color="#F4F1FF", size=100),
    marker("Day one", "Tap#2", "", "DAY 1"),
    marker("Week one", "You delete a horror", "", "WEEK 1", color="#B9A6FF"),
    marker("Month one", "You get greedy", "", "MONTH 1", color="#7FE0FF"),
    {"type": "note", "at": "almost everything", "until": "But your brain", "label": "REAL SCIENCE", "text": "Almost no one remembers being 2."},
    mtitle("rebuilds it", "Pull one out", "REBUILT", small="EVERY TIME YOU REMEMBER", color="#B9A6FF", size=96),
    marker("Month three", "You delete burning", "", "MONTH 3", color="#FF8A3D"),
    {"type": "note", "at": "Your brain stamps", "until": "Weird, though", "label": "REAL SCIENCE", "text": "Scary moments are stored extra strongly."},
    marker("Month six", "You delete boredom", "", "MONTH 6", color="#5BA8FF"),
    marker("Year one", "You go bigger", "", "YEAR 1", color="#FFB547"),
    mtitle("delete this note", "already deleted it", "DON'T DELETE THIS NOTE", color="#FFF3C4", size=58, top=150, captions=False),
    mtitle("eleven times", "you felt happier", "11 TIMES", small="ALREADY DELETED", color="#FF6B6B", size=110, sfx="boom"),
    mtitle("the twelfth time", None, "#12", color="#FF9ECF", size=130),
]

ep.update({
    "ep": 52,
    "voiceover": "voiceover.wav",
    "accent": "#FF9ECF",
    "show_ep": False,
    "thumbnail": "eleven times+0.6",
    "highlights": {"any memory": "amber", "no trace at all": "amber", "never even know": "amber", "before you were three": "green",
                   "rebuilds it": "green", "drags others with it": "amber", "touch the stove again": "amber", "extra deep": "green",
                   "a bandage": "amber", "shrinks to a blur": "green", "A person": "amber", "have a cousin": "amber",
                   "eleven times": "amber", "twelfth time": "amber"},
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/unknown.mp3", "at": "But your brain"},
              {"track": "music/remember.mp3", "at": "inside your pillowcase"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "the stove again", "amp": 14, "dur": 0.5},
               {"at": "A person", "amp": 12, "dur": 0.5},
               {"at": "eleven times", "amp": 10, "dur": 0.4, "sfx": ""}],
    "flashes": [{"at": "Tap#2", "dur": 0.15, "color": "#fff"},
                {"at": "the stove again", "dur": 0.15, "color": "#FF6B3D"}],
    "sfx": [{"name": "riser", "at": "inside your pillowcase", "gain": 0.5}],
    "scenes": scenes,
})
for h in ep["hud"]:
    if h.get("until") is None:
        h.pop("until")
    if h.get("label") == "":
        h.pop("label")

(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes), "hud", len(hud))
