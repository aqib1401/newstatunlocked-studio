import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
S = f"stroke='{INK}'"
GOLD, LIME, RED, CYAN, LAVA, PAPER = "#FFD27A", "#C8FF4D", "#FF6B6B", "#5BE7FF", "#FF8A3D", "#F3E3C0"


def O(id, x, y, svg, **kw):
    d = {"id": id, "x": x, "y": y, "svg": svg}
    d.update(kw)
    return d


def hero(x, y, scale=1.0, **kw):
    d = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


def sleeper(x, y, scale=1.0, **kw):
    # lying flat, head to the left
    return hero(x, y, scale, rot=-90, shadow=False, face="bored", **kw)


def extra(id, x, y, shirt, scale=0.9, **kw):
    d = {"id": id, "char": "extra", "shirt": shirt, "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


def ttl(at, until, text, small=None, color=GOLD, size=70, top=170, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def marker(at, until, text, label=None, sub=None, color=GOLD, size=96):
    d = {"type": "marker", "at": at, "until": until, "text": text, "color": color, "size": size}
    if label:
        d["label"] = label
    if sub:
        d["sub"] = sub
    return d


# ---------- props ----------
def clock(r=150):
    ticks = "".join(f"<rect x='-4' y='{-r+10}' width='8' height='{24 if a % 36 == 0 else 12}' fill='{INK}' transform='rotate({a})'/>" for a in range(0, 360, 12))
    return (f"<circle r='{r+18}' fill='{GOLD}' opacity='0.18'/><circle r='{r}' fill='#F4F1FF' {S} stroke-width='10'/>" + ticks +
            f"<text x='0' y='{-r+68}' text-anchor='middle' {FONT} font-size='30' fill='{INK}'>100</text>"
            f"<text x='0' y='{r-46}' text-anchor='middle' {FONT} font-size='22' fill='{INK}'>YEARS</text>")


HAND_H = f"<rect x='-7' y='-80' width='14' height='88' rx='7' fill='{INK}'/>"
HAND_M = f"<rect x='-4' y='-120' width='8' height='128' rx='4' fill='{RED}'/>"
HUB = f"<circle r='12' fill='{INK}'/>"
RING = f"<circle r='190' fill='none' stroke='{GOLD}' stroke-width='6' stroke-dasharray='10 14' opacity='0.8'/>"
ZZZ = f"<text x='0' y='0' {FONT} font-size='40' fill='{CYAN}'>Z</text><text x='26' y='-30' {FONT} font-size='30' fill='{CYAN}' opacity='.8'>z</text><text x='46' y='-56' {FONT} font-size='22' fill='{CYAN}' opacity='.6'>z</text>"


def clock_set(p, x, y, k=1.0, spin_m=720, spin_h=60):
    return [O(p + "r", x, y, RING, scale=k, anim={"spin": 25}),
            O(p + "f", x, y, clock(), scale=k),
            O(p + "h", x, y, HAND_H, scale=k, anim={"spin": spin_h}),
            O(p + "m", x, y, HAND_M, scale=k, anim={"spin": spin_m}),
            O(p + "c", x, y, HUB, scale=k)]


def cottage(x, y, k=1.0, wall="#E8D2A6", roof="#8E5A3A", lit=True):
    win = GOLD if lit else "#3A3448"
    return (f"<g transform='translate({x} {y}) scale({k})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
            f"<rect x='-60' y='-80' width='120' height='80' fill='{wall}'/>"
            f"<path d='M-74 -76 L0 -140 L74 -76 Z' fill='{roof}'/>"
            f"<rect x='-14' y='-44' width='28' height='44' fill='#6B4A3A'/>"
            f"<rect x='-48' y='-62' width='22' height='20' fill='{win}'/><rect x='26' y='-62' width='22' height='20' fill='{win}'/></g>")


BED = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><rect x='-110' y='-30' width='220' height='36' rx='8' fill='#B5835A'/>"
       f"<rect x='-104' y='-46' width='208' height='22' rx='10' fill='#F4F1FF'/><rect x='-118' y='-80' width='16' height='90' rx='6' fill='#8E5A3A'/></g>")
CANDLE = (f"<rect x='-7' y='-40' width='14' height='40' rx='3' fill='#F4F1FF' {S} stroke-width='3'/>"
          f"<path d='M0 -62 Q9 -50 0 -42 Q-9 -50 0 -62 Z' fill='{GOLD}'/><circle cy='-52' r='16' fill='{GOLD}' opacity='0.25'/>")
CHURCH_WIN = "".join(f"<g transform='translate({x} 470)'><path d='M-40 120 L-40 0 Q0 -60 40 0 L40 120 Z' fill='#5A4A8A' {S} stroke-width='6'/>"
                     f"<path d='M0 -36 L0 120 M-40 50 L40 50' {S} stroke-width='4'/><path d='M-40 120 L-40 0 Q0 -60 40 0 L40 120 Z' fill='{GOLD}' opacity='0.25'/></g>"
                     for x in (110, 270, 430))
ALTAR = f"<rect x='150' y='720' width='240' height='70' rx='6' fill='#8E6A4A' {S} stroke-width='6'/><rect x='140' y='706' width='260' height='18' rx='4' fill='#F4F1FF' {S} stroke-width='5'/>"
BREAD = (f"<ellipse rx='46' ry='26' fill='#D9A050' {S} stroke-width='5'/><path d='M-24 -10 Q-18 -22 -12 -10 M0 -14 Q6 -26 12 -14 M20 -8 Q26 -20 32 -8' {S} stroke-width='4' fill='none'/>")
STALL = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><rect x='300' y='660' width='200' height='120' fill='#8E6A4A'/>"
         f"<path d='M290 660 L510 660 L490 610 L310 610 Z' fill='{RED}'/><path d='M346 610 L340 660 M400 610 L400 660 M454 610 L460 660' stroke='#F4F1FF' stroke-width='10'/></g>")
