import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FLOAT = {"shadow": False}


def eye(r=150):
    """A giant open eye; the iris is drawn separately so it can spin."""
    return (f"<path d='M{-r*1.6:.0f} 0 Q0 {-r*1.15:.0f} {r*1.6:.0f} 0 Q0 {r*1.15:.0f} {-r*1.6:.0f} 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='8'/>")


def iris(r=78):
    ticks = "".join(f"<rect x='-3' y='{-r+8}' width='6' height='14' rx='3' fill='#F4F1FF' transform='rotate({i*30})'/>" for i in range(12))
    return (f"<circle r='{r}' fill='#3E86F0' stroke='{INK}' stroke-width='6'/>" + ticks
            + f"<circle r='{r*0.42:.0f}' fill='{INK}'/>"
            + f"<rect x='-4' y='{-r*0.8:.0f}' width='8' height='{r*0.8:.0f}' rx='4' fill='#C8FF4D'/>"
            + f"<circle cx='{-r*0.3:.0f}' cy='{-r*0.35:.0f}' r='10' fill='#F4F1FF' opacity='.8'/>")


CLOSED_EYE = (f"<path d='M-240 0 Q0 110 240 0' fill='none' stroke='#F4F1FF' stroke-width='12' stroke-linecap='round'/>"
              + "".join(f"<path d='M{x} {y} l{dx} 34' stroke='#F4F1FF' stroke-width='9' stroke-linecap='round'/>"
                        for x, y, dx in [(-160, 48, -18), (-80, 72, -8), (0, 80, 0), (80, 72, 8), (160, 48, 18)]))


def film(w=520, col="#F4F1FF", op=1.0):
    holes = "".join(f"<rect x='{-w/2 + 14 + k*40:.0f}' y='-78' width='20' height='14' rx='3' fill='{INK}'/>"
                    f"<rect x='{-w/2 + 14 + k*40:.0f}' y='64' width='20' height='14' rx='3' fill='{INK}'/>" for k in range(int(w/40)))
    frames = "".join(f"<rect x='{-w/2 + 10 + k*130:.0f}' y='-56' width='118' height='112' rx='6' fill='#2A2440' stroke='{INK}' stroke-width='4'/>"
                     f"<circle cx='{-w/2 + 69 + k*130:.0f}' cy='-18' r='13' fill='{col}'/>"
                     f"<path d='M{-w/2 + 69 + k*130:.0f} -5 l0 34 M{-w/2 + 50 + k*130:.0f} 10 l38 0' stroke='{col}' stroke-width='7' stroke-linecap='round'/>"
                     for k in range(int(w/130)))
    return f"<g opacity='{op}'><rect x='{-w/2}' y='-90' width='{w}' height='180' fill='#4A4166' stroke='{INK}' stroke-width='6'/>{holes}{frames}</g>"


TABLE = (f"<rect x='250' y='600' width='240' height='18' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
         f"<rect x='270' y='618' width='14' height='190' fill='#6B4A3A' stroke='{INK}' stroke-width='3'/>"
         f"<rect x='456' y='618' width='14' height='190' fill='#6B4A3A' stroke='{INK}' stroke-width='3'/>")
GLASS = (f"<path d='M-18 -26 L18 -26 L13 24 Q0 30 -13 24 Z' fill='#BFE3FF' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M-14 -4 L14 -4 L12 22 Q0 27 -12 22 Z' fill='#5BA8FF'/>")
GHOST_GLASS = f"<g opacity='.35'>{GLASS}</g>"
BRAIN = (f"<path d='M-110 20 Q-140 -60 -70 -95 Q-30 -140 20 -110 Q80 -140 115 -80 Q160 -20 110 40 Q100 90 40 85 Q0 110 -40 85 Q-110 90 -110 20 Z' "
         f"fill='#FF9EC4' stroke='{INK}' stroke-width='7'/>"
         f"<path d='M-70 -40 Q-30 -70 0 -40 Q30 -10 60 -40 M-80 20 Q-40 0 -10 25 Q30 50 70 15 M5 -100 Q-10 -60 10 -40' "
         f"fill='none' stroke='#D45C8E' stroke-width='7' stroke-linecap='round'/>")
ARROW = (f"<rect x='0' y='-12' width='220' height='24' rx='12' fill='#C8FF4D' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M215 -36 L270 0 L215 36 Z' fill='#C8FF4D' stroke='{INK}' stroke-width='4'/>")


def clock(r=150):
    ticks = "".join(f"<rect x='-5' y='{-r+12}' width='10' height='24' rx='5' fill='{INK}' transform='rotate({i*30})'/>" for i in range(12))
    return f"<circle r='{r}' fill='#F4F1FF' stroke='{INK}' stroke-width='9'/>{ticks}<circle r='14' fill='{INK}'/>"


HAND = f"<rect x='-6' y='-125' width='12' height='130' rx='6' fill='#FF6B6B' stroke='{INK}' stroke-width='3'/>"
BUS = (f"<rect x='-150' y='-110' width='300' height='150' rx='22' fill='#FFB547' stroke='{INK}' stroke-width='7'/>"
       + "".join(f"<rect x='{-130 + k*68}' y='-90' width='54' height='50' rx='8' fill='#BFE3FF' stroke='{INK}' stroke-width='4'/>" for k in range(4))
       + f"<rect x='-150' y='-10' width='300' height='14' fill='#FF6B6B'/>"
       + f"<circle cx='-90' cy='40' r='30' fill='{INK}'/><circle cx='-90' cy='40' r='12' fill='#9AA3C4'/>"
       f"<circle cx='90' cy='40' r='30' fill='{INK}'/><circle cx='90' cy='40' r='12' fill='#9AA3C4'/>")
