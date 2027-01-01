import json, math, random
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
S = f"stroke='{INK}'"
J = "stroke-linejoin='round' stroke-linecap='round'"


def O(id, x, y, svg, **kw):
    d = {"id": id, "x": x, "y": y, "svg": svg}
    d.update(kw)
    return d


def A(id="hero", char="hero", x=270, y=812, scale=1.0, **kw):
    d = {"id": id, "char": char, "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


# ---------- props ----------
R0 = 205
LANDS = [
    (-95, -75, "M-70 -40 Q-20 -75 45 -50 Q75 -20 40 10 Q20 50 -10 60 Q-35 30 -60 15 Q-90 -10 -70 -40 Z"),
    (-40, 95, "M-30 -50 Q20 -60 35 -20 Q30 30 0 70 Q-25 40 -35 0 Z"),
    (95, -20, "M-55 -85 Q0 -115 50 -80 Q85 -40 70 10 Q60 70 20 85 Q-15 60 -25 15 Q-70 -10 -55 -85 Z"),
]


def globe(sea="#16306B", land="#2C4C86"):
    return (f"<circle r='{R0+34}' fill='#6FA8FF' opacity='0.10'/><circle r='{R0+16}' fill='#6FA8FF' opacity='0.18'/>"
            f"<circle r='{R0}' fill='{sea}' {S} stroke-width='7'/>"
            + "".join(f"<path transform='translate({x} {y})' d='{p}' fill='{land}' {S} stroke-width='4'/>" for x, y, p in LANDS))


def lights(seed, cx, cy, n=17, sp=30):
    r = random.Random(seed)
    s = ""
    for _ in range(n):
        x, y = cx + r.gauss(0, sp * .55), cy + r.gauss(0, sp * .55)
        q = r.choice([2.5, 3.5, 4.5, 6])
        s += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{q*2.4}' fill='#FFB547' opacity='0.25'/><circle cx='{x:.0f}' cy='{y:.0f}' r='{q}' fill='#FFE08A'/>"
    return s


CL = [(-130, -85), (-90, -100), (-60, -60), (-100, -45), (-40, 75), (-35, 120), (70, -90), (115, -80), (90, -30), (130, -25), (110, 30), (75, -60)]
DOT = "<circle r='24' fill='#C8FF4D' opacity='0.25'/><circle r='9' fill='#C8FF4D'/><circle r='4' fill='#fff'/>"


def car(c="#E8483F", sports=True):
    body = ("M-120 0 L-118 -28 Q-80 -42 -50 -44 L-15 -74 Q25 -80 55 -48 L112 -36 Q124 -20 120 0 Z" if sports else
            "M-110 0 L-110 -40 L-70 -46 L-45 -86 L45 -86 L72 -46 L110 -40 L110 0 Z")
    win = "M-34 -46 L-8 -67 Q20 -71 38 -48 Z" if sports else "M-58 -48 L-38 -78 L38 -78 L58 -48 Z"
    return (f"<path d='{body}' fill='{c}' {S} stroke-width='6' {J}/><path d='{win}' fill='#BFE3FF' {S} stroke-width='4'/>"
            + "".join(f"<circle cx='{x}' cy='0' r='23' fill='#2A2833' {S} stroke-width='5'/><circle cx='{x}' cy='0' r='9' fill='#B8C2D8'/>" for x in (-68, 68)))


CARTOP = (f"<rect x='-44' y='-85' width='88' height='170' rx='28' fill='#E8483F' {S} stroke-width='6'/>"
          f"<path d='M-32 -30 Q0 -48 32 -30 L28 -4 L-28 -4 Z' fill='#BFE3FF' {S} stroke-width='4'/><path d='M-28 50 L28 50 L32 66 L-32 66 Z' fill='#BFE3FF' {S} stroke-width='4'/>"
          "<rect x='-10' y='-82' width='6' height='160' fill='#fff' opacity='0.8'/><rect x='4' y='-82' width='6' height='160' fill='#fff' opacity='0.8'/>"
          "<path d='M-34 -84 L-60 -230 L0 -230 Z M34 -84 L0 -230 L60 -230 Z' fill='#FFE9A8' opacity='0.3'/>")
ROAD = (f"<rect x='-100' y='-100' width='740' height='1200' fill='#4E8F57'/><rect x='95' y='-100' width='350' height='1200' fill='#4A4858' {S} stroke-width='7'/>"
        "<rect x='108' y='-100' width='7' height='1200' fill='#FFE9A8'/><rect x='425' y='-100' width='7' height='1200' fill='#FFE9A8'/>")
DASH = "".join(f"<rect x='{x}' y='{y}' width='10' height='70' fill='#F4F1FF'/>" for y in range(-3600, 1000, 130) for x in (-62, 55))
BUSH = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#2F6B3C' {S} stroke-width='5'/>" for i, y in enumerate(range(-3600, 1000, 210)) for x, r in ((-235 if i % 2 else 235, 34), (-215 if i % 2 else 212, 22)))


def cone(faded=False, big=1):
    c, w = ("#C9A88F", "#D8D2C4") if faded else ("#FF7A2E", "#FFFFFF")
    vine = ("<path d='M-50 -14 Q-20 -50 -30 -90 Q10 -110 4 -150' stroke='#3E8A4C' stroke-width='7' fill='none' stroke-linecap='round'/>"
            + "".join(f"<ellipse cx='{x}' cy='{y}' rx='11' ry='7' fill='#5BBF6A' {S} stroke-width='3'/>" for x, y in ((-36, -50), (-18, -84), (10, -112), (-4, -140)))) if faded else ""
    return (f"<path d='M-62 -12 L-16 -165 Q0 -176 16 -165 L62 -12 Z' fill='{c}' {S} stroke-width='7' {J}/>"
            f"<path d='M-44 -72 L-33 -108 L33 -108 L44 -72 Z' fill='{w}' {S} stroke-width='5'/>"
            f"<rect x='-82' y='-16' width='164' height='22' rx='7' fill='{c}' {S} stroke-width='7'/>{vine}")


NAMETAG = (f"<rect x='-46' y='-24' width='92' height='46' rx='8' fill='#fff' {S} stroke-width='5'/><rect x='-46' y='-24' width='92' height='15' rx='5' fill='#3D7BF0'/>"
           f"<text y='15' text-anchor='middle' font-family='Inter' font-weight='900' font-size='24' fill='{INK}'>GARY</text>")
PHONE = (f"<rect x='-58' y='-112' width='116' height='224' rx='20' fill='#2A2833' {S} stroke-width='7'/><rect x='-47' y='-94' width='94' height='188' rx='8' fill='#5B3FD6'/>"
         "<text y='-30' text-anchor='middle' font-family='Inter' font-weight='900' font-size='38' fill='#fff'>7:00</text>"
         "<text y='-4' text-anchor='middle' font-family='Inter' font-weight='800' font-size='15' fill='#FFD27A'>ALARM</text>"
         "<rect x='-36' y='34' width='72' height='32' rx='16' fill='#FF6B6B'/><text y='55' text-anchor='middle' font-family='Inter' font-weight='800' font-size='14' fill='#fff'>SNOOZE</text>")
MANSION = (f"<rect x='-210' y='-170' width='420' height='170' fill='#F4E3C8' {S} stroke-width='6'/><path d='M-230 -168 L-190 -235 L190 -235 L230 -168 Z' fill='#6B5BA8' {S} stroke-width='6' {J}/>"
           f"<path d='M-75 -168 L0 -250 L75 -168 Z' fill='#FFF3DC' {S} stroke-width='6' {J}/>"
           + "".join(f"<rect x='{x}' y='-165' width='14' height='165' fill='#fff' {S} stroke-width='4'/>" for x in (-72, -40, 26, 58))
           + "".join(f"<rect x='{x}' y='{y}' width='34' height='42' rx='4' fill='#FFD27A' {S} stroke-width='4'/>" for x in (-190, -134, 100, 156) for y in (-145, -75))
           + f"<rect x='-20' y='-80' width='40' height='80' rx='16' fill='#8A4B3A' {S} stroke-width='5'/>")


def shelves():
    r = random.Random(4)
    s = ""
    for y in (470, 560, 650, 740):
        s += f"<rect x='-20' y='{y}' width='580' height='14' fill='#8A90A8' {S} stroke-width='4'/>"
        x = -5
        while x < 545:
            w, h = r.choice([(30, 48), (38, 60), (46, 40), (26, 66)])
            s += f"<rect x='{x}' y='{y-h}' width='{w}' height='{h}' rx='5' fill='{r.choice(['#FF6B6B','#FFD27A','#5BBF6A','#4F9BFF','#F28A3D','#E46F8E'])}' {S} stroke-width='4'/><rect x='{x+4}' y='{y-h*0.65}' width='{w-8}' height='{h*0.28}' fill='#fff' opacity='0.85'/>"
            x += w + 5
    return s


TROLLEY = (f"<path d='M-70 -100 L60 -100 L44 -34 L-50 -34 Z' fill='#C9D2E8' {S} stroke-width='6' {J}/><path d='M-70 -100 L-96 -118' {S} stroke-width='8' stroke-linecap='round'/>"
           "<path d='M-40 -98 L-32 -36 M-10 -98 L-8 -36 M22 -98 L16 -36' stroke='#7C86A3' stroke-width='4'/>"
           f"<rect x='-50' y='-140' width='34' height='42' fill='#FF6B6B' {S} stroke-width='4'/><circle cx='6' cy='-118' r='20' fill='#5BBF6A' {S} stroke-width='4'/><rect x='24' y='-134' width='26' height='36' fill='#FFD27A' {S} stroke-width='4'/>"
           f"<circle cx='-38' cy='-14' r='11' fill='#2A2833'/><circle cx='34' cy='-14' r='11' fill='#2A2833'/>")
BULB_G = "<circle r='210' fill='#FFD27A' opacity='0.12'/><circle r='150' fill='#FFD27A' opacity='0.2'/><path d='M-62 50 Q-110 0 -100 -50 Q-80 -125 0 -125 Q80 -125 100 -50 Q110 0 62 50 Q50 70 48 90 L-48 90 Q-50 70 -62 50 Z' fill='#FFE08A'/>"
BULB = (f"<path d='M-62 50 Q-110 0 -100 -50 Q-80 -125 0 -125 Q80 -125 100 -50 Q110 0 62 50 Q50 70 48 90 L-48 90 Q-50 70 -62 50 Z' fill='#8894C8' fill-opacity='0.3' stroke='#F4F1FF' stroke-width='7'/>"
        f"<path d='M-24 88 L-34 0 L-12 -22 L0 4 L12 -22 L34 0 L24 88' stroke='#FF9F43' stroke-width='6' fill='none' {J}/>"
        f"<rect x='-50' y='90' width='100' height='58' rx='8' fill='#9AA3BF' {S} stroke-width='6'/><path d='M-50 108 L50 108 M-50 128 L50 128' {S} stroke-width='5'/><rect x='-5' y='-420' width='10' height='0' fill='#000'/>")


def block(w, h, seed):
    r = random.Random(seed)
    base = f"<rect x='{-w/2}' y='{-h}' width='{w}' height='{h+40}' fill='#1B1C38' {S} stroke-width='6'/>"
    dark = "".join(f"<rect x='{x}' y='{y}' width='13' height='15' fill='#0E0F22'/>" for y in range(-h+14, -10, 27) for x in range(int(-w/2)+12, int(w/2)-18, 23))
    lit = "".join(f"<rect x='{x}' y='{y}' width='13' height='15' fill='{r.choice(['#FFE08A','#FFD27A','#FFF3C4'])}'/>" for y in range(-h+14, -10, 27) for x in range(int(-w/2)+12, int(w/2)-18, 23) if r.random() < .82)
    return base + dark, lit


def milky():
    r = random.Random(7)
    s = "<rect x='-200' y='-200' width='940' height='1400' fill='#0A0B22'/><g transform='rotate(-32 270 480)'>"
    for h, c, o in ((300, "#5B4BC8", .22), (210, "#7D6BE8", .26), (130, "#B79CF5", .3), (62, "#FFE3D0", .4)):
        s += f"<ellipse cx='270' cy='480' rx='620' ry='{h/2}' fill='{c}' opacity='{o}'/>"
    for _ in range(260):
        s += f"<circle cx='{r.uniform(-250,790):.0f}' cy='{480+r.gauss(0,62):.0f}' r='{r.choice([1,1.5,2,3])}' fill='#fff' opacity='{r.uniform(.5,1):.2f}'/>"
    for _ in range(12):
        s += f"<ellipse cx='{r.uniform(-100,640):.0f}' cy='{480+r.gauss(0,20):.0f}' rx='{r.uniform(30,80):.0f}' ry='{r.uniform(6,14):.0f}' fill='#1A1238' opacity='0.45'/>"
    s += "</g>"
    for _ in range(90):
        s += f"<circle cx='{r.uniform(-60,600):.0f}' cy='{r.uniform(-60,800):.0f}' r='{r.choice([1,1.5,2.2])}' fill='#DDE6FF'/>"
    return s


DARKSKY = "".join(f"<rect x='{x}' y='{840-h}' width='{w}' height='{h+300}' fill='#05060F' stroke='#1A1C3A' stroke-width='3'/>" for x, w, h in ((-60, 110, 190), (50, 70, 290), (345, 80, 250), (425, 60, 350), (485, 120, 200))) + "<rect x='-100' y='812' width='760' height='400' fill='#05060F'/>"

NIGHTSKY = "<rect x='-200' y='-200' width='940' height='1400' fill='#1B2050'/><circle cx='420' cy='440' r='34' fill='#E8E4FF'/>"

TRAIN = (f"<rect x='-330' y='-150' width='470' height='150' rx='26' fill='#C9D2E8' {S} stroke-width='7'/><rect x='-330' y='-62' width='470' height='20' fill='#3D7BF0'/>"
         + "".join(f"<rect x='{x}' y='-126' width='62' height='48' rx='6' fill='#FFE9A8' {S} stroke-width='5'/>" for x in (-310, -225, -140, -55))
         + f"<rect x='40' y='-126' width='76' height='58' rx='10' fill='#BFE3FF' {S} stroke-width='5'/><circle cx='118' cy='-32' r='11' fill='#FFF3C4' {S} stroke-width='4'/>"
         + "".join(f"<circle cx='{x}' cy='4' r='17' fill='#2A2833' {S} stroke-width='5'/>" for x in (-270, -190, 0, 80)))
TUNNEL = (f"<rect x='-60' y='330' width='660' height='700' fill='#3B3550'/><path d='M-60 1000 L-60 560 Q270 300 600 560 L600 1000 Z' fill='#221E33' {S} stroke-width='8'/>"
          "<rect x='-60' y='800' width='660' height='16' fill='#7C7690'/>"
          + "".join(f"<rect x='{x}' y='816' width='34' height='16' fill='#5B4636'/>" for x in range(-40, 600, 62)))
PUMP = (f"<rect x='-62' y='-90' width='124' height='90' rx='12' fill='#5BBF6A' {S} stroke-width='6'/><circle cy='-45' r='30' fill='#2F6B3C' {S} stroke-width='5'/>"
        f"<path d='M50 -66 L96 -66 L96 -380' stroke='{INK}' stroke-width='34' fill='none'/><path d='M50 -66 L96 -66 L96 -380' stroke='#8FD3FF' stroke-width='22' fill='none'/>")
FAN = f"<path d='M0 -25 L8 -6 L25 0 L8 6 L0 25 L-8 6 L-25 0 L-8 -6 Z' fill='#C8FF4D' {S} stroke-width='3'/>"
SEA = "#2F7FE0"


def water(w=760, h=900, op=.78):
    return (f"<rect x='{-w/2}' y='0' width='{w}' height='{h}' fill='{SEA}' opacity='{op}'/><path d='M{-w/2} 0 "
            + " ".join(f"Q{-w/2+i*60+30} -14 {-w/2+(i+1)*60} 0" for i in range(int(w/60)+1)) + "' fill='none' stroke='#BFE9FF' stroke-width='6'/>")


FISH = f"<path d='M-26 0 Q0 -18 22 0 Q0 18 -26 0 Z M22 0 L36 -12 L36 12 Z' fill='#FFB547' {S} stroke-width='4'/><circle cx='-12' cy='-3' r='3' fill='{INK}'/>"
GOLD = ("".join(f"<rect x='{x}' y='{y}' width='66' height='26' rx='5' fill='#FFC83D' {S} stroke-width='5'/>" for x, y in ((-140, -26), (-70, -26), (0, -26), (70, -26), (-105, -52), (-35, -52), (35, -52), (-70, -78), (0, -78), (-35, -104)))
        + f"<path d='M-34 -190 L30 -190 Q28 -140 6 -132 L6 -116 L24 -104 L-28 -104 L-10 -116 L-10 -132 Q-32 -140 -34 -190 Z' fill='#FFD96B' {S} stroke-width='5' {J}/>")
TV = f"<rect x='-90' y='-120' width='180' height='110' rx='8' fill='#22202E' {S} stroke-width='6'/><rect x='-78' y='-108' width='156' height='86' fill='#4F9BFF'/><circle cx='30' cy='-70' r='16' fill='#FFD27A'/><path d='M-78 -22 L-30 -70 L10 -22 Z' fill='#5BBF6A'/><rect x='-30' y='-10' width='60' height='10' fill='#22202E'/>"


def leg(x, y, h, c, w=12):
    return f"<rect x='{x-w/2}' y='{y}' width='{w}' height='{h}' rx='5' fill='{c}' {S} stroke-width='4'/>"


DEER = ("".join(leg(x, -66, 66, "#A66A3C") for x in (-46, -28, 30, 48))
        + f"<path d='M-64 -76 Q-70 -118 -20 -116 L36 -114 Q56 -150 62 -172 L88 -168 Q92 -110 62 -74 Q0 -52 -64 -76 Z' fill='#C4834C' {S} stroke-width='5' {J}/>"
        f"<path d='M58 -170 Q60 -200 86 -198 Q120 -190 122 -176 Q112 -162 84 -162 Z' fill='#C4834C' {S} stroke-width='5' {J}/><circle cx='90' cy='-184' r='4' fill='{INK}'/><circle cx='119' cy='-177' r='5' fill='{INK}'/>"
        f"<path d='M72 -198 L64 -244 M68 -222 L46 -236 M66 -232 L80 -250 M84 -198 L96 -240 M92 -222 L112 -232' stroke='{INK}' stroke-width='11' {J}/><path d='M72 -198 L64 -244 M68 -222 L46 -236 M66 -232 L80 -250 M84 -198 L96 -240 M92 -222 L112 -232' stroke='#E8D2B0' stroke-width='5' {J}/>"
        f"<circle cx='-62' cy='-100' r='9' fill='#fff' {S} stroke-width='3'/>" + "".join(f"<circle cx='{x}' cy='{y}' r='4' fill='#fff'/>" for x, y in ((-36, -98), (-14, -104), (8, -96), (-24, -84))))


def canine(c, belly, wolf=False):
    return ("".join(leg(x, -44, 44, c, 11) for x in (-40, -25, 24, 39))
            + f"<path d='M-50 -62 Q-96 -66 -112 -28 Q-84 -22 -48 -46 Z' fill='{c}' {S} stroke-width='5' {J}/><path d='M-112 -28 Q-104 -42 -94 -44 L-90 -30 Z' fill='{belly}'/>"
            f"<path d='M-56 -50 Q-58 -84 -14 -82 L36 -84 L60 -96 L66 -58 Q40 -34 0 -38 Q-40 -34 -56 -50 Z' fill='{c}' {S} stroke-width='5' {J}/><path d='M18 -44 Q46 -46 58 -64 L44 -72 Z' fill='{belly}'/>"
            f"<path d='M40 -100 L44 -130 L60 -114 L74 -130 L80 -104 L112 -84 Q110 -72 84 -72 Q50 -70 40 -100 Z' fill='{c}' {S} stroke-width='5' {J}/><path d='M84 -84 L110 -84 Q108 -74 84 -74 Z' fill='{belly}'/>"
            f"<circle cx='74' cy='-96' r='4.5' fill='{'#FFD27A' if wolf else INK}'/><circle cx='111' cy='-83' r='5' fill='{INK}'/>")


FOX, WOLF = canine("#F0782E", "#FFF3E0"), canine("#7E8798", "#D5DBE6", True)
FERRIS = ("<path d='M0 0 L-90 250 M0 0 L90 250' stroke='#141218' stroke-width='20'/><path d='M0 0 L-90 250 M0 0 L90 250' stroke='#8A6A5A' stroke-width='11'/>")
WHEEL = (f"<circle r='165' fill='none' {S} stroke-width='18'/><circle r='165' fill='none' stroke='#9A7A68' stroke-width='9'/>"
         + "".join(f"<path d='M0 0 L{165*math.cos(a):.0f} {165*math.sin(a):.0f}' stroke='#9A7A68' stroke-width='5'/><rect x='{165*math.cos(a)-20:.0f}' y='{165*math.sin(a)-15:.0f}' width='40' height='34' rx='9' fill='#E8B93C' {S} stroke-width='5'/>" for a in [i*math.pi/5 for i in range(10)]))


def radio(on=True):
    return (f"<rect x='-150' y='-105' width='300' height='210' rx='18' fill='#5C6B58' {S} stroke-width='8'/><rect x='-128' y='-82' width='150' height='70' rx='8' fill='{'#FFD27A' if on else '#3A3A30'}' {S} stroke-width='5'/>"
            + "".join(f"<path d='M{x} -72 L{x} -56' stroke='{INK}' stroke-width='4'/>" for x in range(-114, 20, 16))
            + f"<circle cx='84' cy='-46' r='34' fill='#2A2833' {S} stroke-width='6'/><path d='M84 -46 L102 -68' stroke='#F4F1FF' stroke-width='6' stroke-linecap='round'/>"
            + "".join(f"<rect x='-126' y='{y}' width='150' height='9' rx='4' fill='#2A3328'/>" for y in (12, 30, 48, 66))
            + f"<circle cx='64' cy='44' r='16' fill='#C8FF4D' {S} stroke-width='5'/><circle cx='110' cy='44' r='16' fill='#FF6B6B' {S} stroke-width='5'/>"
            f"<path d='M120 -105 L150 -250' stroke='{INK}' stroke-width='12' stroke-linecap='round'/><path d='M120 -105 L150 -250' stroke='#C9D2E8' stroke-width='6' stroke-linecap='round'/><circle cx='150' cy='-252' r='8' fill='#FF6B6B' {S} stroke-width='4'/>")


NEEDLE = "<rect x='-3' y='-26' width='6' height='52' fill='#FF3B30'/>"
WAVE = "<path d='M-180 0 " + " ".join(f"L{-180+i*12} {(-1)**i*(8+50*abs(math.sin(i*.55))*math.exp(-((i-15)/11)**2)):.0f}" for i in range(1, 31)) + f"' stroke='#C8FF4D' stroke-width='8' fill='none' {J}/>"
NOISE = "<path d='M-180 0 " + " ".join(f"L{-180+i*9} {random.Random(i).uniform(-13,13):.0f}" for i in range(1, 41)) + f"' stroke='#A9A3C9' stroke-width='5' fill='none' {J}/>"
SOLAR = (f"<path d='M0 0 L0 -50' {S} stroke-width='14'/><path d='M-90 -30 L-50 -130 L100 -130 L60 -30 Z' fill='#2B4FA8' {S} stroke-width='7' {J}/>"
         "<path d='M-40 -30 L0 -130 M10 -30 L50 -130 M-76 -64 L74 -64 M-62 -98 L88 -98' stroke='#9FC4FF' stroke-width='4'/>")
ROOF = f"<rect x='-60' y='805' width='660' height='400' fill='#3A3550' {S} stroke-width='7'/><rect x='-60' y='780' width='660' height='32' fill='#554E72' {S} stroke-width='6'/>"
MIC = f"<rect x='-16' y='-28' width='32' height='50' rx='12' fill='#2A2833' {S} stroke-width='4'/><path d='M-8 -16 L8 -16 M-8 -6 L8 -6' stroke='#C9D2E8' stroke-width='4'/>"
TREE = (f"<path d='M-16 0 L-10 -170 Q-60 -200 -80 -240 M10 0 L10 -190 Q50 -210 76 -262' stroke='{INK}' stroke-width='34' fill='none'/><path d='M-16 0 L-10 -170 Q-60 -200 -80 -240 M10 0 L10 -190 Q50 -210 76 -262 M-3 0 L0 -260' stroke='#7A5238' stroke-width='23' fill='none'/>"
        + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' {S} stroke-width='6'/>" for x, y, r, c in ((-90, -270, 62, "#3E8A4C"), (80, -290, 66, "#3E8A4C"), (-10, -330, 82, "#5BBF6A"), (50, -240, 40, "#5BBF6A"))))
WEEDS = "".join(f"<path d='M{x} 818 q-8 -{h} -14 -{h+10} M{x} 818 q2 -{h} 2 -{h+18} M{x} 818 q8 -{h} 16 -{h+8}' stroke='#5BBF6A' stroke-width='6' fill='none' stroke-linecap='round'/>" for x, h in ((40, 26), (120, 40), (210, 22), (330, 36), (430, 28), (505, 42)))
SMOKE = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#8A879A' opacity='.75'/>" for x, y, r in ((0, 0, 22), (20, -34, 30), (-8, -74, 38)))
BUCKET = (f"<path d='M-46 -90 L46 -90 L34 0 L-34 0 Z' fill='#4F9BFF' {S} stroke-width='6' {J}/><path d='M-46 -90 Q0 -160 46 -90' fill='none' {S} stroke-width='6'/><circle cx='-14' cy='-54' r='6' fill='#fff'/><circle cx='14' cy='-54' r='6' fill='#fff'/><path d='M-14 -34 Q0 -22 14 -34' stroke='#fff' stroke-width='5' fill='none' stroke-linecap='round'/>")
TABLE = f"<rect x='250' y='690' width='250' height='18' rx='6' fill='#6B4A3A' {S} stroke-width='5'/><rect x='270' y='708' width='16' height='108' fill='#6B4A3A' {S} stroke-width='4'/><rect x='460' y='708' width='16' height='108' fill='#6B4A3A' {S} stroke-width='4'/>"
HALF = (globe("#4F9BFF", "#5BBF6A") + f"<path d='M0 {-R0} A{R0} {R0} 0 0 0 0 {R0} Z' fill='#070B26' opacity='0.78'/>")
SUN = "<circle r='95' fill='#FFD27A' opacity='.25'/><circle r='64' fill='#FFD27A'/>"

sc = []

# 1 hook: every city light on Earth goes out, one dot is left
objs = [O("g1", 270, 590, globe())]
for i, (x, y) in enumerate(CL):
    objs.append(O(f"l{i}", 270, 590, lights(i, x, y), keys=[{"at": round(.35 + i * .17, 2), "opacity": 0, "dur": .12}]))
objs.append(O("me1", 270 - 70, 590 - 70, DOT, scale=1.3, anim={"pulse": .3, "period": .7}))
sc.append({"bg": "void", "camera": "zoom_in", "cx": 262, "cy": 575, "zoom": 1.35, "fx": ["stars"], "objects": objs})
# 2 empty street
sc.append({"start": "Minute one", "bg": "city_day", "camera": "pull", "fx": [{"type": "clouds", "speed": .8, "opacity": .5, "h": 200}],
           "objects": [O("c2a", 95, 800, car("#9B7BF0", False), scale=.75), O("c2b", 430, 800, car("#F2C94C", False), scale=.75)],
           "actors": [A(x=230, y=826, scale=.62, face="sad", cycle="walk", keys=[{"at": "Minute one", "x": 300, "dur": 3.2, "cycle": "walk"}])]})
# 3 phones ringing
sc.append({"start": "just every phone", "bg": "warm_interior", "camera": "push", "fx": [{"type": "pulse", "x": 270, "y": 590, "r": 190, "period": .6, "color": "#FFD27A"}],
           "objects": [O("p1", 120, 620, PHONE, scale=.85, rot=-10, anim={"sway": 7, "period": .13}), O("p2", 420, 620, PHONE, scale=.85, rot=10, anim={"sway": 7, "period": .15}),
                       O("p3", 270, 570, PHONE, scale=1.25, anim={"sway": 6, "period": .11})]})
# 4 shout hello
sc.append({"start": "You shout hello", "bg": "sky", "camera": "zoom_in", "cx": 270, "cy": 576, "zoom": 1.25, "props": ROOF,
           "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 300, "period": .8, "color": "#ffffff"}, {"type": "clouds", "speed": 1, "opacity": .6}],
           "actors": [A(y=784, scale=1.05, pose="cheer", face="shocked", keys=[{"at": "Nobody answers", "pose": "shrug", "face": "sad", "dur": .2}])]})
# 5 highway from above
sc.append({"start": "Hour one", "bg": "void", "camera": "drift", "transition": "whip", "props": ROAD,
           "fx": [{"type": "dust", "n": 8}],
           "objects": [O("bu", 270, 0, BUSH, keys=[{"at": "Hour one-0.2", "y": 2700, "dur": 5.5, "ease": "linear"}]),
                       O("da", 270, 0, DASH, keys=[{"at": "Hour one-0.2", "y": 2700, "dur": 5.5, "ease": "linear"}]),
                       O("ct", 270, 640, CARTOP, scale=1.15, anim={"sway": 3, "period": 1.3}, keys=[{"at": "because who's", "x": 180, "dur": .6}, {"at": "because who's+0.8", "x": 350, "dur": .7}])]})
# 6 mansion + sports car
sc.append({"start": "By lunch", "bg": "dusk", "camera": "reveal", "cx": 180, "cy": 700, "zoom": 1.7, "fx": [{"type": "confetti", "n": 26}],
           "objects": [O("man", 270, 800, MANSION, scale=1.1), O("sp", 700, 826, car(), keys=[{"at": "a sports car", "x": 350, "dur": .5, "ease": "out"}])],
           "actors": [A(x=110, y=828, scale=.95, pose="cheer", face="happy")]})
# 7 supermarket
sc.append({"start": "and a whole supermarket", "bg": "cool_interior", "camera": "pan_right", "props": shelves(), "fx": [{"type": "speedlines", "dir": "left", "n": 8}],
           "objects": [O("tr", 190, 826, TROLLEY, keys=[{"at": "and a whole supermarket", "x": 440, "dur": 1.9, "ease": "linear"}])],
           "actors": [A(x=60, y=826, scale=1.1, face="happy", keys=[{"at": "and a whole supermarket", "x": 310, "dur": 1.9, "ease": "linear", "cycle": "run"}])]})
# 8 bulb dies
sc.append({"start": "But don't get used", "bg": "void", "camera": "push", "fx": [{"type": "dust", "n": 20}],
           "objects": [O("bu8", 270, 580, BULB, scale=1.25), O("bg8", 270, 580, BULB_G, scale=1.25, anim={"flicker": .6, "period": .5}, keys=[{"at": "need people", "opacity": .5, "dur": .1}, {"at": "and fuel", "opacity": 0, "dur": .15}])]})
# 9 blackout
bl = [(55, 105, 300, 1), (160, 95, 400, 2), (268, 110, 340, 3), (378, 100, 440, 4), (485, 105, 310, 5)]
ob = []
for i, (x, w, h, sd) in enumerate(bl):
    b, l = block(w, h, sd)
    ob += [O(f"b{i}", x, 820, b), O(f"w{i}", x, 820, l, keys=[{"at": f"cities start going dark+{i*.42:.2f}", "opacity": 0, "dur": .06}])]
sc.append({"start": "so by the first night", "bg": "night_city", "camera": "pan_left", "transition": "cut", "fx": [{"type": "stars", "n": 30}], "objects": ob})
# 10 look up
sc.append({"start": "Then you look up", "bg": "forest", "camera": "closeup", "focus": "hero", "zoom": 2.1, "fx": ["stars"],
           "actors": [A(y=818, scale=1.15, face="neutral", keys=[{"at": "look up", "face": "shocked", "rot": -6, "dur": .25}])]})
# 11 one in three people
ppl = [A(f"x{i}", "extra", 130 + i * 140, 815, 1.05, shirt=c, keys=([{"at": "can't see the Milky Way", "opacity": .25, "pose": "shrug", "face": "sad", "dur": .3}] if i == 1 else [{"at": "can't see the Milky Way", "pose": "point", "face": "happy", "dur": .3}])) for i, c in enumerate(("#E46F8E", "#F2C94C", "#5BBF6A"))]
sc.append({"start": "More than a third", "bg": "city_day", "camera": "push", "props": "<rect x='-100' y='-100' width='760' height='1200' fill='#3A2147' opacity='.78'/><ellipse cx='270' cy='830' rx='420' ry='330' fill='#FF9F43' opacity='.28'/><ellipse cx='270' cy='830' rx='320' ry='210' fill='#FFC46B' opacity='.35'/>",
           "fx": [{"type": "rays", "x": 270, "y": 840, "spin": 7, "opacity": .2, "color": "#FFD27A"}], "actors": ppl})
# 12 Milky Way
sc.append({"start": "Now it's right there", "bg": "void", "camera": "tilt_up", "from_y": 690, "to_y": 500, "zoom": 1.2, "transition": "flash", "props": milky() + DARKSKY,
           "fx": [{"type": "stars", "n": 60}], "actors": [A(x=230, y=816, scale=.6, pose="reach_up", face="happy", shadow=False)]})
# 13 subway pump
sc.append({"start": "Day three", "bg": "void", "camera": "pan_right", "props": TUNNEL, "fx": [{"type": "rain", "n": 14, "speed": .7, "color": "#8FD3FF"}],
           "objects": [O("t13", 330, 796, TRAIN, scale=.85), O("pu", 150, 830, PUMP, scale=1.0, front=True, anim={"sway": 1.5, "period": .15}), O("fa", 150, 785, FAN, front=True, anim={"spin": 400})]})
# 14 flooded tunnel
sc.append({"start": "No pumps", "bg": "underwater", "camera": "drift", "transition": "zoom", "fx": [{"type": "bubbles", "n": 30}],
           "objects": [O("t14", 320, 800, TRAIN, scale=1.0, rot=-4, anim={"bob": 5, "period": 2}), O("f1", 560, 560, FISH, scale=1.4, keys=[{"at": "No pumps", "x": 40, "dur": 3.4, "ease": "linear"}], anim={"bob": 7, "period": .8}),
                       O("f2", 640, 640, FISH, scale=1.1, keys=[{"at": "No pumps", "x": 120, "dur": 3.4, "ease": "linear"}], anim={"bob": 6, "period": .6})]})
# 15 everything and nobody
sc.append({"start": "Month one", "bg": "warm_interior", "camera": "pull", "fx": [{"type": "dust", "n": 24}],
           "objects": [O("go", 400, 812, GOLD, scale=.95), O("go2", 120, 812, GOLD, scale=.7), O("tv", 130, 610, TV, scale=.95, anim={"flicker": .15, "period": .4})],
           "actors": [A(x=262, y=815, scale=1.15, pose="sit", face="smug", keys=[{"at": "nobody to show it", "face": "sad", "pose": "slump", "dur": .4}])]})
# 16 Gary
sc.append({"start": "So you start saying", "bg": "day_park", "camera": "zoom_in", "cx": 300, "cy": 590, "zoom": 1.28, "fx": [{"type": "clouds", "speed": 1, "opacity": .5, "h": 150}],
           "objects": [O("ga", 365, 818, cone(), scale=1.15, keys=[{"at": "His name is Gary", "scale": 1.3, "dur": .2, "ease": "back"}]), O("nt", 365, 700, NAMETAG, scale=.01, opacity=0, front=True, keys=[{"at": "His name is Gary", "opacity": 1, "scale": 1.15, "y": 765, "dur": .25, "ease": "back"}])],
           "actors": [A(x=170, y=818, scale=1.15, pose="wave", face="happy", keys=[{"at": "good morning+0.3", "pose": "idle", "dur": .15}, {"at": "good morning+0.6", "pose": "wave", "dur": .15}])]})
# 17 car dies
sc.append({"start": "Year one", "bg": "desert", "camera": "static", "transition": "whip",
           "objects": [O("c17", -140, 825, car(), scale=1.25, keys=[{"at": "Year one", "x": 250, "dur": 1.3, "ease": "out"}, {"at": "coughs", "y": 815, "dur": .08}, {"at": "coughs+0.12", "y": 825, "dur": .08}, {"at": "coughs+0.3", "y": 817, "dur": .08}, {"at": "dies", "y": 828, "rot": 2, "dur": .1}]),
                       O("sm", 380, 760, SMOKE, opacity=0, front=True, scale=.5, anim={"sway": 8, "period": 1}, keys=[{"at": "coughs", "opacity": .9, "scale": 1, "dur": .3}, {"at": "dies", "y": 640, "scale": 1.7, "dur": 3}])],
           "fx": [{"type": "dust", "n": 26}]})
# 18 new neighbors
sc.append({"start": "But you've got", "bg": "city_day", "camera": "pan_left", "props": WEEDS, "fx": [{"type": "dust", "n": 10}],
           "objects": [O("de", 60, 822, DEER, scale=1.15, anim={"bob": 4, "period": .5}, keys=[{"at": "But you've got", "x": 300, "dur": 4.5, "ease": "linear"}]),
                       O("fo", -260, 828, FOX, scale=1.1, anim={"bob": 5, "period": .3}, keys=[{"at": "foxes in the mall-0.8", "x": 150, "dur": 1.6, "ease": "out"}])]})
# 19 Chernobyl
sc.append({"start": "and soon, wolves", "bg": "snow", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.2, "transition": "cut", "fx": [{"type": "snow", "n": 40}],
           "objects": [O("fs", 300, 570, FERRIS), O("wh", 300, 570, WHEEL, anim={"spin": 5}),
                       O("w1", -160, 818, WOLF, scale=1.25, front=True, anim={"bob": 5, "period": .4}, keys=[{"at": "and soon, wolves", "x": 340, "dur": 6.5, "ease": "linear"}]),
                       O("w2", -330, 826, WOLF, scale=1.05, front=True, anim={"bob": 5, "period": .35}, keys=[{"at": "and soon, wolves", "x": 150, "dur": 6.5, "ease": "linear"}])]})
# 20 wolf sniffs Gary
sc.append({"start": "Gary is not a fan", "bg": "dusk", "camera": "zoom_in", "cx": 300, "cy": 625, "zoom": 1.4, "fx": [{"type": "dust", "n": 10}],
           "objects": [O("ga2", 375, 818, cone(), scale=1.2, anim={"sway": 4, "period": .18}), O("nt2", 375, 768, NAMETAG), O("w3", 70, 820, WOLF, scale=1.45, keys=[{"at": "Gary is not a fan", "x": 165, "dur": .7}])]})
# 21 rooftop radio
sc.append({"start": "So you find a ham radio", "bg": "void", "camera": "reveal", "cx": 380, "cy": 690, "zoom": 2.0, "props": NIGHTSKY + DARKSKY + ROOF,
           "fx": ["stars", {"type": "pulse", "x": 436, "y": 560, "r": 130, "period": 1.1, "color": "#C8FF4D"}],
           "objects": [O("so", 95, 784, SOLAR, scale=.95), O("ra", 385, 724, radio(), scale=.55), O("mi", 0, 0, MIC, scale=.7, front=True, keys=[{"at": "So you find a ham radio", "attach": "hero.hand", "dur": .01}])],
           "actors": [A(x=245, y=784, scale=1.0, pose="hold", face="happy")]})
# 22 radio waves bounce
pts = [(40, 760), (160, 520), (270, 720), (385, 520), (500, 760)]
PATHW = "<path d='M" + " L".join(f"{x} {y}" for x, y in pts) + f"' fill='none' stroke='#C8FF4D' stroke-width='8' stroke-dasharray='16 14' opacity='.55' {J}/>"
LAYER = "<path d='M-60 560 Q270 440 600 560' fill='none' stroke='#9B7BF0' stroke-width='46' opacity='.45'/><path d='M-60 560 Q270 440 600 560' fill='none' stroke='#D9C8FF' stroke-width='5' opacity='.9'/>"
GROUND = f"<path d='M-60 800 Q270 690 600 800 L600 1300 L-60 1300 Z' fill='#1F4E8F' {S} stroke-width='7'/><path d='M120 745 Q270 700 400 742 Q330 790 200 790 Z' fill='#3E8A4C' {S} stroke-width='5'/>"
kk = [{"at": "At night, because", "x": 40, "y": 760, "dur": .01}]
for i, (x, y) in enumerate(pts[1:]):
    kk.append({"at": f"some radio waves+{i*.85:.2f}", "x": x, "y": y, "dur": .8, "ease": "linear"})
sc.append({"start": "At night, because", "bg": "space", "camera": "static", "props": LAYER + GROUND + PATHW, "fx": ["stars"],
           "objects": [O("sig", 40, 760, DOT, scale=1.6, front=True, anim={"pulse": .2, "period": .4}, keys=kk)]})
# 23 nothing
sc.append({"start": "Night after night", "bg": "forest", "camera": "push", "fx": [{"type": "rain", "n": 50}],
           "objects": [O("ra23", 365, 768, radio(), scale=.5), O("ga23", 105, 822, cone(), scale=.8)],
           "actors": [A(x=230, y=820, scale=1.1, pose="sit", face="bored", keys=[{"at": "nothing", "pose": "slump", "face": "sad", "dur": .4}])]})
# 24 year ten
sc.append({"start": "Year ten", "bg": "warm_interior", "camera": "tilt_down", "from_y": 480, "to_y": 620, "zoom": 1.2, "transition": "flash", "props": WEEDS, "fx": [{"type": "dust", "n": 30}],
           "objects": [O("te", 165, 818, TREE, scale=.86, anim={"sway": 1.5, "period": 3}), O("ga24", 395, 820, cone(True), scale=1.2), O("nt24", 395, 770, NAMETAG, rot=-7, scale=1.0)]})
# 25 press the button
sc.append({"start": "You press the button", "bg": "cool_interior", "camera": "closeup", "focus": "hero", "zoom": 1.7, "props": TABLE, "fx": [{"type": "dust", "n": 20}],
           "objects": [O("ra25", 385, 636, radio(), scale=.5), O("mi25", 0, 0, MIC, scale=.75, front=True, keys=[{"at": "You press the button", "attach": "hero.hand", "dur": .01}])],
           "actors": [A(x=215, y=815, scale=1.2, pose="hold", face="tired" if False else "focused")]})
# 26 static, crackle, voice
sc.append({"start": "Static", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 620, "zoom": 1.25, "fx": ["glitch", {"type": "pulse", "x": 270, "y": 640, "r": 230, "period": 1.4, "color": "#FFD27A"}],
           "objects": [O("ra26", 270, 660, radio(), scale=1.25, keys=[{"at": "crackles", "scale": 1.38, "dur": .12, "ease": "back"}]), O("nd", 130, 601, NEEDLE, front=True, scale=1.1, anim={"sway": 8, "period": .2}, keys=[{"at": "crackles", "x": 250, "dur": .12}]),
                       O("no", 270, 800, NOISE, front=True, anim={"flicker": .5, "period": .15}, keys=[{"at": "crackles", "opacity": 0, "dur": .05}]),
                       O("wv", 270, 800, WAVE, front=True, opacity=0, anim={"pulse": .12, "period": .25}, keys=[{"at": "crackles", "opacity": 1, "dur": .05}])]})
# 27 you hear it
sc.append({"start": "It's a voice", "bg": "void", "props": NIGHTSKY + DARKSKY, "camera": "closeup", "focus": "hero", "zoom": 2.3, "transition": "zoom", "fx": [{"type": "stars", "n": 30}],
           "actors": [A(y=815, scale=1.15, pose="stand", face="shocked")]})
# 28 someone else, their day, their bucket
sc.append({"start": "Someone else has been", "bg": "desert", "camera": "reveal", "cx": 210, "cy": 640, "zoom": 2.0, "fx": [{"type": "dust", "n": 20}, {"type": "pulse", "x": 410, "y": 600, "r": 120, "period": 1.1, "color": "#C8FF4D"}],
           "objects": [O("ra28", 365, 772, radio(), scale=.5), O("bk", 90, 826, BUCKET, scale=.95)],
           "actors": [A("mia", "mia", 215, 822, 1.15, pose="sit", face="sad")]})
# 29 your night is their day
sc.append({"start": "But they live", "bg": "space", "camera": "static", "transition": "whip", "fx": ["stars", {"type": "warp", "n": 10, "speed": .3}],
           "objects": [O("su", 560, 420, SUN, anim={"pulse": .08, "period": 1}), O("gh", 270, 600, HALF, anim={"bob": 5, "period": 2.4}),
                       O("d1", 145, 560, DOT, scale=1.7, front=True, anim={"pulse": .25, "period": .6}), O("d2", 395, 640, DOT.replace("#C8FF4D", "#FF6B6B"), scale=1.7, front=True, opacity=0, anim={"pulse": .25, "period": .6}, keys=[{"at": "other side", "opacity": 1, "dur": .15}])]})
# 30 this morning
sc.append({"start": "Until this morning", "bg": "dusk", "camera": "closeup", "focus": "mia", "zoom": 1.9, "fx": [{"type": "rays", "x": 270, "y": 700, "spin": 6, "opacity": .2}],
           "objects": [O("mi30", 0, 0, MIC, scale=.75, front=True, keys=[{"at": "Until this morning", "attach": "mia.hand", "dur": .01}])],
           "actors": [A("mia", "mia", 250, 818, 1.2, pose="hold", face="sad")]})
# 31 loop: dark Earth, a second dot lights up
sc.append({"start": "What if I'm", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.12, "transition": "cut", "fx": ["stars"],
           "objects": [O("g31", 270, 590, globe()), O("m31", 200, 520, DOT, scale=1.3, anim={"pulse": .3, "period": .7}),
                       O("n31", 385, 630, DOT.replace("#C8FF4D", "#FF8A5C"), scale=.1, opacity=0, anim={"pulse": .35, "period": .7}, keys=[{"at": "the last person on Earth#2", "opacity": 1, "scale": 2.0, "dur": .25, "ease": "back", "sfx": "chime"}])]})

T = lambda at, until, small, text, color, size, **k: dict(type="title", at=at, until=until, small=small, text=text, color=color, size=size, captions=k.pop("captions", True), **k)
ep.update({
    "music": [{"track": "music/unknown.mp3", "at": 0}, {"track": "music/lost-islands.mp3", "at": "So you start saying"}, {"track": "music/hidden-tears.mp3", "at": "Year ten"}],
    "music_db_below_voice": 20, "thumbnail": "end:person on Earth-0.5", "accent": "#C8FF4D", "show_ep": False,
    "highlights": {"Eight billion": "amber", "Gary": "amber", "Milky Way": "green", "wolves": "red", "going dark": "red", "stale": "amber", "crackles": "green", "other side": "green"},
    "hud": [
        T(0.0, "Eight billion", "WHAT IF YOU WERE", "THE LAST PERSON ON EARTH?", "#C8FF4D", 52, captions=False, top=130),
        T("Minute one", "just every phone", "", "MINUTE 1", "#FFD27A", 78),
        T("Hour one", "because who's", "", "HOUR 1", "#FFD27A", 78),
        T("so by the first night", "Then you look up", "", "NIGHT 1", "#8FD3FF", 78),
        T("Day three", "In New York", "", "DAY 3", "#FFD27A", 78),
        T("fifty million", "No pumps", "PUMPED OUT EVERY DAY", "50 MILLION L", "#8FD3FF", 60),
        T("Month one", "and nobody to show", "", "MONTH 1", "#FFD27A", 78),
        T("Year one", "Your sports car coughs+0.6", "", "YEAR 1", "#FFD27A", 78),
        T("When people left", "Gary is not", "THIS REALLY HAPPENED", "CHERNOBYL", "#FF6B6B", 64),
        T("Year ten", "Gary's lost", "", "YEAR 10", "#FFD27A", 88),
        T("your night was", "You kept missing", "YOUR NIGHT =", "THEIR DAY", "#C8FF4D", 74),
    ],
    "shakes": [{"at": "No pumps", "amp": 12, "dur": .5}, {"at": "crackles", "amp": 14, "dur": .5}],
    "flashes": [{"at": "crackles", "dur": .15, "color": "#C8FF4D"}],
    "scenes": sc,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(sc))
