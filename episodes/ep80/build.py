import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
S = f"stroke='{INK}'"


def O(id, x, y, svg, **kw):
    d = {"id": id, "x": x, "y": y, "svg": svg}
    d.update(kw)
    return d


def hero(x, y, scale=1.0, **kw):
    d = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral", "shadow": False}
    d.update(kw)
    return d


# ---------- props ----------
def road(x0, y0, x1, y1, w=34):
    return (f"<path d='M{x0} {y0} L{x1} {y1}' stroke='#7FD1FF' stroke-width='{w*2.4}' opacity='0.18' stroke-linecap='round'/>"
            f"<path d='M{x0} {y0} L{x1} {y1}' stroke='#3A6BD5' stroke-width='{w}' stroke-linecap='round'/>"
            f"<path d='M{x0} {y0} L{x1} {y1}' stroke='#BFF6FF' stroke-width='{w*0.35}' stroke-linecap='round'/>"
            f"<path d='M{x0} {y0} L{x1} {y1}' stroke='#FFFFFF' stroke-width='3' stroke-dasharray='14 18'/>")


FLAT = road(-60, 712, 620, 712, 26)          # horizontal road the hero walks on (top surface ~ y 700)
EARTH_C = "#4F9BFF"


def earth(r=110):
    return (f"<circle r='{r*1.25}' fill='#7FD1FF' opacity='0.15'/><circle r='{r}' fill='{EARTH_C}' {S} stroke-width='7'/>"
            f"<path d='M{-r*0.6} {-r*0.4} Q{-r*0.2} {-r*0.75} {r*0.15} {-r*0.45} Q{r*0.05} {-r*0.1} {-r*0.3} {-r*0.05} Z' fill='#5BBF6A' {S} stroke-width='5'/>"
            f"<path d='M{r*0.2} {r*0.05} Q{r*0.7} {-r*0.05} {r*0.6} {r*0.45} Q{r*0.25} {r*0.7} {r*0.1} {r*0.35} Z' fill='#5BBF6A' {S} stroke-width='5'/>"
            f"<path d='M{-r*0.7} {r*0.3} Q{-r*0.4} {r*0.2} {-r*0.3} {r*0.55} Q{-r*0.6} {r*0.6} {-r*0.7} {r*0.3} Z' fill='#5BBF6A' {S} stroke-width='5'/>")


def moon(r=100):
    k = r / 100
    return (f"<circle r='{r*1.3}' fill='#F4F1FF' opacity='0.12'/><circle r='{r}' fill='#CFCBDA' {S} stroke-width='7'/>"
            f"<circle cx='{-30*k}' cy='{-30*k}' r='{20*k}' fill='#A8A3B8' {S} stroke-width='4'/><circle cx='{36*k}' cy='{20*k}' r='{26*k}' fill='#A8A3B8' {S} stroke-width='4'/>"
            f"<circle cx='{-20*k}' cy='{50*k}' r='{12*k}' fill='#A8A3B8' {S} stroke-width='3'/>")


HOUSE = (f"<rect x='-90' y='-120' width='180' height='120' fill='#F4E3C8' {S} stroke-width='6'/>"
         f"<path d='M-110 -116 L0 -200 L110 -116 Z' fill='#C9503A' {S} stroke-width='6' stroke-linejoin='round'/>"
         f"<rect x='-22' y='-74' width='44' height='74' fill='#6B4A3A' {S} stroke-width='5'/><circle cx='12' cy='-36' r='4' fill='#FFD27A'/>"
         f"<rect x='-72' y='-96' width='36' height='32' fill='#FFE9A8' {S} stroke-width='4'/><rect x='38' y='-96' width='36' height='32' fill='#FFE9A8' {S} stroke-width='4'/>")