GHOST_BUS = f"<g opacity='.3'>{BUS}</g>"
LIGHT = (f"<rect x='40' y='470' width='14' height='340' fill='#3A3350' stroke='{INK}' stroke-width='3'/>"
         f"<rect x='14' y='380' width='66' height='160' rx='14' fill='#2A2440' stroke='{INK}' stroke-width='5'/>"
         f"<circle cx='47' cy='420' r='20' fill='#FF4D4D' stroke='{INK}' stroke-width='3'/>"
         f"<circle cx='47' cy='465' r='18' fill='#4A4166'/><circle cx='47' cy='508' r='18' fill='#4A4166'/>")
ROAD = (f"<rect x='-20' y='760' width='580' height='90' fill='#3A3350'/>"
        + "".join(f"<rect x='{x}' y='800' width='50' height='10' rx='4' fill='#F4F1FF'/>" for x in range(0, 560, 100))
        + f"<rect x='-20' y='740' width='580' height='22' fill='#9AA3C4' stroke='{INK}' stroke-width='4'/>")
BALL = (f"<circle r='22' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
        f"<path d='M0 -9 L9 -3 L6 8 L-6 8 L-9 -3 Z' fill='{INK}'/>")
GHOST_BALL = f"<g opacity='.35'>{BALL}</g>"
GOAL = (f"<path d='M60 560 L60 800 M480 560 L480 800 M60 560 L480 560' stroke='#F4F1FF' stroke-width='14' fill='none' stroke-linecap='round'/>"
        + "".join(f"<path d='M{x} 568 L{x} 800' stroke='#F4F1FF' stroke-width='2' opacity='.5'/>" for x in range(90, 480, 32))
        + "".join(f"<path d='M66 {y} L474 {y}' stroke='#F4F1FF' stroke-width='2' opacity='.5'/>" for y in range(590, 800, 32)))