BUBBLE = (f"<path d='M-110 -50 Q-110 -80 -80 -80 L80 -80 Q110 -80 110 -50 L110 10 Q110 40 80 40 L-30 40 L-60 70 L-50 40 L-80 40 Q-110 40 -110 10 Z' fill='#F4F1FF' {S} stroke-width='5'/>"
          f"<text x='0' y='-10' text-anchor='middle' font-family='serif' font-size='34' fill='{INK}'>Wes hāl!</text>")
QMARK = f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='70' fill='{RED}'>?</text>"
PARCHMENT = (f"<path d='M-190 -230 L190 -230 Q210 -230 205 -200 L195 220 Q190 240 170 240 L-170 240 Q-195 240 -195 215 L-205 -200 Q-210 -230 -190 -230 Z' fill='{PAPER}' {S} stroke-width='7'/>"
             f"<path d='M-150 -180 L150 -180 M-150 -150 L90 -150 M-150 170 L150 170 M-150 200 L60 200' stroke='#B59A70' stroke-width='6'/>"
             # vase-shaped cannon on a table, drawn in ink
             f"<g transform='translate(-40 40) rotate(-12)' stroke='#4A3A2A' stroke-width='6' fill='#C9A26B' stroke-linejoin='round'>"
             f"<path d='M-80 -40 Q-130 -40 -130 0 Q-130 40 -80 40 Q-40 40 -20 14 L60 10 L60 -10 L-20 -14 Q-40 -40 -80 -40 Z'/></g>"
             f"<rect x='-180' y='100' width='170' height='14' fill='#8E6A4A' stroke='#4A3A2A' stroke-width='5'/>"
             f"<path d='M-150 114 L-150 160 M-40 114 L-40 160' stroke='#4A3A2A' stroke-width='6'/>")
BOLT = (f"<path d='M-60 0 L40 0' stroke='#4A3A2A' stroke-width='9' stroke-linecap='round'/>"
        f"<path d='M40 -16 L70 0 L40 16 Z' fill='#5A5870' {S} stroke-width='4'/><path d='M-60 0 L-80 -16 M-60 0 L-80 16' stroke='{RED}' stroke-width='7'/>")
CASTLE_WALL = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round' fill='#8E8AA0'>"
               f"<rect x='200' y='520' width='340' height='300'/><rect x='300' y='420' width='110' height='400'/>"
               + "".join(f"<rect x='{200 + i*40}' y='496' width='24' height='28'/>" for i in range(9))
               + f"<path d='M330 820 L330 740 Q355 700 380 740 L380 820 Z' fill='#2A2633'/></g>")
