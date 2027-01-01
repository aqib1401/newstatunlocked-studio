import json, math, random
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
S = f"stroke='{INK}'"
J = "stroke-linejoin='round' stroke-linecap='round'"
FONT = "font-family='Chakra Petch' font-weight='700'"
RIM = "#F0C48A"


def O(id, x, y, svg, **kw):
    return {"id": id, "x": x, "y": y, "svg": svg, **kw}


def A(id="hero", char="hero", x=270, y=812, scale=1.0, **kw):
    return {"id": id, "char": char, "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral", **kw}


# ---------- full-screen eyelids: the episode's signature cut ----------
LT = f"<path d='M-900 -1600 L900 -1600 L900 -60 Q0 190 -900 -60 Z' fill='#0D0B14' stroke='{RIM}' stroke-width='7'/>"
LB = f"<path d='M-900 1600 L900 1600 L900 -60 Q0 190 -900 -60 Z' fill='#0D0B14' stroke='{RIM}' stroke-width='7'/>"


def lids(tag, close=None, opens=None):
    """close: anchor where the lids shut; opens: anchor where they open (the scene starts shut)."""
    top = {"shut": 540, "open": -260}
    bot = {"shut": 540, "open": 1200}
    st = "shut" if opens else "open"
    kt, kb = [], []
    if opens:
        kt.append({"at": opens, "y": top["open"], "dur": .22, "ease": "out"}); kb.append({"at": opens, "y": bot["open"], "dur": .22, "ease": "out"})
    if close:
        kt.append({"at": close, "y": top["shut"], "dur": .12, "ease": "in"}); kb.append({"at": close, "y": bot["shut"], "dur": .12, "ease": "in"})
    return [O("lb" + tag, 270, bot[st], LB, front=True, keys=kb), O("lt" + tag, 270, top[st], LT, front=True, keys=kt)]


# ---------- the giant eye ----------
SCLERA = "<rect x='-200' y='-300' width='940' height='1600' fill='#F4F1FF'/>"
VEINS = "".join(f"<path d='M{x} {y} q{dx} {dy} {2*dx} {dy/2} t{dx} {-dy}' stroke='#FF6B6B' stroke-width='5' fill='none' opacity='.75'/>"
                for x, y, dx, dy in ((0, 560, 28, 26), (10, 640, 26, -22), (30, 690, 24, 20), (540, 540, -28, 24), (535, 620, -26, -24), (515, 690, -24, 18)))
LASH = "".join(f"<path d='M{x} {y} q{dx} {-40} {dx*2.1} {-78}' stroke='{RIM}' stroke-width='9' fill='none' stroke-linecap='round'/>"
               for x, y, dx in ((-230, -48, -16), (-155, -20, -11), (-78, -4, -6), (0, 2, 0), (78, -4, 6), (155, -20, 11), (230, -48, 16)))
# arched lids: hanging from above / rising from below, leaving an almond between them
ET = f"<path d='M-700 -1300 L700 -1300 L700 190 L300 190 Q0 -190 -300 190 L-700 190 Z' fill='#1D1A2A' stroke='{RIM}' stroke-width='9' {J}/>"
EB = f"<path d='M-700 1300 L700 1300 L700 0 L300 0 Q0 190 -300 0 L-700 0 Z' fill='#1D1A2A' stroke='{RIM}' stroke-width='9' {J}/>"


def iris(world, cid, col="#3D7BF0"):
    """An iris whose pupil is a window onto the current age."""
    spokes = "".join(f"<path d='M{120*math.cos(a):.0f} {120*math.sin(a):.0f} L{150*math.cos(a):.0f} {150*math.sin(a):.0f}' stroke='#fff' stroke-width='4' opacity='.45'/>" for a in [i*math.pi/14 for i in range(28)])
    return (f"<defs><clipPath id='{cid}'><circle r='112'/></clipPath></defs><circle r='158' fill='{col}' {S} stroke-width='9'/>{spokes}"
            f"<g clip-path='url(#{cid})'>{world}</g><circle r='112' fill='none' {S} stroke-width='7'/><circle cx='-52' cy='-62' r='22' fill='#fff' opacity='.9'/><circle cx='-22' cy='-84' r='9' fill='#fff' opacity='.9'/>")


def sky(c, g):
    return f"<rect x='-120' y='-120' width='240' height='240' fill='{c}'/><rect x='-120' y='40' width='240' height='90' fill='{g}'/>"


W_HOME = sky("#FFB98A", "#5BBF6A") + f"<rect x='-48' y='-20' width='96' height='66' fill='#F4E3C8' {S} stroke-width='5'/><path d='M-64 -18 L0 -74 L64 -18 Z' fill='#E8483F' {S} stroke-width='5' {J}/><rect x='-12' y='8' width='24' height='38' fill='#6B4A3A' {S} stroke-width='4'/>"
W_OAK = sky("#8FD3FF", "#3E8A4C") + f"<rect x='-12' y='-10' width='24' height='66' fill='#7A5238' {S} stroke-width='5'/><circle cx='-34' cy='-26' r='34' fill='#3E8A4C' {S} stroke-width='5'/><circle cx='34' cy='-26' r='34' fill='#3E8A4C' {S} stroke-width='5'/><circle cy='-52' r='40' fill='#5BBF6A' {S} stroke-width='5'/>"
W_FUT = sky("#3A2A8C", "#1B1C38") + "".join(f"<rect x='{x}' y='{-h+44}' width='30' height='{h}' rx='6' fill='{c}' {S} stroke-width='5'/>" for x, h, c in ((-92, 70, "#E46F8E"), (-54, 120, "#4FE0E0"), (-14, 150, "#C8FF4D"), (28, 100, "#9B7BF0"), (66, 128, "#4FE0E0")))
W_ICE = sky("#BFE3FF", "#F4FBFF") + f"<path d='M-120 46 L-60 -60 L-10 30 L40 -84 L120 46 Z' fill='#DDF3FF' {S} stroke-width='5' {J}/>"
W_RED = sky("#3A0D14", "#1A0A0E") + "<circle cy='10' r='92' fill='#FF8A3C' opacity='.5'/><circle cy='10' r='74' fill='#FF4B2E'/>"