HELMET = "<circle r='38' fill='#BFE3FF' opacity='0.25' stroke='#F4F1FF' stroke-width='5'/><path d='M-22 -22 Q-8 -34 10 -32' stroke='#FFFFFF' stroke-width='6' fill='none' stroke-linecap='round'/>"
JET = (f"<path d='M-200 0 Q-200 -34 -150 -38 L170 -38 Q215 -34 230 0 Q215 30 170 34 L-150 34 Q-200 30 -200 0 Z' fill='#F4F1FF' {S} stroke-width='7'/>"
       f"<path d='M-150 -38 L-205 -110 L-165 -110 L-100 -38 Z' fill='#5A6BD5' {S} stroke-width='6' stroke-linejoin='round'/>"
       f"<path d='M-20 10 L-90 90 L-40 90 L60 10 Z' fill='#D8D4E8' {S} stroke-width='6' stroke-linejoin='round'/>"
       f"<path d='M200 -14 Q215 -10 222 0 L196 0 Z' fill='{INK}'/>"
       + "".join(f"<circle cx='{x}' cy='-10' r='9' fill='#7FD1FF' {S} stroke-width='3'/>" for x in range(-120, 180, 32)))
FACE = (f"<circle r='34' fill='#7FD1FF' {S} stroke-width='6'/><circle r='26' fill='#F2C3A8'/>"
        f"<circle cx='-9' cy='-4' r='4' fill='{INK}'/><circle cx='9' cy='-4' r='4' fill='{INK}'/><ellipse cx='0' cy='12' rx='7' ry='9' fill='{INK}'/>")
WINDOWS = (f"<rect x='-280' y='-120' width='560' height='240' rx='40' fill='#F4F1FF' {S} stroke-width='8'/>"
           f"<rect x='-280' y='70' width='560' height='16' fill='#5A6BD5'/>")
PEAK = (f"<path d='M-200 0 L-40 -260 L20 -200 L60 -240 L220 0 Z' fill='#8C88A8' {S} stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-98 -166 L-40 -260 L20 -200 L60 -240 L106 -170 L60 -190 L20 -150 L-40 -200 Z' fill='#F4F1FF' {S} stroke-width='5' stroke-linejoin='round'/>"
        f"<path d='M-40 -260 L-40 -300' stroke='{INK}' stroke-width='4'/><path d='M-40 -300 L-10 -290 L-40 -280 Z' fill='#FF6B6B' {S} stroke-width='3'/>")
NIGHT = "<rect x='0' y='0' width='540' height='960' fill='#07060F'/>"
STARS = "".join(f"<circle cx='{(i*137)%540}' cy='{(i*251)%700+40}' r='{1.5+(i%3)}' fill='#FFFFFF' opacity='0.8'/>" for i in range(40))
ISS = (f"<rect x='-150' y='-8' width='300' height='16' fill='#9A98A8' {S} stroke-width='5'/>"
       + "".join(f"<rect x='{x}' y='-70' width='40' height='54' fill='#3A5AD5' {S} stroke-width='4'/><rect x='{x}' y='16' width='40' height='54' fill='#3A5AD5' {S} stroke-width='4'/>" for x in (-150, -100, 60, 110))
       + f"<rect x='-40' y='-24' width='80' height='48' rx='14' fill='#F4F1FF' {S} stroke-width='5'/><rect x='-14' y='-40' width='28' height='80' rx='10' fill='#E8E4FF' {S} stroke-width='5'/>")
BELTS = (f"<ellipse rx='210' ry='120' fill='none' stroke='#FF6B9A' stroke-width='36' opacity='0.35'/>"
         f"<ellipse rx='210' ry='120' fill='none' stroke='#FF6B9A' stroke-width='6' opacity='0.8'/>"
         f"<ellipse rx='140' ry='78' fill='none' stroke='#C8FF4D' stroke-width='26' opacity='0.35'/>"
         f"<ellipse rx='140' ry='78' fill='none' stroke='#C8FF4D' stroke-width='5' opacity='0.8'/>")