HOLE = (f"<path d='M-60 -40 L-20 -70 L30 -50 L70 -10 L50 40 L0 60 L-50 40 L-70 0 Z' fill='#2A2633' {S} stroke-width='6'/>")
RUBBLE = "".join(f"<rect x='{x}' y='{y}' width='{w}' height='{w}' rx='4' fill='#8E8AA0' {S} stroke-width='4' transform='rotate({r} {x} {y})'/>"
                 for x, y, w, r in [(-50, -30, 26, 10), (10, -60, 20, 30), (40, -10, 30, -20), (-20, 20, 22, 45), (60, 30, 18, 15), (-70, 30, 16, -30)])
CANNONBALL = f"<circle r='16' fill='#2A2633' {S} stroke-width='4'/><path d='M16 0 L80 -10' stroke='#F4F1FF' stroke-width='6' opacity='0.5' stroke-linecap='round'/>"
GLOBE = (f"<circle r='150' fill='#2F6FD6' {S} stroke-width='7'/>"
         f"<path d='M-110 -70 Q-60 -110 -20 -80 Q0 -40 -50 -10 Q-100 0 -110 -70 Z M30 0 Q90 -20 110 40 Q80 100 30 70 Z M-60 60 Q-30 50 -20 90 Q-50 120 -70 90 Z' fill='#6BCB77' {S} stroke-width='4'/>")
SHIP = (f"<g stroke='{INK}' stroke-width='4' stroke-linejoin='round'><path d='M-36 0 L36 0 L26 18 L-26 18 Z' fill='#8E5A3A'/>"
        f"<path d='M0 0 L0 -56' /><path d='M2 -54 L30 -20 L2 -16 Z M-2 -50 L-26 -18 L-2 -14 Z' fill='#F4F1FF'/></g>")
ORBIT_SHIP = f"<g transform='translate(0 -178)'>{SHIP}</g>"
SCOPE_RING = f"<circle cx='270' cy='540' r='330' fill='none' stroke='{INK}' stroke-width='300'/><circle cx='270' cy='540' r='182' fill='none' stroke='#5A5870' stroke-width='10'/>"
JUPITER = (f"<circle r='80' fill='#D9A86B' {S} stroke-width='6'/>"
           f"<path d='M-78 -24 Q0 -36 78 -24 M-80 6 Q0 -4 80 6 M-72 34 Q0 26 72 34' stroke='#A86E3E' stroke-width='10' fill='none'/>"
           f"<ellipse cx='30' cy='22' rx='16' ry='9' fill='#C9503A'/>")


def moon_orbit(r, size, phase):
    return f"<g transform='rotate({phase})'><circle cx='{r}' cy='0' r='{size}' fill='#F4F1FF' {S} stroke-width='3'/></g>"


TENT = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
        f"<path d='M20 800 L270 470 L520 800 Z' fill='{RED}'/><path d='M120 800 L270 470 L200 800 Z M340 800 L270 470 L420 800 Z' fill='#F4F1FF'/>"
        f"<path d='M270 470 L270 420' /><path d='M270 420 L310 432 L270 444 Z' fill='{GOLD}'/></g>"
        f"<rect x='150' y='520' width='240' height='44' rx='8' fill='{GOLD}' {S} stroke-width='5'/>"
        f"<text x='270' y='552' text-anchor='middle' {FONT} font-size='26' fill='{INK}'>THE SLEEPER</text>")
TABLE = f"<rect x='150' y='700' width='240' height='22' rx='6' fill='#6B4A3A' {S} stroke-width='5'/><path d='M175 722 L175 800 M365 722 L365 800' {S} stroke-width='8'/>"
COIN = f"<circle r='12' fill='{GOLD}' {S} stroke-width='3'/>"
LOCO = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
        f"<rect x='-120' y='-70' width='160' height='70' rx='10' fill='#2F4A3A'/><rect x='40' y='-110' width='70' height='110' rx='6' fill='#3A5A4A'/>"
        f"<rect x='-100' y='-130' width='30' height='60' fill='#2A2633'/><rect x='54' y='-96' width='40' height='30' fill='{GOLD}'/>"
        f"<circle cx='-80' cy='10' r='26' fill='#5A5870'/><circle cx='0' cy='10' r='26' fill='#5A5870'/><circle cx='80' cy='14' r='20' fill='#5A5870'/></g>"
        f"<rect x='-300' y='-60' width='150' height='60' rx='6' fill='#8E6A4A' {S} stroke-width='6'/>"
        f"<rect x='-270' y='-90' width='90' height='34' rx='4' fill='#C9A26B' {S} stroke-width='4'/>"
        f"<text x='-225' y='-66' text-anchor='middle' {FONT} font-size='14' fill='{INK}'>FRAGILE</text>"
        f"<circle cx='-270' cy='10' r='20' fill='#5A5870' {S} stroke-width='5'/><circle cx='-180' cy='10' r='20' fill='#5A5870' {S} stroke-width='5'/>")