def eye(tag, worlds, blinks, wide=0, tail=None):
    """worlds[i] shows until blinks[i]. Lids snap shut on each blink."""
    ob = []
    for i, w in enumerate(worlds):
        ks = []
        if i > 0:
            ks.append({"at": blinks[i-1] + .12 if isinstance(blinks[i-1], (int, float)) else blinks[i-1] + "+0.12", "opacity": 1, "dur": .01})
        if i < len(blinks) and i < len(worlds) - 1:
            ks.append({"at": blinks[i] + .12 if isinstance(blinks[i], (int, float)) else blinks[i] + "+0.12", "opacity": 0, "dur": .01})
        ob.append(O(f"i{tag}{i}", 270, 590, iris(w, f"c{tag}{i}"), opacity=1 if i == 0 else 0, keys=ks, anim={"pulse": .035, "period": 1.1}))
    ty, by = 455 - wide, 715 + wide
    kt, kb = [], []
    for b in blinks:
        b2 = (lambda d: round(b + d, 2)) if isinstance(b, (int, float)) else (lambda d: f"{b}+{d}")
        kt += [{"at": b2(0), "y": 705, "dur": .1, "ease": "in"}, {"at": b2(.2), "y": ty, "dur": .16, "ease": "out"}]
        kb += [{"at": b2(0), "y": 660, "dur": .1, "ease": "in"}, {"at": b2(.2), "y": by, "dur": .16, "ease": "out"}]
    if tail:
        kt.append({"at": tail, "y": 705, "dur": .12, "ease": "in"}); kb.append({"at": tail, "y": 660, "dur": .12, "ease": "in"})
    return ob + [O("eb" + tag, 270, by, EB, front=True, keys=kb), O("et" + tag, 270, ty, ET, front=True, keys=kt)]


# ---------- other props ----------
FRIDGE = (f"<rect x='-62' y='-260' width='124' height='260' rx='14' fill='#DDE6F2' {S} stroke-width='7'/><path d='M-62 -160 L62 -160' {S} stroke-width='6'/>"
          f"<rect x='-46' y='-226' width='10' height='44' rx='5' fill='#7C86A3'/><rect x='-46' y='-138' width='10' height='64' rx='5' fill='#7C86A3'/>"
          f"<rect x='0' y='-236' width='34' height='30' fill='#FFD27A' {S} stroke-width='3'/><path d='M12 -130 L44 -126 L40 -94 L8 -98 Z' fill='#E46F8E' {S} stroke-width='3'/>")
TABLE = f"<rect x='180' y='700' width='170' height='16' rx='6' fill='#8A5A3A' {S} stroke-width='5'/><rect x='196' y='716' width='14' height='100' fill='#8A5A3A' {S} stroke-width='4'/><rect x='320' y='716' width='14' height='100' fill='#8A5A3A' {S} stroke-width='4'/>"
PLATE = f"<ellipse rx='46' ry='11' fill='#F4F1FF' {S} stroke-width='5'/><path d='M-28 -4 Q0 -44 28 -4 Z' fill='#FFB547' {S} stroke-width='5'/><circle cx='-6' cy='-16' r='5' fill='#E8483F'/><circle cx='10' cy='-12' r='5' fill='#E8483F'/>"
STEAM = "<path d='M-14 0 q-10 -14 0 -28 t0 -28 M12 0 q-10 -14 0 -28 t0 -28' stroke='#fff' stroke-width='5' fill='none' stroke-linecap='round' opacity='.7'/>"
OAK = (f"<path d='M-46 0 Q-26 -60 -30 -150 L30 -150 Q26 -60 50 0 Z' fill='#7A5238' {S} stroke-width='7' {J}/><path d='M-10 -20 Q-4 -70 -8 -130 M14 -14 Q8 -60 12 -110' stroke='#5B3A26' stroke-width='5' fill='none'/>"
       + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' {S} stroke-width='7'/>" for x, y, r, c in ((-112, -190, 76, "#3E8A4C"), (112, -190, 76, "#3E8A4C"), (-62, -270, 84, "#4CA35A"), (66, -272, 82, "#4CA35A"), (0, -210, 92, "#5BBF6A")))
       + "".join(f"<circle cx='{x}' cy='{y}' r='9' fill='#C98A3C' {S} stroke-width='3'/>" for x, y in ((-90, -170), (-20, -230), (50, -180), (96, -230), (-60, -290), (30, -290))))