BAND = "<rect x='0' y='520' width='540' height='300' fill='#FF6B9A' opacity='0.16'/><path d='M0 520 L540 520 M0 820 L540 820' stroke='#FF6B9A' stroke-width='5' opacity='0.7' stroke-dasharray='20 14'/>"
CAPSULE = (f"<path d='M-40 30 L-20 -40 L20 -40 L40 30 Z' fill='#E8E4FF' {S} stroke-width='6' stroke-linejoin='round'/>"
           f"<rect x='-36' y='30' width='72' height='60' fill='#C9C5D8' {S} stroke-width='6'/><path d='M-24 90 L-34 120 L34 120 L24 90 Z' fill='#6B6880' {S} stroke-width='5'/>"
           f"<path d='M-20 124 Q0 190 20 124 Z' fill='#FFB547'/><circle cx='0' cy='-6' r='9' fill='#7FD1FF' {S} stroke-width='3'/>")
SAT = (f"<rect x='-22' y='-22' width='44' height='44' rx='6' fill='#FFD27A' {S} stroke-width='5'/>"
       f"<rect x='-92' y='-14' width='62' height='28' fill='#3A5AD5' {S} stroke-width='4'/><rect x='30' y='-14' width='62' height='28' fill='#3A5AD5' {S} stroke-width='4'/>"
       f"<path d='M0 22 L0 40' stroke='{INK}' stroke-width='4'/><circle cx='0' cy='44' r='7' fill='#F4F1FF' {S} stroke-width='3'/>")
TETHER = "<path d='M140 480 L140 760' stroke='#C8FF4D' stroke-width='4' stroke-dasharray='10 12' opacity='0.8'/><path d='M400 480 L400 760' stroke='#C8FF4D' stroke-width='4' stroke-dasharray='10 12' opacity='0.8'/>"
SUGAR = (f"<path d='M-46 -70 L46 -70 L52 70 L-52 70 Z' fill='#F4F1FF' {S} stroke-width='6' stroke-linejoin='round'/>"
         f"<path d='M-46 -70 L-30 -92 L30 -92 L46 -70' fill='#E8E4FF' {S} stroke-width='5'/>"
         f"<text x='0' y='-10' text-anchor='middle' {FONT} font-size='24' fill='#5A6BD5'>SUGAR</text>"
         f"<text x='0' y='30' text-anchor='middle' {FONT} font-size='32' fill='{INK}'>1 KG</text>")
XRAY = (f"<rect x='90' y='430' width='360' height='330' rx='14' fill='#0E1A2A' {S} stroke-width='8'/>"
        f"<rect x='104' y='444' width='332' height='302' rx='8' fill='#12324A'/>")
BONE = (f"<rect x='-26' y='-120' width='52' height='240' rx='20' fill='#EAF6FF'/>"
        f"<circle cx='-26' cy='-128' r='30' fill='#EAF6FF'/><circle cx='26' cy='-128' r='30' fill='#EAF6FF'/>"
        f"<circle cx='-26' cy='128' r='30' fill='#EAF6FF'/><circle cx='26' cy='128' r='30' fill='#EAF6FF'/>"
        + "".join(f"<circle cx='{x}' cy='{y}' r='7' fill='#12324A'/>" for x, y in ((-8, -60), (10, -20), (-6, 30), (12, 70), (0, 100), (-12, -100))))
MAP = (f"<rect x='-60' y='-44' width='120' height='88' rx='6' fill='#FFF3D6' {S} stroke-width='5'/>"
       f"<circle cx='-38' cy='10' r='12' fill='{EARTH_C}' {S} stroke-width='3'/><circle cx='40' cy='-12' r='8' fill='#CFCBDA' {S} stroke-width='3'/>"
       f"<path d='M-26 6 L32 -10' stroke='#FF6B6B' stroke-width='3' stroke-dasharray='5 5'/>")
DIAGRAM = (f"<path d='M110 600 L450 600' stroke='#F4F1FF' stroke-width='5' stroke-dasharray='12 12' opacity='0.8'/>"
           f"<path d='M110 600 L146 600' stroke='#C8FF4D' stroke-width='12' stroke-linecap='round'/>"
           f"<text x='128' y='660' text-anchor='middle' {FONT} font-size='22' fill='#C8FF4D'>YEAR 1</text>"
           f"<text x='450' y='690' text-anchor='middle' {FONT} font-size='22' fill='#F4F1FF'>MOON</text>")