SMOKE = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#C9C4DA' opacity='0.8'/>" for x, y, r in [(0, 0, 26), (30, -40, 34), (70, -90, 42)])
RAILS = f"<rect x='0' y='808' width='540' height='10' fill='#5A5870'/>" + "".join(f"<rect x='{x}' y='804' width='12' height='22' fill='#6B4A3A'/>" for x in range(0, 540, 36))
CASE = (f"<rect x='120' y='520' width='300' height='280' rx='6' fill='{CYAN}' opacity='0.16' {S} stroke-width='6'/>"
        f"<path d='M150 540 L200 600 M340 540 L400 620' stroke='#F4F1FF' stroke-width='6' opacity='0.5'/>"
        f"<rect x='100' y='800' width='340' height='30' rx='4' fill='#6B4A3A' {S} stroke-width='5'/>")
TV = (f"<rect x='-80' y='-70' width='160' height='140' rx='14' fill='#8E5A3A' {S} stroke-width='6'/>"
      f"<rect x='-60' y='-52' width='90' height='80' rx='8' fill='#E8A070' {S} stroke-width='4'/>"
      f"<circle cx='-15' cy='-16' r='18' fill='#C9603A' opacity='0.8'/><circle cx='54' cy='-30' r='8' fill='{INK}'/><circle cx='54' cy='0' r='8' fill='{INK}'/>"
      f"<path d='M-50 70 L-60 100 M50 70 L60 100' {S} stroke-width='6'/>")
PHONE = (f"<rect x='-26' y='-46' width='52' height='92' rx='9' fill='{INK}'/><rect x='-20' y='-38' width='40' height='76' rx='4' fill='#7FD1FF'/>"
         f"<circle cy='-6' r='8' fill='{RED}'/>")
PLAY = f"<rect x='-70' y='-46' width='140' height='92' rx='22' fill='{RED}' {S} stroke-width='6'/><path d='M-16 -24 L28 0 L-16 24 Z' fill='#F4F1FF'/>"


scenes = []
# 1 hook: asleep under a spinning century clock
scenes.append({"bg": "void", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.2,
               "fx": ["stars", {"type": "rays", "x": 270, "y": 520, "spin": 10, "opacity": 0.13}],
               "objects": clock_set("c1", 270, 500, 1.05, spin_m=1440, spin_h=120) + [O("z1", 330, 640, ZZZ, anim={"bob": 10, "period": 1.6})],
               "actors": [sleeper(380, 720, 1.1, keys=[])]})
# 2 1026 village at night, tiny sleeper in a bed by the window
scenes.append({"start": "You fall asleep", "bg": "dusk", "camera": "pan_right", "transition": "cut",
               "fx": ["stars", {"type": "clouds", "speed": 0.8, "opacity": 0.4}],
               "props": cottage(90, 812, 0.9) + cottage(430, 812, 0.8, lit=False),
               "objects": [O("bed2", 260, 800, BED), O("z2", 300, 700, ZZZ, anim={"bob": 8, "period": 1.6})],
               "actors": [sleeper(330, 758, 0.8)]})
# 3 one day each century: calendar years flipping
scenes.append({"start": "So you get one day", "bg": "space", "camera": "push", "transition": "zoom",
               "fx": [{"type": "warp", "x": 270, "y": 560, "n": 60, "speed": 1.6, "color": GOLD}],
               "objects": clock_set("c3", 270, 560, 1.2, spin_m=2400, spin_h=200)})