FINGER = f"<rect x='-27' y='-20' width='54' height='340' rx='27' fill='#1D1A2A' stroke='{RIM}' stroke-width='8'/><path d='M-13 -2 Q0 -12 13 -2 L13 22 Q0 30 -13 22 Z' fill='#4A4560'/>"
TEAR = f"<path d='M0 -26 Q20 4 20 14 A20 20 0 0 1 -20 14 Q-20 4 0 -26 Z' fill='#7FD1FF' {S} stroke-width='5'/>"
MINI = f"<path d='M-46 0 Q0 -44 46 0 Q0 44 -46 0 Z' fill='#F4F1FF' stroke='{RIM}' stroke-width='5'/><circle r='17' fill='#3D7BF0' {S} stroke-width='4'/><circle r='7' fill='{INK}'/>"
MINIC = f"<path d='M-46 0 Q0 -44 46 0 Q0 44 -46 0 Z' fill='#1D1A2A' stroke='{RIM}' stroke-width='5'/><path d='M-46 0 Q0 36 46 0' fill='none' stroke='{RIM}' stroke-width='6'/>"
BRAIN = (f"<path d='M-110 20 C-140 -40 -90 -110 -30 -100 C0 -140 70 -120 85 -80 C140 -70 150 0 110 30 C110 80 40 100 0 80 C-40 105 -110 80 -110 20 Z' fill='#FF9EC4' {S} stroke-width='8'/>"
         "<path d='M-70 -40 q30 -30 50 0 t50 -10 M-80 20 q40 -30 70 0 t80 -10 M10 -90 q-10 40 20 60' stroke='#C95C8C' stroke-width='8' fill='none' stroke-linecap='round'/>")


def frame(world=None):
    inner = (f"<g transform='scale(.62)'>{world}</g>" if world else "<rect x='-62' y='-62' width='124' height='124' fill='#07060C'/>")
    return (f"<defs><clipPath id='fr{abs(hash(world)) % 9999}'><rect x='-60' y='-56' width='120' height='112'/></clipPath></defs><rect x='-72' y='-86' width='144' height='172' fill='#2A2833' {S} stroke-width='6'/>"
            f"<g clip-path='url(#fr{abs(hash(world)) % 9999})'>{inner}</g>" + "".join(f"<rect x='{x}' y='{y}' width='18' height='12' rx='3' fill='#F4F1FF'/>" for x in (-60, -24, 12, 44) for y in (-78, 66)))


FUR = "#D9A066"
DOG = (f"<g stroke='{INK}' stroke-width='5'><path d='M-58 -6 Q-90 -30 -82 -60' stroke-width='15' fill='none' stroke-linecap='round'/><path d='M-58 -6 Q-90 -30 -82 -60' stroke='{FUR}' stroke-width='7' fill='none' stroke-linecap='round'/>"
       f"<ellipse rx='60' ry='32' fill='{FUR}'/><rect x='-48' y='14' width='14' height='40' rx='6' fill='{FUR}'/><rect x='30' y='14' width='14' height='40' rx='6' fill='{FUR}'/><circle cx='62' cy='-30' r='30' fill='{FUR}'/>"
       f"<ellipse cx='50' cy='-56' rx='12' ry='22' fill='#8A5A3A' transform='rotate(-20 50 -56)'/><circle cx='72' cy='-36' r='5' fill='{INK}' stroke='none'/><circle cx='90' cy='-24' r='7' fill='{INK}' stroke='none'/>"
       f"<path d='M66 -12 L96 -14' stroke-width='4'/><path d='M78 -13 Q80 14 90 12 Q98 8 92 -13 Z' fill='#FF8FA3' stroke-width='4'/></g>")
BALL = f"<circle r='22' fill='#E0443E' {S} stroke-width='5'/><path d='M-20 -4 Q0 10 20 -4' stroke='#F4F1FF' stroke-width='5' fill='none'/>"


def bubble(inner, w=170, col="#F4F1FF"):
    return (f"<rect x='{-w/2}' y='-42' width='{w}' height='84' rx='26' fill='{col}' {S} stroke-width='5'/><path d='M-20 40 L-34 74 L8 40 Z' fill='{col}' {S} stroke-width='5' {J}/><rect x='-22' y='30' width='32' height='12' fill='{col}'/>{inner}")


GLYPH = f"<path d='M-56 -14 L-36 18 L-16 -14 M-46 2 L-26 2 M2 -16 a16 16 0 1 0 1 0 M2 0 L2 20 M34 -16 L34 18 L58 18 M34 0 L52 -8' stroke='{INK}' stroke-width='8' fill='none' {J}/>"
QQ = f"<text y='20' text-anchor='middle' {FONT} font-size='62' fill='#E8483F'>???</text>"
# Big Dipper: now and bent
DIP = [(95, 520), (185, 545), (245, 585), (310, 625), (335, 715), (440, 715), (445, 615)]
BEND = [(165, 470), (190, 560), (250, 590), (315, 620), (345, 700), (430, 690), (380, 560)]
EDGE = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3)]


def lines(p, c):
    return "".join(f"<path d='M{p[a][0]-270} {p[a][1]-600} L{p[b][0]-270} {p[b][1]-600}' stroke='{c}' stroke-width='5' stroke-dasharray='10 9'/>" for a, b in EDGE)