DOT = f"<circle r='12' fill='#C8FF4D' {S} stroke-width='4'/>"
GLOVE = (f"<path d='M-70 160 L-70 -10 Q-70 -40 -48 -40 L-48 -120 Q-48 -140 -30 -140 Q-12 -140 -12 -120 L-12 -150 Q-12 -170 6 -170 Q24 -170 24 -150 L24 -130 Q24 -148 42 -148 Q60 -148 60 -128 L60 -96 Q60 -112 76 -112 Q92 -112 92 -92 L92 40 Q92 110 40 160 Z' fill='#F4F1FF' {S} stroke-width='8' stroke-linejoin='round'/>"
         f"<rect x='-80' y='130' width='180' height='60' rx='14' fill='#FFB547' {S} stroke-width='7'/>")
ROCKET = (f"<path d='M0 -60 Q24 -30 21 30 L-21 30 Q-24 -30 0 -60 Z' fill='#F4F1FF' {S} stroke-width='5'/>"
          f"<circle cy='-14' r='9' fill='#7FD1FF' {S} stroke-width='4'/>"
          f"<path d='M-21 30 L-36 52 L-15 40 M21 30 L36 52 L15 40' fill='#FF6B6B' {S} stroke-width='4'/>"
          "<path d='M-9 42 Q0 86 9 42 Z' fill='#FFB547'/>")