# 4 1126 church: candles, praying villagers, you wake
scenes.append({"start": "Eleven twenty-six", "bg": "warm_interior", "camera": "reveal", "focus": "hero", "zoom": 2.2, "transition": "flash",
               "props": CHURCH_WIN + ALTAR,
               "fx": [{"type": "dust", "n": 22, "speed": 0.3, "color": GOLD}, {"type": "rays", "x": 270, "y": 420, "spin": 4, "opacity": 0.12}],
               "objects": [O(f"cd4{i}", x, 706, CANDLE, anim={"flicker": 0.4, "pulse": 0.06, "period": 0.5 + i * 0.13}) for i, x in enumerate((170, 230, 310, 370))],
               "actors": [sleeper(330, 700, 0.8, keys=[{"at": "you open your eyes", "rot": 0, "y": 718, "pose": "sit", "face": "shocked", "dur": 0.4}]),
                          extra("x4a", 80, 815, "#8E6A4A", pose="crouch", face="happy", flip=False),
                          extra("x4b", 460, 815, "#5A6BD5", pose="crouch", face="happy", flip=True,
                                keys=[{"at": "praying to you", "pose": "cheer", "dur": 0.3}])]})
# 5 1326: nobody understands a word
scenes.append({"start": "Thirteen twenty-six", "bg": "day_park", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
               "props": cottage(80, 812, 0.8) + STALL,
               "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}],
               "objects": [O("bb5", 190, 470, BUBBLE, opacity=0, keys=[{"at": "You say hello", "opacity": 1, "dur": 0.15, "ease": "back", "sfx": "pop"},
                                                                       {"at": "English changed", "opacity": 0, "dur": 0.2}], anim={"bob": 4, "period": 1.2}),
                           O("q5", 410, 520, QMARK, opacity=0, keys=[{"at": "nobody understands", "opacity": 1, "dur": 0.15}], anim={"bob": 8, "period": 0.8}),
                           O("br5", 400, 640, BREAD, scale=0.8, anim={"bob": 4, "period": 0.9})],
               "actors": [hero(160, 815, 1.1, face="happy", pose="wave",
                               keys=[{"at": "nobody understands", "pose": "shrug", "face": "worried", "dur": 0.2},
                                     {"at": "pointing at bread", "pose": "point", "face": "determined", "dur": 0.15}]),
                          extra("x5", 420, 815, "#C9503A", flip=True, face="neutral",
                                keys=[{"at": "nobody understands", "pose": "shrug", "face": "shocked", "dur": 0.2}])]})
# 6 the oldest cannon picture
scenes.append({"start": "A scholar shows you", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 580, "zoom": 1.25, "transition": "cut",
               "fx": [{"type": "dust", "n": 18, "speed": 0.3, "color": PAPER}],
               "objects": [O("pa6", 270, 580, PARCHMENT, anim={"sway": 1.5, "period": 3}),
                           O("bo6", 270, 568, BOLT, rot=-12, keys=[{"at": "shoots a giant arrow", "x": 600, "y": 480, "dur": 0.7, "ease": "in", "sfx": "whoosh"}])]})
# 7 1426: castle wall explodes, you run
scenes.append({"start": "Fourteen twenty-six", "bg": "dusk", "camera": "drift", "transition": "flash",
               "props": CASTLE_WALL,
               "fx": [{"type": "embers", "n": 26, "speed": 1.2, "color": LAVA}, {"type": "dust", "n": 20, "speed": 0.6}],
               "objects": [O("cb7", -40, 520, CANNONBALL, keys=[{"at": "A castle wall explodes", "x": 360, "y": 620, "dur": 0.35, "ease": "in"},
                                                               {"at": "explodes right beside", "opacity": 0, "dur": 0.05}]),
                           O("ho7", 360, 620, HOLE, opacity=0, keys=[{"at": "explodes right beside", "opacity": 1, "dur": 0.05}]),
                           O("rb7", 360, 640, RUBBLE, opacity=0, keys=[{"at": "explodes right beside", "opacity": 1, "scale": 1.6, "dur": 0.4, "ease": "out"}], anim={"spin": 40})],
               "actors": [hero(150, 820, 0.8, face="shocked", pose="idle",
                               keys=[{"at": "the soldiers decide", "face": "worried", "dur": 0.15},
                                     {"at": "you spend your only day running", "x": -80, "flip": True, "dur": 1.6, "cycle": "run"}])]})
# 8 1526: ship around the world
scenes.append({"start": "Fifteen twenty-six", "bg": "earth_orbit", "camera": "pull", "transition": "whip",
               "fx": ["stars"],
               "objects": [O("gl8", 270, 560, GLOBE, anim={"spin": 14}),
                           O("sh8", 270, 560, ORBIT_SHIP, anim={"spin": 70})]})