STAR = "<circle r='30' fill='#FFE9A8' opacity='.22'/><path d='M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z' fill='#FFF3C4'/>"
SHOOT = "<path d='M-10 -18 L-260 0 L-10 18 Z' fill='#8FD3FF' opacity='.45'/><path d='M-10 -10 L-170 0 L-10 10 Z' fill='#fff' opacity='.7'/>" + STAR.replace("r='30'", "r='60'").replace("M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z", "M0 -44 L12 -12 L44 0 L12 12 L0 44 L-12 12 L-44 0 L-12 -12 Z")
WINDOW = (f"<rect x='270' y='440' width='190' height='190' rx='10' fill='#1B2050' {S} stroke-width='8'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='3' fill='#fff'/>" for x, y in ((300, 470), (340, 520), (420, 480), (440, 560), (310, 590))))
WINF = f"<path d='M365 440 L365 630 M270 535 L460 535' stroke='#6B4A3A' stroke-width='9'/><rect x='270' y='440' width='190' height='190' rx='10' fill='none' stroke='#6B4A3A' stroke-width='12'/>"
BED = f"<rect x='52' y='640' width='22' height='175' rx='8' fill='#6B4A3A' {S} stroke-width='5'/><rect x='60' y='735' width='410' height='52' rx='12' fill='#F4F1FF' {S} stroke-width='6'/><rect x='80' y='706' width='100' height='38' rx='16' fill='#BFE3FF' {S} stroke-width='5'/><rect x='446' y='700' width='22' height='115' rx='8' fill='#6B4A3A' {S} stroke-width='5'/>"
BLANKET = f"<path d='M196 690 Q320 664 456 706 L456 786 L196 786 Z' fill='#7A5BD5' {S} stroke-width='6' {J}/><path d='M206 712 Q320 690 446 724' stroke='#9B7BF0' stroke-width='8' fill='none'/>"
MOON = f"<circle r='26' fill='#FFF3C4'/><circle cx='9' cy='-6' r='22' fill='#1B2050'/>"
ZZ = f"<text {FONT} font-size='54' fill='#8FD3FF' stroke='{INK}' stroke-width='3' paint-order='stroke'>Z</text>"
SUN = "<circle r='118' fill='#FFD27A' opacity='.28'/>" + "".join(f"<path d='M0 -92 L12 -128 L-12 -128 Z' transform='rotate({a})' fill='#FFB547'/>" for a in range(0, 360, 30)) + f"<circle r='80' fill='#FFD27A' {S} stroke-width='6'/>"
OCEAN = f"<circle r='212' fill='#6FA8FF' opacity='.15'/><circle r='190' fill='#2F7FE0' {S} stroke-width='8'/>"
CONT = [(-95, -85, "M-60 -45 Q-10 -75 45 -50 Q60 -20 35 10 Q10 40 -15 45 Q-50 20 -60 -45 Z", "#5BBF6A"), (-70, 90, "M-32 -50 Q20 -58 36 -18 Q28 30 0 66 Q-26 36 -32 -50 Z", "#7CCB5E"),
        (70, 20, "M-45 -55 Q0 -70 46 -38 Q56 10 20 60 Q-10 66 -20 20 Q-56 -10 -45 -55 Z", "#E8B95A"), (75, -100, "M-70 -28 Q0 -62 66 -20 Q60 24 10 30 Q-50 34 -70 -28 Z", "#4CA35A"), (115, 105, "M-32 -24 Q4 -38 34 -12 Q30 24 -4 28 Q-34 18 -32 -24 Z", "#F28A3D")]
TOG = [(-58, -48), (-44, 48), (28, 20), (38, -66), (60, 78)]
SHIP = (f"<path d='M-150 -60 L150 -60 L112 0 L-120 0 Z' fill='#B5483A' {S} stroke-width='7' {J}/><rect x='-150' y='-72' width='300' height='16' fill='#F4F1FF' {S} stroke-width='5'/><rect x='-96' y='-132' width='120' height='60' fill='#F4F1FF' {S} stroke-width='6'/>"
        + "".join(f"<circle cx='{x}' cy='-102' r='10' fill='#7FD1FF' {S} stroke-width='4'/>" for x in (-72, -36, 0)) + f"<rect x='44' y='-150' width='34' height='78' fill='#FFB547' {S} stroke-width='6'/>")