ARROW = f"<path d='M-60 -14 L30 -14 L30 -40 L80 0 L30 40 L30 14 L-60 14 Z' fill='#C8FF4D' {S} stroke-width='6' stroke-linejoin='round'/>"
MOONGROUND = ("<rect x='0' y='700' width='600' height='300' rx='60' fill='#A8A3B8'/>"
              f"<path d='M0 960 L0 760 Q0 700 60 700 Q160 684 260 700 T600 694' fill='none' {S} stroke-width='7'/>"
              + "".join(f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r*0.35}' fill='#8C88A0' {S} stroke-width='4'/>" for x, y, r in ((90, 780, 40), (330, 820, 56), (470, 750, 26), (200, 900, 34))))
GAP_ROAD = road(-60, 690, 250, 690, 26)
PRINT = f"<ellipse rx='16' ry='7' fill='#6B6880'/>"

scenes = []
# 1 hook: a glowing road climbing from a tiny house to the Moon
HOOK = dict(bg="space", props=road(40, 900, 400, 470, 26),
            fx=["stars", {"type": "pulse", "x": 410, "y": 460, "r": 90, "period": 1.4, "color": "#F4F1FF"}])
scenes.append({**HOOK, "camera": "pull",
               "objects": [O("m1", 410, 450, moon(95), anim={"bob": 5, "period": 3.0, "spin": 3}),
                           O("hs1", 60, 920, HOUSE, scale=0.45),
                           O("dot1", 70, 880, DOT, scale=0.8, keys=[{"at": 0.2, "x": 200, "y": 720, "dur": 3.5, "ease": "linear"}], anim={"pulse": 0.2, "period": 0.5})]})
# 2 the road at your front door, suit up, start walking
scenes.append({"start": "A glowing road runs", "bg": "dusk", "camera": "tilt_up", "from_y": 640, "to_y": 470, "zoom": 1.3, "transition": "cut",
               "props": road(200, 812, 560, 120, 30), "fx": [{"type": "clouds", "speed": 0.5, "opacity": 0.5}],
               "objects": [O("hs2", 110, 815, HOUSE, scale=0.9),
                           O("helm", 230, 600, HELMET, front=True, opacity=0, keys=[{"at": "zip up a space suit", "opacity": 1, "dur": 0.3, "ease": "back", "sfx": "click"}])],
               "actors": [hero(230, 812, 1.0, pose="idle", face="happy", look=0.5,
                               keys=[{"at": "zip up a space suit", "pose": "cheer", "face": "determined", "dur": 0.2},
                                     {"at": "start walking", "x": 330, "y": 640, "dur": 2.0, "cycle": "walk"}])]})
# 3 hour two: above Everest, a jet roars past
scenes.append({"start": "Hour two", "bg": "snow", "camera": "pan_right", "transition": "whip",
               "props": FLAT.replace("712", "560"), "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.6, "y0": 600, "h": 200}, {"type": "snow", "n": 20}],
               "objects": [O("pk", 270, 880, PEAK, scale=1.1),
                           O("jet", 760, 430, JET, scale=0.75, front=True, keys=[{"at": "a jet roars past", "x": -300, "dur": 2.6, "ease": "linear", "sfx": "whoosh"}])],
               "actors": [hero(160, 548, 0.75, pose="walk_a", face="shocked", look=0.6, keys=[{"at": "Hour two", "x": 260, "dur": 5.0, "cycle": "walk"}])]})
# 4 faces pressed to the windows
scenes.append({"start": "full of people pressing", "bg": "sky", "camera": "zoom_in", "cx": 270, "cy": 580, "zoom": 1.2, "transition": "cut",
               "fx": [{"type": "speedlines", "dir": "left", "speed": 1.2}, {"type": "clouds", "speed": 2.0, "opacity": 0.5}],
               "objects": [O("win", 270, 600, WINDOWS, anim={"bob": 4, "period": 0.8})]
               + [O(f"f{i}", 120 + i * 150, 590, FACE, scale=1.3, anim={"bob": 3, "period": 0.5 + i * 0.1}) for i in range(3)]})
# 5 hour twenty: the sky turns black at noon, 100 km
scenes.append({"start": "Hour twenty", "bg": "sky", "camera": "push", "transition": "cut",
               "props": "", "fx": [{"type": "clouds", "speed": 0.4, "opacity": 0.5}, {"type": "stars", "n": 40}],
               "objects": [O("blk", 0, 0, NIGHT, opacity=0, keys=[{"at": "turns black at noon", "opacity": 0.92, "dur": 1.6}]),
                           O("rd5", 0, 0, FLAT, front=False)],
               "actors": [hero(120, 700, 1.0, pose="walk_a", face="neutral",
                               keys=[{"at": "Hour twenty", "x": 330, "dur": 6.0, "cycle": "walk"},
                                     {"at": "you got there on foot", "cycle": None, "pose": "cheer", "face": "smug", "dur": 0.2}])]})
# 6 day four: the space station shoots past; you're doing five
scenes.append({"start": "Day four", "bg": "earth_orbit", "camera": "drift", "transition": "whip", "whip_dir": "right",
               "props": FLAT, "fx": ["stars", {"type": "speedlines", "dir": "left", "n": 10, "speed": 2.0}],
               "objects": [O("iss", 800, 450, ISS, scale=0.9, keys=[{"at": "shoots past", "x": -300, "dur": 1.0, "ease": "linear", "sfx": "whoosh"}])],
               "actors": [hero(150, 700, 1.0, pose="walk_a", face="bored",
                               keys=[{"at": "shoots past+0.3", "face": "shocked", "dur": 0.1},
                                     {"at": "You're doing five", "x": 250, "dur": 2.0, "cycle": "walk", "face": "bored"}])]})
# 7 week two: radiation belts around Earth
scenes.append({"start": "Week two", "bg": "void", "camera": "reveal", "cx": 270, "cy": 600, "zoom": 1.8, "transition": "zoom",
               "fx": ["stars", {"type": "pulse", "x": 270, "y": 600, "r": 160, "period": 1.6, "color": "#FF6B9A"}],
               "objects": [O("e7", 270, 600, earth(70), anim={"spin": 20}),
                           O("bl", 270, 600, BELTS, scale=1.0, anim={"pulse": 0.05, "period": 1.2}),
                           O("d7", 370, 600, DOT, scale=0.7, anim={"pulse": 0.3, "period": 0.5})]})
# 8 Apollo raced through; you walk for a year
scenes.append({"start": "Apollo astronauts raced", "bg": "earth_orbit", "camera": "pan_left", "transition": "cut",
               "props": BAND + FLAT, "fx": ["stars", {"type": "dust", "n": 30, "speed": 1.2, "color": "#FF6B9A"}],
               "objects": [O("cap", -100, 560, CAPSULE, scale=0.8, rot=90, keys=[{"at": "Apollo astronauts raced", "x": 700, "dur": 1.6, "ease": "in", "sfx": "whoosh"}])],
               "actors": [hero(200, 700, 1.0, pose="walk_a", face="worried", look=0.3,
                               keys=[{"at": "walking through them", "x": 300, "dur": 3.0, "cycle": "walk"},
                                     {"at": "had better be good", "cycle": None, "pose": "shrug", "face": "worried", "dur": 0.2}])]})
# 9 day three hundred: satellites parked over the same spot
scenes.append({"start": "Day three hundred", "bg": "night_city", "camera": "tilt_up", "from_y": 640, "to_y": 450, "zoom": 1.3, "transition": "whip",
               "props": TETHER, "fx": ["stars", {"type": "pulse", "x": 140, "y": 480, "r": 40, "period": 1.0, "color": "#C8FF4D"}],
               "objects": [O("s1", 140, 480, SAT, scale=0.8, anim={"bob": 4, "period": 1.5}),
                           O("s2", 400, 480, SAT, scale=0.8, anim={"bob": 4, "period": 1.8})]})
# 10 as light as a bag of sugar, floaty bounces
scenes.append({"start": "Out here", "bg": "lab", "camera": "push", "transition": "cut",
               "fx": [{"type": "dust", "n": 20, "speed": 0.4}],
               "objects": [O("sug", 400, 760, SUGAR, scale=1.0, anim={"bob": 6, "period": 1.6})],
               "actors": [hero(170, 830, 1.1, pose="idle", face="happy",
                               keys=[{"at": "Every step is", "lift": 120, "pose": "jump", "dur": 1.0, "ease": "out"},
                                     {"at": "floaty bounce", "lift": 0, "pose": "walk_a", "dur": 1.0, "ease": "inout"},
                                     {"at": "floaty bounce+1.0", "lift": 120, "pose": "jump", "dur": 1.0, "ease": "out"}])]})
# 11 bones thinning
scenes.append({"start": "and your bones start", "bg": "cool_interior", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.25, "transition": "flash",
               "props": XRAY, "fx": [{"type": "pulse", "x": 270, "y": 595, "r": 120, "period": 1.0, "color": "#5BE7FF"}],
               "objects": [O("bone", 270, 595, BONE, scale=0.9, rot=20, anim={"pulse": 0.03, "period": 0.8},
                             keys=[{"at": "about one percent", "opacity": 0.55, "dur": 2.0}])]})
# 12 squats on the road
scenes.append({"start": "So every night", "bg": "earth_orbit", "camera": "static", "transition": "cut",
               "props": FLAT, "fx": ["stars"],
               "actors": [hero(260, 700, 1.25, pose="idle", face="determined",
                               keys=[{"at": "you do squats", "pose": "crouch", "dur": 0.3},
                                     {"at": "you do squats+0.4", "pose": "cheer", "dur": 0.3},
                                     {"at": "you do squats+0.8", "pose": "crouch", "dur": 0.3},
                                     {"at": "on the road", "pose": "cheer", "dur": 0.3},
                                     {"at": "on the road+0.4", "pose": "crouch", "dur": 0.3},
                                     {"at": "on the road+0.8", "pose": "idle", "dur": 0.3}])]})
# 13 year one: the map, heart sinks
scenes.append({"start": "Year one", "bg": "night_city", "camera": "closeup", "focus": "hero", "zoom": 2.2, "transition": "cut",
               "fx": ["stars"],
               "objects": [O("map", 300, 690, MAP, front=True, scale=0.9, anim={"sway": 3, "period": 1.2})],
               "actors": [hero(250, 812, 1.3, pose="hold", face="neutral", look=0.4,
                               keys=[{"at": "your heart sinks", "face": "shocked", "dur": 0.15}])]})
# 14 the diagram: 384,000 km, nine years, a tenth done
scenes.append({"start": "The Moon is three hundred", "bg": "void", "camera": "pan_right", "transition": "zoom",
               "props": DIAGRAM, "fx": ["stars"],
               "objects": [O("e14", 90, 600, earth(34), anim={"spin": 30}),
                           O("m14", 455, 600, moon(28), anim={"bob": 3, "period": 2.0}),
                           O("d14", 110, 600, DOT, keys=[{"at": "only done about a tenth", "x": 146, "dur": 1.0}], anim={"pulse": 0.25, "period": 0.5})]})
# 15 year four: Earth hides behind your glove; every one of them needed a rocket
scenes.append({"start": "Year four", "bg": "space", "camera": "push", "transition": "whip",
               "fx": ["stars"],
               "objects": [O("e15", 270, 560, earth(40), anim={"spin": 15}),
                           O("glv", 270, 1100, GLOVE, scale=0.9, front=True,
                             keys=[{"at": "hide behind your hand", "y": 660, "dur": 0.8, "ease": "out"},
                                   {"at": "fewer than thirty", "y": 1100, "dur": 0.8, "ease": "in"}]),
                           O("rk", -60, 700, ROCKET, rot=60, scale=1.0,
                             keys=[{"at": "needed a rocket", "x": 620, "y": 380, "dur": 1.8, "ease": "in", "sfx": "whoosh"}])]})
# 16 year eight: something flips, downhill
scenes.append({"start": "Year eight", "bg": "void", "camera": "drift", "transition": "flash",
               "fx": [{"type": "glitch"}, "stars"],
               "objects": [O("m16", 380, 560, moon(150), anim={"spin": 4, "pulse": 0.02, "period": 1.5}),
                           O("e16", 70, 760, earth(26), anim={"spin": 30}),
                           O("ar", 180, 480, ARROW, scale=0.9, opacity=0, rot=0,
                             keys=[{"at": "The Moon's pull", "opacity": 1, "dur": 0.3, "ease": "back"}], anim={"bob": 6, "period": 0.6})]})
# 17 so you run, downhill
scenes.append({"start": "So you run", "bg": "earth_orbit", "camera": "pan_right", "transition": "cut",
               "props": road(-60, 560, 620, 820, 26), "fx": [{"type": "speedlines", "dir": "right", "speed": 2.0}, "stars"],
               "actors": [hero(80, 600, 1.0, pose="run_a", face="happy", rot=20,
                               keys=[{"at": "So you run", "x": 420, "y": 728, "dur": 2.0, "cycle": "run"}])]})
# 18 half a billion steps: the road ends short of the dust
scenes.append({"start": "Then after about half", "bg": "mars", "camera": "reveal", "focus": "hero", "zoom": 2.0, "transition": "flash",
               "props": GAP_ROAD, "front_props": "", "fx": ["stars", {"type": "dust", "n": 16, "speed": 0.4, "color": "#E8E4FF"}],
               "objects": [O("mg", 320, 0, MOONGROUND, keys=[{"at": "Because while you walked", "x": 390, "dur": 5.0, "ease": "linear"}])],
               "actors": [hero(200, 690, 1.05, pose="walk_a", face="determined",
                               keys=[{"at": "the road just ends", "cycle": None, "pose": "idle", "face": "shocked", "dur": 0.15}])]})
# 19 the jump, and the loop back to the opening wide shot
scenes.append({"start": "So after nine years", "bg": "space", "camera": "pull", "transition": "cut",
               "props": HOOK["props"], "fx": HOOK["fx"],
               "objects": [O("m19", 410, 450, moon(95), anim={"bob": 5, "period": 3.0, "spin": 3}),
                           O("hs19", 60, 920, HOUSE, scale=0.45)],
               "actors": [hero(360, 520, 0.5, pose="crouch", face="determined",
                               keys=[{"at": "is a jump", "x": 405, "y": 365, "arc": 60, "pose": "jump", "face": "happy", "dur": 0.7, "ease": "out", "sfx": "boing"},
                                     {"at": "is a jump+0.8", "pose": "cheer", "dur": 0.2}])]})

ep.update({
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/surreptitious.mp3", "at": "Week two"},
              {"track": "music/from-here.mp3", "at": "Year eight"}],
    "music_db_below_voice": 20,
    "thumbnail": "Hour twenty+1.5",
    "accent": "#C8FF4D",
    "show_ep": False,
    "highlights": {"Mount Everest": "amber", "one hundred kilometers": "green", "twenty-eight thousand": "red",
                   "radiation": "red", "bag of sugar": "green", "nine years": "amber", "downhill": "green", "a jump": "green"},
    "hud": [
        {"type": "title", "at": 0.05, "until": "A glowing road runs", "small": "WHAT IF YOU COULD", "text": "WALK TO THE MOON?", "color": "#C8FF4D", "size": 52, "top": 150},
        {"type": "marker", "at": "Hour two", "until": "higher than Mount", "label": "HOUR", "text": "2", "color": "#C8FF4D"},
        {"type": "title", "at": "higher than Mount", "until": "full of people", "small": "HIGHER THAN EVEREST", "text": "10 KM", "color": "#FFD27A", "size": 90, "captions": True},
        {"type": "marker", "at": "Hour twenty", "until": "turns black", "label": "HOURS", "text": "20", "color": "#C8FF4D"},
        {"type": "title", "at": "one hundred kilometers", "until": "Day four", "small": "SPACE BEGINS", "text": "100 KM", "color": "#C8FF4D", "size": 90, "captions": True},
        {"type": "title", "at": "twenty-eight thousand", "until": "You're doing five", "small": "SPACE STATION", "text": "28,000 KM/H", "color": "#FF6B6B", "size": 64, "captions": True},
        {"type": "title", "at": "You're doing five", "until": "Week two", "small": "YOU", "text": "5 KM/H", "color": "#C8FF4D", "size": 90, "sfx": "thud"},
        {"type": "marker", "at": "Day three hundred", "until": "thirty-six thousand", "label": "DAY", "text": "300", "color": "#C8FF4D"},
        {"type": "title", "at": "bag of sugar", "until": "and your bones", "small": "YOU WEIGH ABOUT", "text": "1 KG", "color": "#C8FF4D", "size": 96, "captions": True},
        {"type": "title", "at": "about one percent", "until": "So every night", "small": "BONE LOSS", "text": "-1% A MONTH", "color": "#5BE7FF", "size": 64, "captions": True},
        {"type": "title", "at": "three hundred eighty-four", "until": "only done about", "small": "TO THE MOON", "text": "384,000 KM", "color": "#F4F1FF", "size": 70, "captions": True},
        {"type": "title", "at": "almost nine years", "until": "Year four", "small": "NONSTOP WALKING", "text": "9 YEARS", "color": "#FFD27A", "size": 96, "captions": True},
        {"type": "marker", "at": "Year eight", "until": "The Moon's pull", "label": "YEAR", "text": "8", "color": "#C8FF4D"},
        {"type": "title", "at": "walking downhill", "until": "Then after about", "text": "DOWNHILL", "color": "#C8FF4D", "size": 84, "captions": True},
        {"type": "title", "at": "almost four centimeters", "until": "So after nine years", "small": "THE MOON DRIFTS", "text": "+3.8 CM A YEAR", "color": "#FFD27A", "size": 58, "captions": True},
    ],
    "shakes": [{"at": "a jet roars past", "amp": 12, "dur": 0.6}, {"at": "something flips", "amp": 14, "dur": 0.5},
               {"at": "the road just ends", "amp": 8, "dur": 0.3, "sfx": "thud"}],
    "flashes": [{"at": "is a jump+0.5", "dur": 0.15, "color": "#fff"}],
    "sfx": [{"name": "glitch", "at": "something flips", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