# 9 1626: Jupiter's moons through a telescope
scenes.append({"start": "Sixteen twenty-six", "bg": "space", "camera": "static", "transition": "zoom",
               "fx": ["stars"],
               "objects": [O("jp9", 270, 540, JUPITER, anim={"pulse": 0.03, "period": 2.5}),
                           O("m91", 270, 540, moon_orbit(112, 10, 0), anim={"spin": 90}),
                           O("m92", 270, 540, moon_orbit(132, 9, 120), anim={"spin": 60}),
                           O("m93", 270, 540, moon_orbit(152, 12, 220), anim={"spin": 40}),
                           O("m94", 270, 540, moon_orbit(170, 11, 300), anim={"spin": 25}),
                           O("ring9", 0, 0, SCOPE_RING, front=True)]})
# 10 1726: the showman's tent
scenes.append({"start": "Seventeen twenty-six", "bg": "city_day", "camera": "push", "transition": "cut",
               "props": TENT + TABLE,
               "fx": [{"type": "confetti", "n": 20}],
               "objects": [O(f"co10{i}", 90 + i * 120, 600, COIN, opacity=0, keys=[{"at": "pay a coin", "opacity": 1, "dur": 0.1}], anim={"bob": 12, "spin": 180, "period": 0.7}) for i in range(4)],
               "actors": [sleeper(330, 690, 0.8, keys=[{"at": "say good morning", "rot": 0, "y": 700, "pose": "wave", "face": "happy", "dur": 0.35}]),
                          extra("x10a", 60, 820, "#5A6BD5", scale=0.85, keys=[{"at": "the whole crowd screams", "pose": "fall", "face": "shocked", "dur": 0.15}]),
                          extra("x10b", 470, 820, "#FFB547", scale=0.85, flip=True, keys=[{"at": "the whole crowd screams", "pose": "reach_up", "face": "shocked", "dur": 0.15}])]})
# 11 1826: shipped by steam train, through snowy hills at night
scenes.append({"start": "Eighteen twenty-six", "bg": "snow", "camera": "static", "transition": "whip",
               "props": RAILS,
               "fx": [{"type": "snow", "n": 50, "speed": 1.2}, {"type": "speedlines", "dir": "left", "speed": 1.0}],
               "objects": [O("lo11", 700, 790, LOCO, scale=0.9, anim={"drift": [-95, 0], "bob": 2, "period": 0.25}),
                           O("sm11", 610, 650, SMOKE, anim={"drift": [-95, -10], "pulse": 0.1, "period": 0.6})]})
# 12 1926: in a museum case, early television flickers
scenes.append({"start": "Nineteen twenty-six", "bg": "cool_interior", "camera": "pan_right", "transition": "cut",
               "props": CASE,
               "fx": [{"type": "dust", "n": 14, "speed": 0.3}],
               "objects": [O("tv12", 400, 560, TV, scale=0.9, front=True, anim={"flicker": 0.7, "period": 0.18})],
               "actors": [hero(220, 798, 1.0, face="neutral", keys=[{"at": "most magical thing", "face": "happy", "pose": "reach_up", "dur": 0.4}])]})
# 13 closeup on the magic
scenes.append({"start": "The picture is tiny", "bg": "lab", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.5, "transition": "cut",
               "fx": [{"type": "glitch"}, {"type": "pulse", "x": 270, "y": 560, "r": 140, "period": 1.4, "color": LAVA}],
               "objects": [O("tv13", 270, 560, TV, scale=2.0, anim={"flicker": 0.6, "period": 0.15})]})
# 14 2026: phones everywhere
scenes.append({"start": "Twenty twenty-six", "bg": "night_city", "camera": "pull", "transition": "flash",
               "fx": ["stars", {"type": "pulse", "x": 270, "y": 640, "r": 120, "period": 1.2, "color": CYAN}],
               "objects": [O(f"ph14{i}", x, y, PHONE, front=True, anim={"bob": 6, "period": 1 + i * 0.2}) for i, (x, y) in enumerate([(110, 640), (420, 620), (330, 700)])],
               "actors": [hero(220, 815, 1.1, face="shocked",
                               keys=[{"at": "only been awake for ten days", "face": "worried", "pose": "think", "dur": 0.3}]),
                          extra("x14", 420, 815, "#C8FF4D", flip=True, pose="hold", keys=[]),
                          extra("x14b", 100, 818, "#FF9AD5", pose="hold", keys=[])]})