CRACKS = "<rect x='-100' y='760' width='760' height='300' fill='#C98A4E'/>" + "".join(f"<path d='M{x} {y} l34 26 l-10 34 m10 -34 l46 -8 l20 30' stroke='#7A4A26' stroke-width='6' fill='none' {J}/>" for x, y in ((-10, 776), (110, 790), (230, 772), (340, 796), (440, 776), (60, 850), (300, 850)))
SEA = "<rect x='-400' y='0' width='800' height='700' fill='#2F7FE0' opacity='.88'/><path d='M-400 0 " + " ".join(f"Q{-400+i*60+30} -16 {-400+(i+1)*60} 0" for i in range(14)) + "' fill='#2F7FE0' stroke='#BFE9FF' stroke-width='7'/>"
REDSUN = f"<circle r='130' fill='#FF8A3C' opacity='.25'/><circle r='112' fill='#FF6A35' opacity='.5'/><circle r='95' fill='#FF4B2E' {S} stroke-width='3'/><circle cx='-26' cy='-30' r='26' fill='#FF7A45' opacity='.8'/><circle cx='36' cy='18' r='18' fill='#D9321C' opacity='.7'/><circle cx='-16' cy='46' r='14' fill='#D9321C' opacity='.7'/>"
YSUN = "<circle r='60' fill='#FFD27A' opacity='.3'/><circle r='42' fill='#FFE08A'/>"
EARTH = f"<circle r='26' fill='#4F9BFF' {S} stroke-width='4'/><path d='M-14 -10 Q0 -20 8 -8 Q4 6 -8 6 Z M4 8 Q16 4 14 14 Z' fill='#5BBF6A'/>"
GLASS = (f"<path d='M-90 -150 L90 -150 L90 -132 Q90 -45 12 0 Q90 45 90 132 L90 150 L-90 150 L-90 132 Q-90 45 -12 0 Q-90 -45 -90 -132 Z' fill='#BFE3FF' fill-opacity='.25' stroke='#F4F1FF' stroke-width='8'/>"
         f"<rect x='-112' y='-176' width='224' height='28' rx='8' fill='#8A5A3A' {S} stroke-width='6'/><rect x='-112' y='148' width='224' height='28' rx='8' fill='#8A5A3A' {S} stroke-width='6'/>")
SANDT, SANDB = "<path d='M-64 -62 L64 -62 Q40 -22 0 0 Q-40 -22 -64 -62 Z' fill='#FF8A3C'/>", "<path d='M-82 0 Q0 -120 82 0 Z' fill='#FF8A3C'/>"
STREAM = "<rect x='-4' y='0' width='8' height='110' fill='#FF8A3C'/>"
SOFA = f"<rect x='70' y='640' width='400' height='130' rx='30' fill='#7A5BD5' {S} stroke-width='7'/><rect x='50' y='700' width='70' height='115' rx='24' fill='#9B7BF0' {S} stroke-width='7'/><rect x='420' y='700' width='70' height='115' rx='24' fill='#9B7BF0' {S} stroke-width='7'/>"
SOFAF = f"<rect x='110' y='752' width='320' height='56' rx='18' fill='#9B7BF0' {S} stroke-width='7'/>"
PHONE = f"<rect x='-24' y='-46' width='48' height='88' rx='9' fill='#2A2833' {S} stroke-width='5'/><rect x='-17' y='-36' width='34' height='66' rx='4' fill='#C8FF4D'/>"
TAB = (f"<rect x='-62' y='-78' width='124' height='156' rx='24' fill='#C98A4E' {S} stroke-width='7'/>" + "".join(f"<path d='M{x} {y} l16 6 l-16 6 Z M{x+20} {y} l0 14' fill='#5B3A26' stroke='#5B3A26' stroke-width='4'/>" for y in (-54, -26, 2, 30) for x in (-44, -12, 20)))
SCROLL = f"<rect x='-58' y='-70' width='116' height='140' fill='#F4E3C8' {S} stroke-width='6'/><rect x='-72' y='-88' width='144' height='24' rx='12' fill='#D9B98A' {S} stroke-width='6'/><rect x='-72' y='64' width='144' height='24' rx='12' fill='#D9B98A' {S} stroke-width='6'/>" + "".join(f"<path d='M-40 {y} L40 {y}' stroke='#7A5238' stroke-width='6'/>" for y in (-42, -18, 6, 30))
BOOK = f"<path d='M-70 -80 L54 -80 Q70 -80 70 -64 L70 80 L-70 80 Z' fill='#E8483F' {S} stroke-width='7'/><rect x='-52' y='-54' width='100' height='44' rx='6' fill='#FFD27A' {S} stroke-width='4'/><path d='M-52 -80 L-52 80' stroke='#8A1F1A' stroke-width='6'/><path d='M-70 64 L70 64' stroke='#F4F1FF' stroke-width='10'/>"
TAP = f"<rect x='-50' y='-88' width='100' height='176' rx='16' fill='#2A2833' {S} stroke-width='7'/><rect x='-40' y='-70' width='80' height='140' rx='6' fill='#3D7BF0'/><path d='M-14 -24 L24 0 L-14 24 Z' fill='#fff'/>"

sc = []


def scene(**k):
    sc.append(k)


# 1 the eye: three blinks, three ages
scene(bg="void", camera="zoom_in", cx=270, cy=590, zoom=1.12, props=SCLERA, fx=[{"type": "dust", "n": 8}],
      objects=eye("a", [W_HOME, W_OAK, W_FUT, W_ICE], [.45, "you blinked", "went by"]))
# 2 the dare
scene(start="Try it", bg="dusk", camera="closeup", focus="hero", zoom=2.3, transition="zoom", fx=[{"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": .16}],
      actors=[A(y=815, scale=1.15, face="shocked", noblink=True, keys=[{"at": "don't blink", "scale": 1.3, "dur": .9}])])
# 3 kitchen
scene(start="Mom calls you", bg="warm_interior", camera="push", props=TABLE, fx=[{"type": "dust", "n": 12}],
      objects=[O("fr", 420, 815, FRIDGE), O("pl", 265, 692, PLATE), O("st", 265, 655, STEAM, anim={"bob": 7, "period": 1, "flicker": .3})] + lids("3", close="Blink#2"),
      actors=[A("mom", "mom", 110, 815, 1.15, pose="wave", face="happy"), A(x=325, y=822, scale=1.15, flip=True, face="neutral", noblink=True, keys=[{"at": "before your eyes", "face": "shocked", "rot": 4, "dur": .2}])])