CITY_SIL = "".join(f"<rect x='{x}' y='{y}' width='{w}' height='{900-y}' fill='#2A2440' stroke='{INK}' stroke-width='3'/>"
                   + "".join(f"<rect x='{x+10+j*18}' y='{y+20+i*30}' width='8' height='12' fill='#FFD27A' opacity='.8'/>"
                             for i in range(3) for j in range(max(1, (w-20)//18)))
                   for x, y, w in [(10, 640, 70), (90, 600, 60), (160, 660, 80), (250, 580, 50), (310, 630, 90), (410, 600, 70), (480, 650, 70)])


def building(w, h, col="#4A4166"):
    win = "".join(f"<rect x='{-w/2+10+j*20:.0f}' y='{-h+16+i*28}' width='10' height='14' fill='#FFD27A'/>"
                  for i in range(int((h-30)/28)) for j in range(int((w-14)/20)))
    return f"<rect x='{-w/2:.0f}' y='{-h}' width='{w}' height='{h}' fill='{col}' stroke='{INK}' stroke-width='5'/>{win}"


CRACK = f"<path d='M-20 800 L120 815 L170 790 L260 830 L330 800 L420 822 L560 805' stroke='{INK}' stroke-width='9' fill='none' stroke-linejoin='round'/>"
CHIP = lambda c: (f"<circle r='24' fill='{c}' stroke='{INK}' stroke-width='4'/><circle r='14' fill='none' stroke='#F4F1FF' stroke-width='4' stroke-dasharray='6 5'/>")
DISH = (f"<path d='M-60 -40 Q0 40 60 -40 Z' fill='#C9C4D8' stroke='{INK}' stroke-width='5'/>"
        f"<path d='M0 -8 L0 50 M-26 50 L26 50' stroke='{INK}' stroke-width='7'/><circle cx='0' cy='-30' r='7' fill='#FF6B6B'/>")
METEOR = (f"<path d='M10 -10 L90 -60' stroke='#FFB547' stroke-width='16' stroke-linecap='round' opacity='.7'/>"
          f"<circle r='26' fill='#7A5A4A' stroke='{INK}' stroke-width='5'/>")
WAVE = (f"<path d='M-50 30 Q-40 -40 10 -45 Q50 -45 45 -10 Q25 -25 15 0 Q30 20 50 30 Z' fill='#3E86F0' stroke='{INK}' stroke-width='5'/>")
BOLT = f"<path d='M8 -50 L-22 6 L0 6 L-10 50 L24 -10 L2 -10 Z' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>"
QMARK = f"<text x='0' y='22' text-anchor='middle' font-size='72' font-weight='900' fill='#FF6B6B' stroke='{INK}' stroke-width='3'>?</text>"
BED = (f"<rect x='60' y='690' width='420' height='70' rx='14' fill='#5B6BD6' stroke='{INK}' stroke-width='6'/>"
       f"<rect x='60' y='600' width='26' height='200' rx='8' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
       f"<rect x='454' y='650' width='26' height='150' rx='8' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
       f"<rect x='92' y='652' width='110' height='46' rx='22' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>")
BLANKET = f"<path d='M180 688 Q300 660 452 690 L452 760 L180 760 Z' fill='#8FA0FF' stroke='{INK}' stroke-width='6'/>"
ALARM = (f"<circle cx='-26' cy='-46' r='16' fill='#FFD27A' stroke='{INK}' stroke-width='4'/><circle cx='26' cy='-46' r='16' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>"
         f"<circle r='44' fill='#FF6B6B' stroke='{INK}' stroke-width='6'/><circle r='32' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>"
         f"<path d='M0 0 L0 -22 M0 0 L14 8' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
         f"<path d='M-30 38 L-38 54 M30 38 L38 54' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
NIGHTSTAND = f"<rect x='370' y='600' width='110' height='90' rx='8' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/>"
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


# ---------- EP 46 props ----------
FONT = "font-family='Chakra Petch' font-weight='700'"


def calendar(day="TUE", top="TUESDAY", w=200):
    h = w * 1.15
    rings = "".join(f"<rect x='{-w/2 + 30 + k*((w-60)/3):.0f}' y='{-h/2-18:.0f}' width='12' height='36' rx='6' fill='#9AA3C4' stroke='{INK}' stroke-width='3'/>" for k in range(4))
    return (f"<rect x='{-w/2}' y='{-h/2:.0f}' width='{w}' height='{h:.0f}' rx='14' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='{-w/2}' y='{-h/2:.0f}' width='{w}' height='{h*0.26:.0f}' rx='14' fill='#FF6B6B' stroke='{INK}' stroke-width='7'/>"
            f"<text x='0' y='{-h/2 + h*0.19:.0f}' text-anchor='middle' {FONT} font-size='{w*0.15:.0f}' fill='#F4F1FF'>{top}</text>"
            f"<text x='0' y='{h*0.28:.0f}' text-anchor='middle' {FONT} font-size='{w*0.42:.0f}' fill='{INK}'>{day}</text>" + rings)


REWIND = (f"<path d='M0 -50 L-70 0 L0 50 Z M70 -50 L0 0 L70 50 Z' fill='#C8FF4D' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
DOG = (f"<g stroke='{INK}' stroke-width='5'>"
       f"<ellipse cx='0' cy='0' rx='60' ry='32' fill='#D9A066'/>"
       f"<rect x='-48' y='14' width='14' height='40' rx='6' fill='#D9A066'/><rect x='30' y='14' width='14' height='40' rx='6' fill='#D9A066'/>"
       f"<circle cx='62' cy='-30' r='30' fill='#D9A066'/>"
       f"<ellipse cx='50' cy='-56' rx='12' ry='22' fill='#8A5A3A' transform='rotate(-20 50 -56)'/>"
       f"<circle cx='72' cy='-36' r='5' fill='{INK}' stroke='none'/><circle cx='90' cy='-24' r='7' fill='{INK}' stroke='none'/></g>")
TAIL = f"<path d='M0 0 Q-30 -30 -20 -60' stroke='{INK}' stroke-width='9' fill='none' stroke-linecap='round'/><path d='M0 0 Q-30 -30 -20 -60' stroke='#D9A066' stroke-width='5' fill='none' stroke-linecap='round'/>"
SPILL = f"<ellipse cx='0' cy='0' rx='70' ry='12' fill='#FFB547' opacity='.85'/>"
PIZZA = (f"<rect x='-55' y='-14' width='110' height='28' rx='4' fill='#E9C98A' stroke='{INK}' stroke-width='4'/>"
         f"<circle cx='0' cy='0' r='8' fill='#FF6B6B'/>")
PIZZAS = "".join(f"<g transform='translate(0 {-k*30})'>{PIZZA}</g>" for k in range(3))
PAINT = (f"<path d='M-30 -30 L30 -30 L24 34 L-24 34 Z' fill='#9AA3C4' stroke='{INK}' stroke-width='5'/>"
         f"<ellipse cx='0' cy='-30' rx='30' ry='9' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M-4 -36 Q-50 -90 -80 -60' stroke='#6BCB77' stroke-width='14' fill='none' stroke-linecap='round'/>")
BOARD = (f"<rect x='90' y='420' width='360' height='210' rx='10' fill='#2F4A3A' stroke='#6B4A3A' stroke-width='14'/>"
         f"<text x='270' y='500' text-anchor='middle' {FONT} font-size='60' fill='#F4F1FF'>¡HOLA!</text>"
         f"<text x='270' y='575' text-anchor='middle' {FONT} font-size='34' fill='#C8FF4D' opacity='.85'>gracias · mañana</text>")


def bubble(text, w=170, col="#F4F1FF", fs=40):
    return (f"<rect x='{-w/2}' y='-40' width='{w}' height='80' rx='26' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-20 38 L-34 70 L6 40 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<rect x='-22' y='30' width='34' height='14' fill='{col}'/>"
            f"<text x='0' y='14' text-anchor='middle' {FONT} font-size='{fs}' fill='{INK}'>{text}</text>")


BOOK = lambda c: (f"<rect x='-34' y='-24' width='68' height='48' rx='4' fill='{c}' stroke='{INK}' stroke-width='4'/>"
                  f"<path d='M0 -24 L0 24' stroke='{INK}' stroke-width='4'/>")
VIOLIN = (f"<g transform='rotate(-35)'><rect x='-4' y='-90' width='8' height='70' rx='3' fill='#3A2420' stroke='{INK}' stroke-width='3'/>"
          f"<path d='M0 -24 Q-26 -24 -22 0 Q-30 18 -20 34 Q0 46 20 34 Q30 18 22 0 Q26 -24 0 -24 Z' fill='#B5651D' stroke='{INK}' stroke-width='4'/></g>")
STAGE = (f"<rect x='-20' y='760' width='580' height='60' fill='#4A2E3A' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M270 140 L120 790 L420 790 Z' fill='#FFF3A8' opacity='.16'/>")
SEATS = "".join(f"<rect x='{x}' y='{850 + (x//60)%2*6}' width='44' height='30' rx='8' fill='#2A2440' stroke='{INK}' stroke-width='3'/>" for x in range(10, 540, 60))
NOTE = f"<path d='M0 0 L0 -40 L22 -34 L22 -8' stroke='#FFD27A' stroke-width='6' fill='none'/><circle cx='-6' cy='0' r='10' fill='#FFD27A'/><circle cx='16' cy='-6' r='9' fill='#FFD27A'/>"
TAXI = (f"<rect x='-80' y='-46' width='160' height='44' rx='12' fill='#FFD23F' stroke='{INK}' stroke-width='5'/>"
        f"<path d='M-46 -46 L-30 -78 L34 -78 L50 -46 Z' fill='#FFD23F' stroke='{INK}' stroke-width='5'/>"
        f"<rect x='-16' y='-96' width='34' height='16' rx='4' fill='#141218'/><text x='1' y='-84' text-anchor='middle' {FONT} font-size='12' fill='#FFD23F'>TAXI</text>"
        f"<rect x='-36' y='-72' width='28' height='22' rx='4' fill='#BFE3FF'/><rect x='4' y='-72' width='32' height='22' rx='4' fill='#BFE3FF'/>"
        f"<circle cx='-46' cy='0' r='18' fill='{INK}'/><circle cx='46' cy='0' r='18' fill='{INK}'/>")
STREETS = ("<g opacity='.5' stroke='#FFD27A' stroke-width='4' fill='none'>"
           + "".join(f"<path d='M-20 {y} L560 {y + (y % 70) - 30}'/>" for y in range(380, 760, 55))
           + "".join(f"<path d='M{x} 360 L{x + (x % 50) - 20} 780'/>" for x in range(20, 540, 62)) + "</g>")


def neurons(seed=0):
    pts = [(-170, -120), (-60, -170), (70, -130), (170, -60), (-140, 20), (-20, -30), (110, 40), (-90, 140), (40, 150), (170, 120)]
    links = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 2), (5, 6), (3, 6), (4, 7), (7, 8), (8, 6), (6, 9), (1, 5)]
    ln = "".join(f"<path d='M{pts[a][0]} {pts[a][1]} L{pts[b][0]} {pts[b][1]}' stroke='#C8FF4D' stroke-width='5' opacity='.8'/>" for a, b in links)
    nd = "".join(f"<circle cx='{x}' cy='{y}' r='{16 + (i % 3) * 4}' fill='#FF9EC4' stroke='{INK}' stroke-width='5'/>" for i, (x, y) in enumerate(pts))
    return ln + nd


GLOW_BACK = f"<ellipse cx='70' cy='10' rx='52' ry='40' fill='#C8FF4D' opacity='.75' stroke='{INK}' stroke-width='4'/>"
STOMACH = f"<path d='M-20 -40 Q30 -50 34 0 Q36 40 -10 44 Q-40 44 -30 20 Q-10 10 -24 -10 Q-34 -30 -20 -40 Z' fill='#FF9EC4' stroke='{INK}' stroke-width='5'/>"
SCISSORS_HAIR = f"<path d='M-40 0 Q-20 -40 0 -10 Q20 -44 40 0' stroke='#6BCB77' stroke-width='12' fill='none' stroke-linecap='round'/>"
EARTH = (f"<circle r='120' fill='#2F6FD6' stroke='{INK}' stroke-width='7'/>"
         f"<path d='M-70 -60 Q-30 -90 0 -60 Q20 -30 -20 -10 Q-60 0 -70 -60 Z M30 20 Q80 0 90 50 Q60 90 30 60 Z' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>")


def mia(x, y, scale, **kw):
    a = {"id": "mia", "char": "mia", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def clock_objs(pfx, y=560, r=150):
    return [{"id": f"{pfx}ck", "x": 270, "y": y, "svg": clock(r)},
            {"id": f"{pfx}h1", "x": 270, "y": y, "svg": HAND, "anim": {"spin": -540}},
            {"id": f"{pfx}h2", "x": 270, "y": y, "scale": 0.7, "svg": HAND.replace('#FF6B6B', '#5BA8FF'), "anim": {"spin": -45}},
            {"id": f"{pfx}r1", "x": 270, "y": y + r + 90, "scale": 0.8, "svg": REWIND, "anim": {"pulse": 0.08, "period": 0.6}}]


BEDROOM = BED + NIGHTSTAND


def bedroom(start, extra_keys=None, glass_fall_at=None, cam=None, hero_keys=None, face="sad", transition="cut", dog=True, **kw):
    objs = [{"id": "al" + start[:3], "x": 425, "y": 555, "svg": ALARM, "anim": {"sway": 14, "period": 0.18}}]
    if glass_fall_at:
        objs.append({"id": "gl" + start[:3], "x": 462, "y": 574, "front": True, "svg": GLASS,
                     "keys": [{"at": glass_fall_at, "x": 500, "y": 800, "rot": 140, "dur": 0.55, "ease": "in", "arc": 20, "sfx": "thud"}]})
        objs.append({"id": "sp" + start[:3], "x": 480, "y": 812, "svg": SPILL, "opacity": 0,
                     "keys": [{"at": glass_fall_at + "+0.55", "opacity": 1, "dur": 0.2}]})
    if dog:
        objs.append({"id": "dt" + start[:3], "x": 64, "y": 750, "svg": TAIL, "anim": {"sway": 25, "period": 0.3}})
        objs.append({"id": "dg" + start[:3], "x": 130, "y": 760, "svg": DOG, "anim": {"bob": 3, "period": 0.3}})
    sc = {"start": start, "bg": "warm_interior", "transition": transition,
          "fx": [{"type": "pulse", "x": 425, "y": 555, "r": 40, "period": 0.5, "color": "#FFD27A"}, {"type": "dust", "n": 14}],
          "props": BEDROOM, "front_props": BLANKET, "objects": objs,
          "actors": [hero(330, 682, 1.0, pose="idle", face=face, rot=-90, look=0.0, **FLOAT, keys=hero_keys or [])]}
    sc.update(cam or {"camera": "push"})
    sc.update(kw)
    return sc


scenes = [
    # 1. Open: a giant clock spinning backwards, the day rewinding.
    {"bg": "void", "transition": "none",
     "fx": [{"type": "warp", "x": 270, "y": 560, "n": 60, "speed": -1.0, "color": "#BFE3FF"}, {"type": "rays", "x": 270, "y": 560, "spin": -8, "opacity": 0.12}],
     "cam_start": {"zoom": 1.4, "cx": 270, "cy": 560},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 2.4, "ease": "out"}],
     "objects": clock_objs("a")},
    # 2. Same Tuesday: the calendar keeps tearing off... and springing back.
    {"start": "Same alarm", "bg": "earth_orbit", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "cal", "x": 270, "y": 540, "svg": calendar(), "anim": {"bob": 6, "period": 1.4}},
                 {"id": "pg1", "x": 270, "y": 540, "svg": calendar(), "front": True,
                  "keys": [{"at": "Same alarm+0.3", "x": 520, "y": 300, "rot": 40, "opacity": 0, "dur": 0.7, "ease": "in"},
                           {"at": "same Tuesday", "x": 270, "y": 540, "rot": 0, "opacity": 1, "dur": 0.35, "ease": "back"},
                           {"at": "only you remember", "x": 20, "y": 300, "rot": -40, "opacity": 0, "dur": 0.7, "ease": "in"},
                           {"at": "only you remember+0.9", "x": 270, "y": 540, "rot": 0, "opacity": 1, "dur": 0.35, "ease": "back"}]}]},
    # 3. One real fact about your brain: a brain and a question mark.
    {"start": "But one real fact", "bg": "space", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 560, "r": 120, "period": 1.2, "color": "#FF9EC4"}],
     "objects": [{"id": "br3", "x": 270, "y": 560, "svg": BRAIN, "anim": {"bob": 8, "pulse": 0.03, "period": 1.0}},
                 {"id": "q3", "x": 400, "y": 420, "scale": 1.4, "front": True, "svg": QMARK, "anim": {"sway": 14, "period": 0.8}}]},
    # 4. Day one: alarm, song, the dog and the juice.
    bedroom("Day one", glass_fall_at="your dog knocks", face="bored",
            hero_keys=[{"at": "Day one", "face": "bored", "dur": 0.2}, {"at": "the same glass", "face": "shocked", "dur": 0.15}],
            extra_fx=None),
    # 5. You think you imagined it: the juice glass falling forever through the sky.
    {"start": "You think you imagined", "bg": "sky", "camera": "tilt_down", "from_y": 420, "to_y": 640, "transition": "flash",
     "fx": [{"type": "speedlines", "dir": "right", "speed": 0.8}, "clouds", {"type": "glitch"}],
     "objects": [{"id": f"fg{i}", "x": 120 + i * 100, "y": 200 + (i % 2) * 140, "svg": GLASS if i == 2 else GHOST_GLASS,
                  "scale": 1.6 if i == 2 else 1.1, "front": i == 2, "anim": {"spin": 120 if i % 2 else -120, "drift": [0, 90]}} for i in range(5)]},
    # 6. Day two: pizzas and green paint in the city.
    {"start": "Day two", "bg": "city_day", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "confetti", "n": 40}],
     "objects": [{"id": "pz", "x": 140, "y": 700, "svg": PIZZAS, "anim": {"bob": 4, "period": 0.5}},
                 {"id": "pt", "x": 420, "y": 760, "svg": PAINT, "opacity": 0,
                  "keys": [{"at": "dye your hair", "opacity": 1, "dur": 0.2, "sfx": "pop"}]}],
     "actors": [hero(270, 815, 1.2, pose="cheer", face="happy", look=0.2,
                     keys=[{"at": "You eat three", "pose": "hold", "face": "happy", "dur": 0.2},
                           {"at": "skip school", "cycle": "run", "x": 330, "dur": 0.8},
                           {"at": "dye your hair", "cycle": None, "pose": "cheer", "face": "smug", "dur": 0.2}])]},
    # 7. You wake up: everything is back, the juice is already falling.
    bedroom("You fall asleep", glass_fall_at="the juice is already", face="neutral",
            cam={"camera": "reveal", "focus": "hero", "zoom": 2.2},
            hero_keys=[{"at": "wake up", "face": "shocked", "dur": 0.15}, {"at": "your stomach is empty", "face": "worried", "dur": 0.2}]),
    # 8. Nothing sticks... except what's inside your head.
    {"start": "Nothing you do sticks", "bg": "void", "camera": "closeup", "focus_y": 560, "zoom": 1.2, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.18, "color": "#FF9EC4"}, {"type": "dust", "n": 30, "color": "#9AA3C4"}],
     "objects": [{"id": "br8", "x": 270, "y": 560, "scale": 1.3, "svg": BRAIN, "anim": {"pulse": 0.05, "period": 0.7}}]
     + [{"id": f"x8{i}", "x": 270 + dx, "y": 560 + dy, "svg": s, "anim": {"drift": [dx * 0.6, dy * 0.6], "spin": 60}, "keys": [{"at": "except what's inside", "opacity": 0, "dur": 0.6}]}
        for i, (dx, dy, s) in enumerate([(-170, -170, PIZZA), (170, -150, STOMACH), (-180, 160, SCISSORS_HAIR), (180, 170, GLASS)])]},
    # 9. So you start learning: a classroom of one.
    {"start": "So you start learning", "bg": "cool_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 18}],
     "props": BOARD,
     "objects": [{"id": f"bk{i}", "x": 80 + i * 120, "y": 380 - (i % 2) * 40, "front": True, "svg": BOOK(c), "anim": {"bob": 10, "sway": 12, "period": 1 + i * 0.2}}
                 for i, c in enumerate(["#FF6B6B", "#5BA8FF", "#6BCB77", "#FFD27A"])],
     "actors": [hero(150, 810, 1.2, pose="point", face="focused", look=0.6,
                     keys=[{"at": "every loop gives you", "pose": "think", "dur": 0.3}])]},
    # 10. Day forty: fluent.
    {"start": "So by day forty", "bg": "city_day", "camera": "closeup", "focus": "hero", "zoom": 1.6, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 520, "r": 60, "period": 0.9, "color": "#C8FF4D"}],
     "objects": [{"id": "b10", "x": 360, "y": 470, "front": True, "svg": bubble("¡HOLA!", 200), "scale": 0.3,
                  "keys": [{"at": "you're fluent", "scale": 1.0, "dur": 0.35, "ease": "back", "sfx": "pop"}], "anim": {"bob": 5, "period": 0.8}}],
     "actors": [hero(230, 815, 1.3, pose="wave", face="happy", look=0.5)]},
    # 11. Day one hundred: you finish Mia's joke.
    {"start": "Day one hundred", "bg": "day_park", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}],
     "objects": [{"id": "b11", "x": 360, "y": 500, "front": True, "svg": bubble("SO A DOG...", 210, fs=30), "opacity": 0,
                  "keys": [{"at": "starts a joke", "opacity": 1, "dur": 0.2}]},
                 {"id": "b11b", "x": 170, "y": 500, "front": True, "svg": bubble("...WALKS IN!", 210, "#C8FF4D", fs=30), "opacity": 0,
                  "keys": [{"at": "you finish it", "opacity": 1, "dur": 0.2, "sfx": "pop"}]}],
     "actors": [hero(170, 815, 1.2, pose="idle", face="smug", look=0.5,
                     keys=[{"at": "you finish it", "pose": "point", "face": "smug", "dur": 0.15}]),
                mia(370, 815, 1.2, flip=True, pose="idle", face="happy",
                    keys=[{"at": "you finish it", "face": "shocked", "dur": 0.15}])]},
    # 12. She laughs... and tomorrow, she's never met you.
    {"start": "She laughs", "bg": "dusk", "camera": "closeup", "focus": "mia", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "dust", "n": 20, "color": "#FFD27A"}],
     "actors": [mia(300, 820, 1.3, flip=True, pose="cheer", face="happy",
                    keys=[{"at": "and tomorrow", "opacity": 0.15, "pose": "idle", "face": "neutral", "dur": 1.2, "ease": "inout"}])]},
    # 13. Day 625: a violin, a spotlight, an empty hall.
    {"start": "Day six hundred", "bg": "night_city", "camera": "tilt_down", "from_y": 360, "to_y": 600, "zoom": 1.3, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 140, "spin": 4, "opacity": 0.12, "color": "#FFF3A8"}],
     "props": STAGE, "front_props": SEATS,
     "objects": [{"id": "vl", "x": 0, "y": 0, "svg": VIOLIN, "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": -10}]}]
     + [{"id": f"n13{i}", "x": 330 + (i % 2) * 70, "y": 640 - i * 25, "front": True, "svg": NOTE, "anim": {"drift": [20, -40], "sway": 15, "period": 0.9 + i * 0.1}} for i in range(4)],
     "actors": [hero(250, 770, 1.2, pose="hold", face="focused", look=0.3, keys=[{"at": "That's about ten", "face": "happy", "dur": 0.3}])]},
    # 14. Like a legend... to a crowd that forgets you.
    {"start": "You play like a legend", "bg": "stadium", "camera": "pull", "transition": "flash",
     "fx": ["confetti", {"type": "rays", "x": 270, "y": 300, "spin": 6, "opacity": 0.14, "color": "#FFF3A8"}],
     "actors": [{"id": f"c{i}", "char": "extra", "x": 70 + i * 100, "y": 840, "scale": 0.75, "shirt": c, "pose": "cheer", "face": "happy",
                 "keys": [{"at": "like a legend", "lift": 25, "dur": 0.25, "ease": "out"}, {"at": "like a legend+0.3", "lift": 0, "dur": 0.25},
                          {"at": "forgets you by morning", "opacity": 0, "dur": 0.6}]}
                for i, c in enumerate(["#FF6B6B", "#6BCB77", "#FFD27A", "#5BA8FF", "#FF9EC4"])]},
    # 15. Day 3,000: you stop telling people. Alone in the forest.
    {"start": "Day three thousand", "bg": "forest", "camera": "drift", "transition": "cut",
     "fx": [{"type": "embers", "n": 22, "color": "#FFE27A", "speed": 0.5}],
     "actors": [hero(200, 820, 1.1, pose="sit", face="sad", look=0.4,
                     keys=[{"at": "nobody remembers you tried", "face": "bored", "dur": 0.4}])]},
    # 16. Day 10,000: calendar pages spiraling around one Tuesday.
    {"start": "Day ten thousand", "bg": "space", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.0, "transition": "zoom",
     "fx": ["stars", {"type": "warp", "x": 270, "y": 560, "n": 50, "speed": 0.8, "color": "#FFD27A"}],
     "objects": [{"id": "c16", "x": 270, "y": 560, "svg": calendar(), "anim": {"pulse": 0.04, "period": 1.0}}]
     + [{"id": f"p16{i}", "x": 270 + int(200 * __import__('math').cos(i * 0.785)), "y": 640 + int(190 * __import__('math').sin(i * 0.785)),
         "scale": 0.35, "svg": calendar(), "anim": {"spin": 50 if i % 2 else -50, "bob": 10, "period": 1 + i * 0.1}} for i in range(8)]},
    # 17. Mia meets you for the ten thousandth first time.
    {"start": "and Mia is meeting you", "bg": "day_park", "camera": "push", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.5}],
     "objects": [{"id": "b17", "x": 380, "y": 470, "front": True, "svg": bubble("HI! I'M MIA", 220, fs=30), "anim": {"bob": 5, "period": 0.8}}],
     "actors": [hero(170, 815, 1.2, pose="tired", face="bored", look=0.5),
                mia(380, 815, 1.2, flip=True, pose="wave", face="happy")]},
    # 18. So how do you remember any of it?
    {"start": "So how do you remember", "bg": "future_city", "camera": "tilt_up", "from_y": 700, "to_y": 450, "transition": "flash",
     "fx": [{"type": "pulse", "x": 270, "y": 420, "r": 70, "period": 0.9, "color": "#FF6B6B"}],
     "objects": [{"id": "q18", "x": 270, "y": 420, "scale": 2.6, "front": True, "svg": QMARK, "anim": {"sway": 10, "pulse": 0.06, "period": 0.8}}],
     "actors": [hero(270, 815, 0.8, pose="think", face="worried", look=0.0)]},
    # 19. Memories are physical: a constellation of brain cells linking up.
    {"start": "Because memories aren't magic", "bg": "space", "camera": "zoom_in", "zoom": 1.3, "cx": 270, "cy": 560, "transition": "cut",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 560, "r": 60, "period": 0.7, "color": "#C8FF4D"}],
     "objects": [{"id": "nn", "x": 270, "y": 560, "scale": 1.2, "svg": neurons(), "anim": {"spin": 6, "pulse": 0.03, "period": 0.9}}]},
    # 20. London taxi drivers: a taxi across a glowing street map.
    {"start": "London taxi drivers", "bg": "night_city", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "speed": 1.2}],
     "props": STREETS,
     "objects": [{"id": "tx", "x": 640, "y": 790, "front": True, "svg": TAXI, "anim": {"bob": 3, "period": 0.25},
                  "keys": [{"at": "London taxi drivers", "x": 270, "dur": 1.4, "ease": "out", "sfx": "whoosh"}]}]},
    # 21. A bigger memory area at the back of the brain.
    {"start": "actually grow a bigger", "bg": "lab", "camera": "closeup", "focus_y": 560, "zoom": 1.25, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 340, "y": 570, "r": 60, "period": 0.8, "color": "#C8FF4D"}],
     "objects": [{"id": "br21", "x": 270, "y": 560, "scale": 1.4, "svg": BRAIN},
                 {"id": "gb21", "x": 270, "y": 560, "scale": 0.6, "front": True, "svg": GLOW_BACK, "opacity": 0.4,
                  "keys": [{"at": "a bigger memory area", "scale": 1.4, "opacity": 1, "dur": 1.2, "ease": "out"}], "anim": {"pulse": 0.05, "period": 0.6}}]},
    # 22. The loop resets your hair, your stomach and the whole planet.
    {"start": "So for you to remember", "bg": "earth_orbit", "camera": "pull", "transition": "cut",
     "fx": ["stars", {"type": "rays", "x": 270, "y": 520, "spin": -14, "opacity": 0.12}],
     "objects": [{"id": "e22", "x": 270, "y": 560, "svg": EARTH, "anim": {"spin": -90}},
                 {"id": "r22", "x": 270, "y": 320, "scale": 0.7, "svg": REWIND, "anim": {"pulse": 0.1, "period": 0.5}},
                 {"id": "h22", "x": 100, "y": 720, "svg": SCISSORS_HAIR, "anim": {"spin": -120}, "opacity": 0, "keys": [{"at": "your hair#3", "opacity": 1, "dur": 0.2}]},
                 {"id": "s22", "x": 440, "y": 720, "svg": STOMACH, "anim": {"spin": -120}, "opacity": 0, "keys": [{"at": "your stomach#2", "opacity": 1, "dur": 0.2}]},
                 {"id": "b22", "x": 270, "y": 560, "scale": 0.5, "front": True, "svg": BRAIN, "opacity": 0,
                  "keys": [{"at": "and skip one thing", "opacity": 1, "scale": 0.9, "dur": 0.4, "ease": "back", "stop_anim": True}]}]},
    # 23. If, just once, it didn't skip it: the brain flickers out.
    {"start": "Which means that if", "bg": "forest", "camera": "push", "transition": "flash",
     "fx": [{"type": "glitch"}, {"type": "dust", "n": 30, "color": "#9AA3C4"}],
     "objects": [{"id": "br23", "x": 270, "y": 540, "svg": BRAIN, "anim": {"flicker": 0.6, "bob": 6, "period": 0.9},
                  "keys": [{"at": "you'd wake up with nothing", "opacity": 0, "scale": 0.6, "dur": 0.6, "stop_anim": True}]}]},
    # 24. No Spanish, no violin, not one of Mia's jokes: all blowing away.
    {"start": "No Spanish", "bg": "sky", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "right", "speed": 1.4}, "clouds"],
     "objects": [{"id": "o24a", "x": 140, "y": 450, "svg": bubble("¡HOLA!", 190), "keys": [{"at": "No Spanish+0.3", "x": 600, "y": 300, "rot": 40, "opacity": 0, "dur": 1.0, "ease": "in"}]},
                 {"id": "o24b", "x": 300, "y": 600, "scale": 1.8, "svg": VIOLIN, "keys": [{"at": "no violin", "x": 640, "y": 450, "rot": 90, "opacity": 0, "dur": 1.0, "ease": "in"}]},
                 {"id": "o24c", "x": 200, "y": 740, "svg": bubble("...WALKS IN!", 210, "#C8FF4D", fs=30), "keys": [{"at": "Mia's jokes", "x": 640, "y": 600, "rot": 30, "opacity": 0, "dur": 1.0, "ease": "in"}]}]},
    # 25. Every morning brand new: you wake up happy, the juice falls again.
    bedroom("Every morning would feel", glass_fall_at="you'd never suspect", face="happy",
            cam={"camera": "drift"},
            hero_keys=[{"at": "brand new", "face": "happy", "dur": 0.3}]),
    # 26. You can't know this is your first Tuesday.
    {"start": "So you can't actually know", "bg": "earth_orbit", "camera": "closeup", "focus_y": 540, "zoom": 1.5, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 540, "r": 110, "period": 1.0, "color": "#FF6B6B"}],
     "objects": [{"id": "c26", "x": 270, "y": 540, "svg": calendar(), "anim": {"sway": 4, "period": 1.0}},
                 {"id": "n26", "x": 270, "y": 700, "svg": f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='46' fill='#FF6B6B'>LOOP #???</text>", "anim": {"flicker": 0.4}}]},
    # 27. Loop: the clock spinning backwards again.
    {"start": "Same alarm#2", "bg": "void", "camera": "push", "transition": "flash",
     "fx": [{"type": "warp", "x": 270, "y": 560, "n": 60, "speed": -1.0, "color": "#BFE3FF"}, {"type": "rays", "x": 270, "y": 560, "spin": -8, "opacity": 0.12}],
     "objects": clock_objs("z")},
]
for s in scenes:
    s.pop("extra_fx", None)

hud = [
    {"type": "title", "at": 0.05, "until": "Same alarm", "small": "WHAT IF YOU RELIVED", "text": "THE SAME DAY FOREVER?", "color": "#C8FF4D", "size": 58, "top": 150},
    {"type": "marker", "at": "Day one", "until": "You think you imagined", "label": "DAY", "text": "1", "sub": "SAME ALARM · SAME SONG"},
    {"type": "marker", "at": "Day two", "until": "You fall asleep", "label": "DAY", "text": "2", "sub": "NO CONSEQUENCES"},
    mtitle("roughly six hundred hours", "So by day forty", "600 HOURS", small="TO LEARN SPANISH", color="#FFD27A", size=86),
    {"type": "marker", "at": "So by day forty", "until": "Day one hundred", "label": "DAY", "text": "40", "sub": "FLUENT IN SPANISH"},
    {"type": "marker", "at": "Day one hundred", "until": "She laughs", "label": "DAY", "text": "100"},
    {"type": "marker", "at": "Day six hundred", "until": "You play like a legend", "label": "DAY", "text": "625", "sub": "10,000 HOURS OF PRACTICE"},
    {"type": "marker", "at": "Day three thousand", "until": "Day ten thousand", "label": "DAY", "text": "3,000"},
    {"type": "marker", "at": "Day ten thousand", "until": "and Mia is meeting you", "label": "DAY", "text": "10,000", "sub": "27 YEARS IN ONE TUESDAY", "color": "#FFD27A"},
    mtitle("They're physical", "London taxi drivers", "PHYSICAL.", small="MEMORIES ARE", color="#C8FF4D", size=96),
    mtitle("twenty five thousand streets", "actually grow a bigger", "25,000 STREETS", small="LONDON TAXI DRIVERS", color="#FFD27A", size=72),
    mtitle("and skip one thing", "Which means that if", "EXCEPT YOUR BRAIN", color="#FF9EC4", size=64),
    mtitle("you'd wake up with nothing", "No Spanish", "NOTHING.", color="#FF6B6B", size=104, captions=False, sfx="boom"),
]

ep.update({
    "ep": 46,
    "voiceover": "voiceover.wav",
    "accent": "#C8FF4D",
    "show_ep": False,
    "thumbnail": "Day ten thousand+0.8",
    "highlights": {"same day forever": "green", "six hundred hours": "amber", "ten thousand hours": "amber",
                   "twenty seven years": "green", "physical": "green", "twenty five thousand streets": "amber", "nothing": "amber"},
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/a-memory-away.mp3", "at": "She laughs"},
              {"track": "music/unknown.mp3", "at": "So how do you remember"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "until it happens again", "amp": 10, "dur": 0.4},
               {"at": "you'd wake up with nothing", "amp": 16, "dur": 0.6}],
    "flashes": [{"at": "Day ten thousand", "dur": 0.12, "color": "#fff"}],
    "sfx": [{"name": "crowd", "at": "like a legend", "gain": 0.6},
            {"name": "glitch", "at": "Which means that if", "gain": 0.6}],
    "scenes": scenes,
})
for h in ep["hud"]:
    if h.get("until") is None:
        h.pop("until", None)
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