# 15 someone films you: 100 million views
scenes.append({"start": "Someone films you", "bg": "future_city", "camera": "push", "transition": "zoom",
               "fx": [{"type": "confetti", "n": 30}, {"type": "rays", "x": 270, "y": 600, "spin": 12, "opacity": 0.15}],
               "objects": [O("pl15", 270, 560, PLAY, scale=1.4, anim={"pulse": 0.08, "period": 0.6})]})
# 16 you finally understand fame... yawn
scenes.append({"start": "You finally understand", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 2.4, "transition": "cut",
               "fx": [{"type": "dust", "n": 14, "speed": 0.3, "color": GOLD}],
               "actors": [hero(270, 805, 1.3, face="smug", pose="cheer",
                               keys=[{"at": "and then you yawn", "pose": "tired", "face": "bored", "dur": 0.5, "ease": "inout"}])]})
# 17 loop: back asleep under the century clock
scenes.append({"start": "See you in", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.2, "transition": "cut",
               "fx": ["stars", {"type": "rays", "x": 270, "y": 520, "spin": 10, "opacity": 0.13}],
               "objects": clock_set("c17", 270, 500, 1.05, spin_m=1440, spin_h=120) + [O("z17", 330, 640, ZZZ, anim={"bob": 10, "period": 1.6})],
               "actors": [sleeper(380, 720, 1.1)]})

hud = [
    ttl(0.05, "You fall asleep", "EVERY 100 YEARS?", small="WHAT IF YOU WOKE UP ONCE", color=GOLD, size=70, top=150),
    marker("ten twenty-six", "So you get one day", "1026", label="YOU FALL ASLEEP", color=CYAN),
    ttl("one day each century", "Eleven twenty-six", "1 DAY", small="EVERY CENTURY", sub="WHO FINDS YOU DECIDES WHERE YOU WAKE", color=LIME, size=96),
    marker("Eleven twenty-six", "surrounded by candles", "1126", label="A MIRACLE", color=GOLD),
    marker("Thirteen twenty-six", "You say hello", "1326", color=GOLD),
    ttl("one of the oldest pictures", "Fourteen twenty-six", "OLDEST CANNON", small="1326 · EUROPE'S", sub="PICTURE", color=LAVA, size=74, captions=True),
    marker("Fourteen twenty-six", "A castle wall", "1426", color=RED),
    marker("Fifteen twenty-six", "A sailor says", "1526", color=GOLD),
    ttl("fewer than twenty made it back", "Sixteen twenty-six", "18 OF 270", small="CAME HOME", color=RED, size=96),
    marker("Sixteen twenty-six", "Someone hands you", "1626", color=GOLD),
    marker("Seventeen twenty-six", "A showman buys you", "1726", label="ON SHOW", color=GOLD),
    marker("Eighteen twenty-six", "He moves you", "1826", color=CYAN),
    marker("Nineteen twenty-six", "You wake up behind glass", "1926", label="MUSEUM", color=GOLD),
    marker("Twenty twenty-six", "Today", "2026", label="TODAY", color=LIME),
    ttl("You're over a thousand years old", "Everyone is staring", "10 DAYS AWAKE", small="1,000 YEARS OLD", color=GOLD, size=84),
    ttl("a hundred million people", "You finally understand", "100,000,000", small="VIEWS BY TONIGHT", color=RED, size=78),
    ttl("See you in", None, "2126", small="SEE YOU IN", color=CYAN, size=110),
]

ep.update({
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/find-you.mp3", "at": "Fourteen twenty-six"},
              {"track": "music/remember.mp3", "at": "Nineteen twenty-six"}],
    "music_db_below_voice": 20,
    "thumbnail": "A castle wall explodes+0.5",
    "accent": GOLD,
    "highlights": {"one day each century": "green", "a hundred million": "amber", "spy": "red"},
    "shakes": [{"at": "explodes right beside", "amp": 20, "dur": 0.6}, {"at": "the whole crowd screams", "amp": 12, "dur": 0.4, "sfx": ""}],
    "flashes": [{"at": "explodes right beside", "dur": 0.18, "color": "#FFE9A8"}],
    "hud": hud,
    "scenes": scenes,
})
for h in ep["hud"]:
    if h.get("until") is None:
        h.pop("until")
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