# 4 the oak
scene(start="The kitchen is gone", bg="day_park", camera="reveal", cx=170, cy=660, zoom=1.6, transition="none", fx=[{"type": "clouds", "speed": 1, "opacity": .6}],
      objects=[O("oak", 345, 818, OAK, scale=1.02, anim={"sway": 1.2, "period": 2.6}), O("leaf", 300, 560, "<ellipse rx='10' ry='6' fill='#C8FF4D' stroke='#141218' stroke-width='3'/>", anim={"drift": [-18, 50], "sway": 40, "period": 1})] + lids("4", opens="The kitchen is gone"),
      actors=[A(x=115, y=822, scale=1.1, face="shocked", look=.8, keys=[{"at": "giant oak", "pose": "facepalm" if False else "think", "dur": .2}, {"at": "where the fridge", "pose": "point", "dur": .15}])])
# 5 fingers hold the lids
scene(start="So you hold", bg="void", camera="drift", props=SCLERA + VEINS, fx=[{"type": "alarm", "period": 1.0}],
      objects=eye("e", [W_OAK, W_FUT], ["It doesn't help"], wide=34) + [
          O("f1", 215, 400, f"<g transform='scale(1 -1)'>{FINGER}</g>", front=True, anim={"bob": 4, "period": .18}, keys=[{"at": "It doesn't help", "y": 470, "dur": .1}]),
          O("f2", 325, 795, FINGER, front=True, anim={"bob": 4, "period": .16}, keys=[{"at": "It doesn't help", "y": 745, "dur": .1}]),
          O("te", 480, 700, TEAR, front=True, keys=[{"at": "So you hold+0.5", "y": 900, "dur": .9, "ease": "in"}])])
# 6 fifteen a minute: 15 eyes close one after another
ob = []
for i in range(15):
    x, y = 110 + (i % 3) * 160, 535 + (i // 3) * 58
    at = f"fifteen times+{i*.06:.2f}"
    ob += [O(f"m{i}", x, y, MINI, keys=[{"at": at, "opacity": 0, "dur": .03}]), O(f"n{i}", x, y, MINIC, opacity=0, anim={"pulse": .05, "period": .8}, keys=[{"at": at, "opacity": 1, "dur": .03}])]
scene(start="People blink", bg="night_city", camera="zoom_in", cx=270, cy=590, zoom=1.1, props="<rect x='-200' y='-200' width='940' height='1400' fill='#151230' opacity='.82'/>", fx=[{"type": "stars", "n": 20}], objects=ob)
# 7 the brain cuts the black frame out
scene(start="and your brain hides", bg="lab", camera="push", transition="cut", fx=[{"type": "pulse", "x": 270, "y": 480, "r": 190, "period": 1.1, "color": "#FF9EC4"}],
      objects=[O("br", 270, 480, BRAIN, scale=.95, anim={"bob": 6, "period": 1.2}), O("fa", 100, 695, frame(W_OAK), keys=[{"at": "almost every", "x": 196, "dur": .25}]), O("fc", 440, 695, frame(W_FUT), keys=[{"at": "almost every", "x": 344, "dur": .25}]),
               O("fb", 270, 695, frame(), keys=[{"at": "hides", "y": 1150, "rot": 50, "dur": .6, "ease": "in"}])])
# 8 dog
scene(start="A friendly dog", bg="dusk", camera="pan_right", transition="whip", fx=[{"type": "dust", "n": 14}],
      objects=[O("dog", -100, 768, DOG, scale=1.15, anim={"bob": 9, "period": .35}, keys=[{"at": "A friendly dog", "x": 210, "dur": 1.0, "ease": "out"}]), O("ba", 275, 800, BALL)] + lids("8", close="Blink#4"),
      actors=[A(x=375, y=822, scale=1.1, flip=True, pose="crouch", face="happy", noblink=True)])
# 9 no dog
scene(start="No dog", bg="desert", camera="static", transition="none", fx=[{"type": "dust", "n": 30}],
      objects=[O("ba9", 275, 812, BALL, anim={"sway": 8, "period": 1.1})] + lids("9", opens="No dog"),
      actors=[A(x=375, y=826, scale=1.1, flip=True, pose="crouch", face="sad")])
# 10 hello in the new language
scene(start="You learn to say", bg="future_city", camera="push", fx=[{"type": "embers", "n": 14, "color": "#4FE0E0"}],
      objects=[O("b1", 200, 480, bubble(GLYPH), scale=.1, keys=[{"at": "hello", "scale": 1.05, "dur": .2, "ease": "back"}]), O("b2", 385, 525, bubble(GLYPH, col="#C8FF4D"), scale=.1, opacity=0, keys=[{"at": "new language", "opacity": 1, "scale": .8, "dur": .2, "ease": "back"}])] + lids("10", close="Blink#5"),
      actors=[A(x=150, y=818, scale=1.15, pose="wave", face="happy", noblink=True), A("p", "extra", 385, 818, 1.1, shirt="#4FE0E0", flip=True, pose="wave", face="happy")])
# 11 nobody speaks it
scene(start="Nobody speaks it", bg="snow", camera="pan_left", transition="none", fx=[{"type": "snow", "n": 30}],
      objects=[O("b3", 200, 480, bubble(GLYPH), scale=1.05), O("b4", 385, 525, bubble(QQ), scale=.8, anim={"sway": 4, "period": .5})] + lids("11", opens="Nobody speaks it"),
      actors=[A(x=150, y=812, scale=1.15, pose="shrug", face="worried"), A("q", "extra", 385, 812, 1.1, shirt="#C95C3C", flip=True, pose="shrug", face="shocked")])
# 12 the Big Dipper bends
stars = [O(f"s{i}", *DIP[i], STAR, anim={"pulse": .2, "period": .9 + i * .1}, keys=[{"at": "bends", "x": BEND[i][0], "y": BEND[i][1], "dur": 1.2}]) for i in range(7)]
scene(start="Soon even", bg="forest", camera="zoom_in", cx=270, cy=600, zoom=1.12, props="<rect x='-200' y='-200' width='940' height='1400' fill='#0A0B22'/>", front_props="<path d='M-60 1000 L-60 820 " + " ".join(f"L{x} {790 if i % 2 else 838}" for i, x in enumerate(range(-40, 620, 30))) + " L620 1000 Z' fill='#05060F'/>", fx=["stars"],
      objects=[O("l1", 270, 600, lines(DIP, "#8FD3FF"), keys=[{"at": "bends", "opacity": 0, "dur": .15}]), O("l2", 270, 600, lines(BEND, "#FF6B6B"), opacity=0, keys=[{"at": "bends+1.1", "opacity": 1, "dur": .15}])] + stars)
# 13 stars fly
scene(start="because its stars", bg="space", camera="drift", transition="zoom", fx=[{"type": "warp", "x": 270, "y": 560, "n": 26, "speed": .7}],
      objects=[O("sh", -120, 660, SHOOT, rot=-14, scale=1.2, keys=[{"at": "because its stars", "x": 420, "y": 525, "dur": 2.2, "ease": "linear"}]), O("sh2", 700, 760, SHOOT, rot=190, scale=.6, keys=[{"at": "because its stars+0.5", "x": 120, "y": 690, "dur": 1.8, "ease": "linear"}])])
# 14 the trick
scene(start="Then you find", bg="forest", camera="closeup", focus="hero", zoom=1.9, fx=[{"type": "embers", "n": 16, "color": "#C8FF4D"}],
      actors=[A(y=820, scale=1.15, pose="think", face="focused", keys=[{"at": "one trick", "pose": "point", "face": "smug", "dur": .18}])])
# 15 one night, one blink
scene(start="Sleep", bg="cool_interior", camera="push", props=WINDOW + BED, front_props=BLANKET, fx=[{"type": "dust", "n": 12, "color": "#8FD3FF"}],
      objects=[O("mo", 295, 590, MOON, keys=[{"at": "A whole night", "x": 435, "y": 480, "dur": 2.6, "ease": "linear"}]), O("wf", 0, 0, WINF), O("z1", 130, 640, ZZ, anim={"bob": 10, "sway": 8, "period": 1.5}), O("z2", 175, 590, ZZ, scale=1.35, anim={"bob": 12, "sway": 8, "period": 1.8})],
      actors=[A(x=340, y=742, scale=1.0, rot=-90, shadow=False, face="bored", pose="idle")])
# 16 a day awake
scene(start="But every day awake", bg="sky", camera="pan_right", transition="flash", props="<rect x='-200' y='-200' width='940' height='1400' fill='#4F8FE0'/>", fx=[{"type": "clouds", "speed": 6, "opacity": .7}, {"type": "speedlines", "dir": "right", "n": 10, "speed": 1.6}],
      objects=[O("sun", 60, 700, SUN, anim={"spin": 70}, keys=[{"at": "But every day awake", "x": 270, "y": 560, "dur": 1.4}, {"at": "million years", "x": 480, "y": 700, "dur": 1.2}])])
# 17 continents crash
scene(start="So in a few weeks", bg="space", camera="zoom_in", cx=270, cy=600, zoom=1.15, fx=["stars"],
      objects=[O("oc", 270, 600, OCEAN)] + [O(f"ct{i}", 270 + x, 600 + y, f"<path d='{d}' fill='{c}' {S} stroke-width='6' {J}/>", keys=[{"at": "crashed-1.1", "x": 270 + TOG[i][0], "y": 600 + TOG[i][1], "rot": (-1) ** i * 9, "dur": 1.15, "ease": "in"}]) for i, (x, y, d, c) in enumerate(CONT)])
# 18 oceans gone
scene(start="In ten weeks", bg="desert", camera="static", props=CRACKS, fx=[{"type": "embers", "n": 26}, {"type": "pulse", "x": 268, "y": 478, "r": 240, "period": 1.2, "color": "#FFD27A"}],
      objects=[O("bs", 268, 478, SUN, scale=1.05, anim={"spin": 20}, keys=[{"at": "so hot", "scale": 1.7, "dur": 1.2}]), O("sp", 235, 655, SHIP, anim={"sway": 2, "period": 1.6}, keys=[{"at": "In ten weeks+0.6", "y": 806, "rot": 9, "dur": 1.5, "ease": "in"}]),
               O("se", 270, 650, SEA, front=True, anim={"bob": 5, "period": 1.3}, keys=[{"at": "In ten weeks+0.6", "y": 1060, "dur": 1.7, "ease": "in"}])])
# 19 red giant
scene(start="And in less than", bg="space", camera="pull", transition="whip", props="<rect x='-200' y='-200' width='940' height='1400' fill='#0B0716'/>", fx=["stars"],
      objects=[O("ys", 210, 590, YSUN, keys=[{"at": "swells up", "opacity": 0, "dur": .3}]), O("rs", 210, 590, REDSUN, scale=.3, opacity=0, anim={"pulse": .03, "period": .8}, keys=[{"at": "swells up", "opacity": 1, "dur": .15}, {"at": "swells up+0.15", "scale": 2.3, "dur": 1.0, "ease": "in"}]), O("ea", 440, 690, EARTH, anim={"bob": 5, "period": 1.2, "spin": 20})])
# 20 hourglass of suns
scene(start="Five billion years", bg="mars", camera="push", fx=[{"type": "embers", "n": 30}],
      objects=[O("g0", 270, 620, "<circle r='210' fill='#1A0A12' opacity='.55'/>"), O("sdt", 270, 620, SANDT, keys=[{"at": "used up", "scale": .15, "dur": 1.3}]), O("str", 270, 625, STREAM, anim={"flicker": .4, "period": .1}), O("sdb", 270, 766, SANDB, scale=.35, keys=[{"at": "Five billion years", "scale": 1, "dur": 3.2}]), O("gl", 270, 620, GLASS)])
# 21 did you blink
scene(start="So... did you blink", bg="void", camera="reveal", cx=270, cy=590, zoom=1.7, transition="cut", props=SCLERA, fx=[{"type": "dust", "n": 8}], objects=eye("h", [W_RED, W_RED], ["end:did you blink"]))
# 22 you, watching this
mm = []
for i in range(10):
    x, y = 90 + (i % 5) * 88, 420 + (i // 5) * 62
    mm += [O(f"k{i}", x, y, MINIC, scale=.1, opacity=0, keys=[{"at": f"you've probably+{i*.13:.2f}", "opacity": 1, "scale": .8, "dur": .1, "ease": "back"}])]
scene(start="Since this video", bg="cool_interior", camera="push", props=SOFA, front_props=SOFAF, fx=[{"type": "pulse", "x": 300, "y": 700, "r": 90, "period": .9, "color": "#C8FF4D"}],
      objects=mm + [O("ph", 0, 0, PHONE, front=True, keys=[{"at": "Since this video", "attach": "hero.hand", "dur": .01}])],
      actors=[A(x=260, y=812, scale=1.05, pose="hold", face="neutral", keys=[{"at": "about ten times", "face": "shocked", "dur": .1}])])
# 23 all of written history, twice
its = [TAB, SCROLL, BOOK, TAP]
ob = []
for r, at in ((0, "All of written"), (1, "twice")):
    for i, p in enumerate(its):
        ob.append(O(f"h{r}{i}", 82 + i * 125, 545 + r * 190, p, scale=.1, opacity=0, anim={"bob": 5, "period": 1 + i * .2}, keys=[{"at": f"{at}+{i*(.2 if r == 0 else .05):.2f}", "opacity": 1, "scale": .8, "dur": .15, "ease": "back"}]))
scene(start="That's ten thousand", bg="earth_orbit", camera="static", transition="flash", fx=["stars", {"type": "rays", "x": 270, "y": 620, "spin": 8, "opacity": .16}], objects=ob + lids("23", close="end:twice+0.35"))

T = lambda at, until, small, text, color, size, **k: dict(type="title", at=at, until=until, small=small, text=text, color=color, size=size, captions=k.pop("captions", True), **k)
ep.update({
    "music": [{"track": "music/syntheticity.mp3", "at": 0}, {"track": "music/surreptitious.mp3", "at": "A friendly dog"}, {"track": "music/crossroads.mp3", "at": "But every day awake"}],
    "music_db_below_voice": 20, "thumbnail": 1.0, "accent": "#C8FF4D", "show_ep": False,
    "highlights": {"thousand years": "green", "Blink": "red", "oak tree": "green", "No dog": "red", "Big Dipper": "amber", "one blink": "green", "oceans are gone": "red", "red giant": "red"},
    "hud": [
        T(0.0, "Try it", "WHAT IF EVERY BLINK", "SKIPPED 1,000 YEARS?", "#C8FF4D", 50, captions=False, top=130),
        T("don't blink", "Mom calls", "", "DON'T BLINK", "#FF6B6B", 78, captions=False),
        T("fifteen times", "and your brain", "15 BLINKS A MINUTE =", "15,000 YEARS", "#FFD27A", 68),
        T("just one blink", "But every day", "ONE NIGHT =", "1 BLINK", "#8FD3FF", 84),
        T("fourteen million", "So in a few", "EVERY DAY AWAKE", "14,000,000 YEARS", "#FFD27A", 54),
        T("red giant", "Five billion", "", "RED GIANT", "#FF6B6B", 84),
        T("ten thousand years", "All of written", "", "10,000 YEARS", "#C8FF4D", 70),
    ],
    "shakes": [{"at": "crashed", "amp": 14, "dur": .5}, {"at": "swells up+0.9", "amp": 10, "dur": .8}],
    "sfx": [{"name": "swish", "at": "Blink#2", "gain": .5}, {"name": "swish", "at": "Blink#4", "gain": .5}],
    "scenes": sc,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(sc))
