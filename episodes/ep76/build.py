import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
S = f"stroke='{INK}'"


def sun(r=70, col="#FFD27A", core="#FFF3B0"):
    rays = "".join(f"<path d='M0 -{r+14} L10 -{r+44} L-10 -{r+44} Z' fill='{col}' {S} stroke-width='4' transform='rotate({a})'/>" for a in range(0, 360, 30))
    return (f"<circle r='{r*2.2}' fill='{col}' opacity='0.12'/><circle r='{r*1.5}' fill='{col}' opacity='0.18'/>" + rays
            + f"<circle r='{r}' fill='{col}' {S} stroke-width='6'/><circle r='{r*0.62}' fill='{core}' opacity='0.8'/>")


SUN_A = sun(70)
SUN_B = sun(70, "#FFB547", "#FFE0A8")
SUN_S = sun(34)
SUN_SB = sun(34, "#FFB547", "#FFE0A8")


def earth(r=120, hot=False):
    sea = "#E0703A" if hot else "#4F9BFF"
    land = "#C98B2A" if hot else "#5BBF6A"
    return (f"<circle r='{r}' fill='{sea}' {S} stroke-width='7'/>"
            f"<path d='M{-r*0.6} {-r*0.4} Q{-r*0.2} {-r*0.75} {r*0.15} {-r*0.45} Q{r*0.05} {-r*0.1} {-r*0.3} {-r*0.05} Z' fill='{land}' {S} stroke-width='5'/>"
            f"<path d='M{r*0.2} {r*0.05} Q{r*0.7} {-r*0.05} {r*0.6} {r*0.45} Q{r*0.25} {r*0.7} {r*0.1} {r*0.35} Z' fill='{land}' {S} stroke-width='5'/>"
            f"<path d='M{-r*0.7} {r*0.3} Q{-r*0.4} {r*0.2} {-r*0.3} {r*0.55} Q{-r*0.6} {r*0.6} {-r*0.7} {r*0.3} Z' fill='{land}' {S} stroke-width='5'/>"
            f"<path d='M{-r*0.5} {-r*0.87} Q0 {-r*1.05} {r*0.5} {-r*0.87} Q0 {-r*0.78} {-r*0.5} {-r*0.87} Z' fill='#F4F1FF'/>")


EARTH = earth()
EARTH_HOT = earth(hot=True)
BLANKET = "<circle r='170' fill='none' stroke='#F4F1FF' stroke-width='34' opacity='0.55' stroke-dasharray='60 18'/>"
PHOTON = "<circle r='14' fill='#FFF3B0' stroke='#FFD27A' stroke-width='6'/><path d='M-60 0 L-14 0' stroke='#FFF3B0' stroke-width='8' stroke-linecap='round' opacity='0.7'/>"
PANEL = (f"<path d='M-60 0 L60 0 L40 -60 L-80 -60 Z' fill='#3A5BD5' {S} stroke-width='5' stroke-linejoin='round'/>"
         f"<path d='M-40 0 L-60 -60 M0 0 L-20 -60 M40 0 L20 -60 M-70 -30 L50 -30' stroke='#9FC0FF' stroke-width='3'/>"
         f"<rect x='-6' y='0' width='12' height='40' fill='#7A748C' {S} stroke-width='4'/>")
BOLT = f"<path d='M8 -40 L-16 6 L2 6 L-8 40 L18 -8 L0 -8 Z' fill='#C8FF4D' {S} stroke-width='4' stroke-linejoin='round'/>"
UMBRELLA = (f"<path d='M0 0 L0 -150' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-80 -140 Q0 -210 80 -140 Z' fill='#FF6B6B' {S} stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-26 -140 Q0 -200 0 -186 M26 -140 Q0 -200 0 -186' stroke='{INK}' stroke-width='3' fill='none'/>")
SEA = ("<rect x='0' y='640' width='540' height='120' fill='#3F7FD9'/>"
       "<path d='M0 650 Q30 636 60 650 T120 650 T180 650 T240 650 T300 650 T360 650 T420 650 T480 650 T540 650' stroke='#BFE3FF' stroke-width='5' fill='none'/>"
       "<rect x='0' y='740' width='540' height='220' fill='#F2D38A'/>")
CLOCK = (f"<circle r='110' fill='#F4F1FF' {S} stroke-width='9'/>"
         + "".join(f"<rect x='-4' y='-98' width='8' height='18' fill='{INK}' transform='rotate({a})'/>" for a in range(0, 360, 30))
         + f"<path d='M-100 0 A100 100 0 0 1 -50 -86.6 L0 0 Z' fill='#3A3350' opacity='0.85'/>"
         + f"<circle r='9' fill='{INK}'/>")
HAND = f"<rect x='-5' y='-86' width='10' height='90' rx='5' fill='#FF6B6B' {S} stroke-width='3'/>"


def tower(w, h, lit=True):
    win = "".join(f"<rect x='{-w/2+14+i*26}' y='{-h+20+j*34}' width='14' height='20' fill='{'#FFE9A8' if lit else '#141218'}'/>"
                  for i in range(int((w-20)//26)) for j in range(int((h-40)//34)))
    return f"<rect x='{-w/2}' y='{-h}' width='{w}' height='{h}' fill='#3A3350' {S} stroke-width='5'/>" + win


OWL = (f"<ellipse rx='46' ry='58' fill='#8C6A4A' {S} stroke-width='6'/>"
       f"<path d='M-40 -44 L-30 -74 L-14 -52 M40 -44 L30 -74 L14 -52' fill='#8C6A4A' {S} stroke-width='5' stroke-linejoin='round'/>"
       f"<circle cx='-18' cy='-20' r='17' fill='#FFE9A8' {S} stroke-width='4'/><circle cx='18' cy='-20' r='17' fill='#FFE9A8' {S} stroke-width='4'/>"
       f"<circle cx='-15' cy='-20' r='7' fill='{INK}'/><circle cx='21' cy='-20' r='7' fill='{INK}'/>"
       f"<path d='M-6 -2 L6 -2 L0 10 Z' fill='#FFB547' {S} stroke-width='3'/>"
       f"<path d='M-30 20 Q0 40 30 20' stroke='#6B4A3A' stroke-width='4' fill='none'/>")
QM = f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='70' fill='#FFD27A' {S} stroke-width='4'>?</text>"
ROOSTER = (f"<ellipse rx='44' ry='34' fill='#F4F1FF' {S} stroke-width='6'/>"
           f"<path d='M-40 -10 Q-80 -60 -60 10 Z' fill='#FF6B6B' {S} stroke-width='5'/>"
           f"<circle cx='34' cy='-40' r='20' fill='#F4F1FF' {S} stroke-width='6'/>"
           f"<path d='M24 -60 Q30 -80 38 -62 Q46 -80 50 -58' fill='#FF6B6B' {S} stroke-width='4'/>"
           f"<path d='M52 -42 L68 -36 L52 -30 Z' fill='#FFB547' {S} stroke-width='3'/><circle cx='40' cy='-44' r='4' fill='{INK}'/>"
           f"<path d='M-10 32 L-10 60 M14 32 L14 60' stroke='#FFB547' stroke-width='6'/>")
THERMO = (f"<rect x='-26' y='-220' width='52' height='250' rx='26' fill='#F4F1FF' {S} stroke-width='7'/>"
          f"<circle cx='0' cy='50' r='46' fill='#FF6B6B' {S} stroke-width='7'/>"
          + "".join(f"<rect x='10' y='{-190+k*40}' width='14' height='5' fill='{INK}'/>" for k in range(6)))
MERCURY = "<rect x='-12' y='-200' width='24' height='240' rx='12' fill='#FF6B6B'/>"
SNOWCAP = f"<path d='M-140 0 L0 -230 L140 0 Z' fill='#7A748C' {S} stroke-width='7' stroke-linejoin='round'/>"
CAP = f"<path d='M-62 -128 L0 -230 L62 -128 Q40 -110 20 -128 Q0 -104 -20 -128 Q-40 -110 -62 -128 Z' fill='#F4F1FF' {S} stroke-width='5' stroke-linejoin='round'/>"
DROP = "<path d='M0 -14 Q10 2 0 10 Q-10 2 0 -14 Z' fill='#7FD1FF' stroke='#141218' stroke-width='3'/>"
ICECLIFF = (f"<path d='M-300 0 L-300 -260 L60 -260 L90 -200 L70 -150 L110 -90 L90 0 Z' fill='#DFF4FF' {S} stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-260 -200 L-120 -200 M-200 -140 L-20 -140 M-240 -80 L40 -80' stroke='#9FD0F0' stroke-width='6'/>")
CHUNK = f"<path d='M-34 -30 L30 -36 L40 20 L-26 30 Z' fill='#DFF4FF' {S} stroke-width='5' stroke-linejoin='round'/>"
OCEAN = "<rect x='-400' y='0' width='800' height='400' fill='#3F7FD9' stroke='#141218' stroke-width='6'/><path d='M-400 6 Q-370 -8 -340 6 T-280 6 T-220 6 T-160 6 T-100 6 T-40 6 T20 6 T80 6 T140 6 T200 6 T260 6 T320 6 T380 6' stroke='#BFE3FF' stroke-width='5' fill='none'/>"
STEAM = (f"<path d='M0 0 Q-20 -40 0 -80 Q20 -120 0 -160' stroke='#F4F1FF' stroke-width='16' fill='none' stroke-linecap='round' opacity='0.8'/>")
VENUS = (f"<circle r='150' fill='#E8B860' {S} stroke-width='8'/>"
         f"<path d='M-140 -40 Q0 -80 140 -40 M-148 20 Q0 -20 148 20 M-130 80 Q0 50 130 80' stroke='#C98B2A' stroke-width='14' fill='none' opacity='0.8'/>"
         "<circle r='190' fill='#FFB547' opacity='0.12'/>")
LEADBAR = (f"<path d='M-60 -20 L60 -20 L74 20 L-74 20 Z' fill='#9A98A8' {S} stroke-width='5' stroke-linejoin='round'/>"
           f"<text x='0' y='10' text-anchor='middle' {FONT} font-size='22' fill='{INK}'>LEAD</text>")
PUDDLE = f"<ellipse rx='90' ry='16' fill='#9A98A8' {S} stroke-width='5'/>"
SHADE = (f"<rect x='-150' y='-150' width='300' height='300' rx='14' fill='#2A2440' {S} stroke-width='8'/>"
         + "".join(f"<path d='M{-150+i*60} -150 L{-150+i*60} 150' stroke='#5A5378' stroke-width='4'/>" for i in range(1, 5))
         + "".join(f"<path d='M-150 {-150+i*60} L150 {-150+i*60}' stroke='#5A5378' stroke-width='4'/>" for i in range(1, 5)))
ROCKET = (f"<path d='M0 -40 Q16 -20 14 20 L-14 20 Q-16 -20 0 -40 Z' fill='#F4F1FF' {S} stroke-width='4'/>"
          f"<path d='M-14 20 L-24 34 L-10 26 M14 20 L24 34 L10 26' fill='#FF6B6B' {S} stroke-width='3'/>"
          "<path d='M-6 28 Q0 50 6 28 Z' fill='#FFB547'/>")
GIANT = (f"<circle r='120' fill='#C98B5A' {S} stroke-width='8'/>"
         f"<path d='M-116 -30 Q0 -60 116 -30 M-120 20 Q0 -6 120 20 M-104 64 Q0 44 104 64' stroke='#8C5A3A' stroke-width='12' fill='none' opacity='0.8'/>")
MTNS = "<path d='M0 800 L90 640 L170 740 L270 600 L380 730 L460 650 L540 760 L540 960 L0 960 Z' fill='#2E2A44' stroke='#141218' stroke-width='6'/>"


def O(id, x, y, svg, **kw):
    d = {"id": id, "x": x, "y": y, "svg": svg}
    d.update(kw)
    return d


def two_suns(prefix, b_at=None, b_hide=False):
    b = O(prefix + "b", 400, 360, SUN_B, scale=0.9, anim={"spin": -8, "pulse": 0.04, "period": 1.6})
    if b_hide:
        b.update({"opacity": 0, "scale": 0.2})
        b["keys"] = [{"at": b_at, "opacity": 1, "scale": 0.9, "dur": 0.6, "ease": "back"}]
    return [O(prefix + "a", 140, 300, SUN_A, scale=0.9, anim={"spin": 8, "pulse": 0.04, "period": 1.4}), b]


scenes = []
# 1 opening: two suns over Earth
scenes.append({"bg": "space", "camera": "pull", "fx": ["stars", {"type": "rays", "x": 270, "y": 330, "spin": 6, "opacity": 0.14, "color": "#FFD27A"}],
               "objects": two_suns("o") + [O("earth", 270, 820, EARTH, scale=1.6, anim={"spin": 4})]})
# 2 second sun rises over the hills
scenes.append({"start": "A second sun", "bg": "dusk", "camera": "tilt_up", "from_y": 640, "to_y": 480, "zoom": 1.25, "transition": "cut",
               "fx": [{"type": "rays", "x": 380, "y": 520, "spin": 5, "opacity": 0.16, "color": "#FFB547"}, {"type": "clouds", "speed": 0.8, "opacity": 0.5}],
               "objects": [O("s1", 150, 470, SUN_S, scale=1.4, anim={"spin": 10}),
                           O("s2", 390, 900, SUN_SB, scale=1.4, anim={"spin": -10}, keys=[{"at": "rising every morning", "y": 520, "dur": 2.4, "ease": "out"}])]})
# 3 eight minutes of light travel
scenes.append({"start": "At first, nobody", "bg": "void", "camera": "static", "transition": "whip",
               "fx": ["stars"],
               "objects": [O("bs", 90, 420, SUN_B, scale=0.7, anim={"spin": 10, "pulse": 0.05, "period": 1.2}),
                           O("be", 450, 700, EARTH, scale=0.45, anim={"spin": 6}),
                           O("ph", 150, 460, PHOTON, rot=36, keys=[{"at": "sunlight takes", "x": 400, "y": 665, "dur": 3.2, "ease": "linear"}])]})
# 4 two shadows
scenes.append({"start": "Then the sky lights up", "bg": "city_day", "camera": "reveal", "focus": "hero", "zoom": 2.0, "transition": "flash",
               "fx": [{"type": "rays", "x": 270, "y": 200, "spin": 8, "opacity": 0.18, "color": "#FFE9A8"}],
               "props": (f"<path d='M262 812 L70 870 L110 886 L282 816 Z' fill='{INK}' opacity='0.6'/>"
                         f"<path d='M278 812 L470 866 L430 884 L258 816 Z' fill='{INK}' opacity='0.6'/>"),
               "actors": [{"id": "hero", "char": "hero", "x": 270, "y": 812, "scale": 1.3, "pose": "idle", "face": "neutral", "shadow": False,
                           "keys": [{"at": "looks down", "face": "shocked", "look": 0.6, "dur": 0.15}, {"at": "two shadows", "pose": "point", "face": "happy", "dur": 0.2}]}]})
# 5 best day... scare
scenes.append({"start": "It looks like the best", "bg": "day_park", "camera": "closeup", "focus": "hero", "zoom": 2.3, "transition": "cut",
               "fx": [{"type": "confetti", "n": 24}],
               "actors": [{"id": "hero", "char": "hero", "x": 250, "y": 815, "scale": 1.3, "pose": "cheer", "face": "happy",
                           "keys": [{"at": "should scare you", "pose": "think", "face": "worried", "dur": 0.4}]}]})
# 6 solar panels, double power
scenes.append({"start": "In your town", "bg": "city_day", "camera": "pan_right", "transition": "whip",
               "fx": [{"type": "pulse", "x": 270, "y": 640, "r": 60, "period": 0.9, "color": "#C8FF4D"}],
               "objects": [O(f"pn{i}", 100 + i * 170, 780, PANEL, scale=1.1) for i in range(3)]
               + [O(f"bo{i}", 100 + i * 170, 640, BOLT, scale=0.2, opacity=0, front=True, anim={"bob": 8, "period": 0.5 + i * 0.1},
                    keys=[{"at": "double the power", "opacity": 1, "scale": 1.2, "dur": 0.3, "ease": "back"}]) for i in range(3)]})
# 7 packed beach
scenes.append({"start": "beaches are packed", "bg": "sky", "camera": "push", "transition": "cut",
               "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.7}], "props": SEA,
               "objects": [O("um1", 140, 800, UMBRELLA), O("um2", 400, 810, UMBRELLA, scale=0.9)],
               "actors": [{"id": "x1", "char": "extra", "shirt": "#FF8FB1", "x": 220, "y": 815, "scale": 1.0, "pose": "cheer", "face": "happy",
                           "keys": [{"at": "beaches are packed+0.3", "pose": "jump", "lift": 30, "dur": 0.3}, {"at": "night shrinks", "lift": 0, "pose": "idle", "dur": 0.3}]},
                          {"id": "x2", "char": "extra", "shirt": "#7FD1FF", "x": 320, "y": 820, "scale": 1.0, "flip": True, "pose": "wave", "face": "happy"}]})
# 8 night shrinks: clock spinning
scenes.append({"start": "and night shrinks", "bg": "cool_interior", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.3, "transition": "zoom",
               "fx": [{"type": "dust", "n": 16, "speed": 0.4}],
               "objects": [O("clk", 270, 560, CLOCK, scale=1.3), O("hand", 270, 560, HAND, scale=1.3, front=True, anim={"spin": 140})]})
# 9 painted black windows
scenes.append({"start": "Cities paint", "bg": "night_city", "camera": "tilt_up", "from_y": 700, "to_y": 520, "zoom": 1.3, "transition": "cut",
               "fx": ["stars", {"type": "rays", "x": 460, "y": 300, "spin": 6, "opacity": 0.1, "color": "#FFB547"}],
               "objects": [O("t1", 130, 830, tower(150, 420)), O("t2", 330, 830, tower(170, 480)),
                           O("t1b", 130, 830, tower(150, 420, False), opacity=0, keys=[{"at": "windows black", "opacity": 1, "dur": 0.6}]),
                           O("t2b", 330, 830, tower(170, 480, False), opacity=0, keys=[{"at": "windows black+0.3", "opacity": 1, "dur": 0.6}])]})
# 10 confused owl and rooster
scenes.append({"start": "and owls", "bg": "forest", "camera": "push", "transition": "whip", "whip_dir": "left",
               "fx": [{"type": "dust", "n": 18, "speed": 0.4, "color": "#FFE9A8"}],
               "props": f"<rect x='40' y='620' width='300' height='22' rx='10' fill='#6B4A3A' {S} stroke-width='5'/>",
               "objects": [O("owl", 170, 560, OWL, scale=1.3, anim={"sway": 18, "period": 0.9}),
                           O("qm", 250, 450, QM, anim={"bob": 8, "period": 0.8}),
                           O("roo", 600, 760, ROOSTER, scale=1.1, anim={"bob": 6, "period": 0.4},
                             keys=[{"at": "and roosters", "x": 380, "dur": 0.6, "ease": "out"}])]})
# 11 whole planet heating
scenes.append({"start": "Then the whole planet", "bg": "earth_orbit", "camera": "pull", "transition": "flash",
               "fx": ["stars", {"type": "pulse", "x": 270, "y": 560, "r": 150, "period": 1.6, "color": "#FF8F5A"}],
               "objects": [O("pe", 270, 560, EARTH, scale=1.4, anim={"spin": 5}),
                           O("peh", 270, 560, EARTH_HOT, scale=1.4, opacity=0, anim={"spin": 5}, keys=[{"at": "twice the sunshine", "opacity": 0.85, "dur": 2.0}]),
                           O("pa", 70, 260, SUN_S, anim={"spin": 10}), O("pb", 470, 300, SUN_SB, anim={"spin": -10})]})
# 12 heat records: thermometer in desert
scenes.append({"start": "Summer afternoons", "bg": "desert", "camera": "push", "transition": "cut",
               "fx": [{"type": "embers", "n": 30, "speed": 1.0, "color": "#FFB547"}],
               "objects": [O("th", 270, 640, THERMO, scale=1.0),
                           O("hg", 270, 640, MERCURY, scale=1.0, keys=[{"at": "Summer afternoons", "y": 760, "dur": 0.01}, {"at": "break heat records", "y": 640, "dur": 1.0, "ease": "out", "sfx": "riser"}])]})
# 13 snow melting
scenes.append({"start": "snow on the mountains", "bg": "snow", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.3, "transition": "whip",
               "fx": [{"type": "rain", "n": 20, "speed": 0.6, "color": "#7FD1FF"}],
               "objects": [O("mt", 270, 810, SNOWCAP, scale=1.4), O("cap", 270, 810, CAP, scale=1.4, keys=[{"at": "melts in weeks", "opacity": 0, "dur": 1.6}])]
               + [O(f"dr{i}", 200 + i * 50, 690, DROP, scale=1.2, front=True, anim={"drift": [0, 40], "period": 1}) for i in range(3)]})
# 14 Greenland ice sheet calving, sea rising
scenes.append({"start": "the giant ice sheet", "bg": "sky", "camera": "pan_left", "transition": "cut",
               "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.6}],
               "objects": [O("cliff", 330, 760, ICECLIFF, scale=1.0),
                           O("ch1", 420, 560, CHUNK, scale=1.2, keys=[{"at": "drip into the sea", "y": 790, "x": 460, "rot": 40, "dur": 0.8, "ease": "in", "sfx": "thud"}]),
                           O("ch2", 400, 640, CHUNK, scale=0.9, keys=[{"at": "drip into the sea+0.6", "y": 800, "x": 440, "rot": -30, "dur": 0.7, "ease": "in"}]),
                           O("sea", 270, 780, OCEAN, front=True, anim={"bob": 4, "period": 1.5}, keys=[{"at": "raise the oceans", "y": 700, "dur": 2.4, "ease": "inout"}])]})
# 15 steam: the danger
scenes.append({"start": "And then comes the danger", "bg": "dusk", "camera": "drift", "transition": "zoom",
               "fx": [{"type": "alarm", "period": 1.2}, {"type": "embers", "n": 14, "speed": 0.6, "color": "#FFB547"}],
               "objects": [O("oc", 270, 760, OCEAN, anim={"bob": 5, "period": 1.2})]
               + [O(f"st{i}", 100 + i * 85, 750, STEAM, scale=1.3, opacity=0, anim={"sway": 10, "bob": 10, "period": 1.2 + i * 0.2},
                    keys=[{"at": "steam", "opacity": 0.9, "dur": 0.4 + i * 0.1}]) for i in range(5)]})
# 16 blanket around Earth
scenes.append({"start": "Hot oceans breathe", "bg": "earth_orbit", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.25, "transition": "cut",
               "fx": ["stars", {"type": "pulse", "x": 270, "y": 560, "r": 170, "period": 1.2, "color": "#FF6B6B"}],
               "objects": [O("be2", 270, 560, EARTH_HOT, scale=1.2, anim={"spin": 6}),
                           O("bl", 270, 560, BLANKET, scale=0.6, opacity=0, front=True, anim={"spin": 20},
                             keys=[{"at": "like a thick blanket", "opacity": 1, "scale": 1.0, "dur": 1.0, "ease": "out"}, {"at": "More steam", "scale": 1.15, "dur": 1.5}])]})
# 17 Venus
scenes.append({"start": "We already know", "bg": "space", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.2, "transition": "whip",
               "fx": ["stars", {"type": "rays", "x": 270, "y": 560, "spin": 6, "opacity": 0.14, "color": "#FFB547"}],
               "objects": [O("ven", 270, 560, VENUS, scale=1.2, anim={"spin": 3}),
                           O("lead", 270, 760, LEADBAR, scale=1.2, opacity=0, front=True,
                             keys=[{"at": "its surface", "opacity": 1, "dur": 0.3}, {"at": "melt lead", "scale": 0.1, "opacity": 0, "dur": 0.7}]),
                           O("pud", 270, 790, PUDDLE, scale=0.1, opacity=0, front=True, keys=[{"at": "melt lead+0.3", "scale": 1.2, "opacity": 1, "dur": 0.6}])]})
# 18 sunshade
scenes.append({"start": "So every country", "bg": "earth_orbit", "camera": "pull", "transition": "cut",
               "fx": ["stars"],
               "objects": [O("ssb", 330, 420, SUN_B, scale=0.8, anim={"spin": -8, "pulse": 0.04, "period": 1.6}),
                           O("shade", 330, 420, SHADE, scale=0.15, rot=-20, front=True,
                             keys=[{"at": "a sunshade in space", "scale": 0.7, "rot": 0, "dur": 1.0, "ease": "out", "sfx": "thud"},
                                   {"at": "wider than the whole", "scale": 1.0, "dur": 0.8}]),
                           O("rk", 90, 760, ROCKET, scale=1.4, front=True, rot=30, keys=[{"at": "works together", "x": 300, "y": 470, "dur": 2.4, "ease": "in"}, {"at": "a sunshade in space", "opacity": 0, "dur": 0.2}])]})
# 19 first night: stars
scenes.append({"start": "And one evening", "bg": "forest", "camera": "tilt_up", "from_y": 620, "to_y": 450, "zoom": 1.3, "transition": "flash",
               "fx": [{"type": "stars", "n": 160}],
               "actors": [{"id": "hero", "char": "hero", "x": 170, "y": 818, "scale": 0.8, "pose": "walk_a", "face": "happy", "look": -0.6,
                           "keys": [{"at": "walks outside", "x": 260, "dur": 1.4, "cycle": "walk"}, {"at": "to see the stars", "cycle": None, "pose": "reach_up", "face": "happy"}]},
                          {"id": "x3", "char": "extra", "shirt": "#FFB547", "x": 360, "y": 822, "scale": 0.7, "pose": "point", "face": "happy", "flip": True}]})
# 20 binary stars
scenes.append({"start": "Here's the strange part", "bg": "void", "camera": "static", "transition": "zoom",
               "fx": ["stars"],
               "objects": [O(f"pr{i}", x, y, f"<g transform='translate(-34 0)'>{SUN_S}</g><g transform='translate(34 0)'>{SUN_SB}</g>", scale=0.45, anim={"spin": 60 + i * 12})
                           for i, (x, y) in enumerate([(130, 520), (400, 480), (270, 700), (110, 760), (430, 740)])]})
# 21 Kepler-16b
scenes.append({"start": "In 2011", "bg": "void", "camera": "reveal", "cx": 270, "cy": 640, "zoom": 2.0, "transition": "cut",
               "fx": ["stars", {"type": "rays", "x": 270, "y": 420, "spin": 8, "opacity": 0.12}],
               "objects": [O("ka", 150, 430, SUN_S, scale=1.2, anim={"spin": 10, "bob": 10, "period": 2.4}), O("kb", 400, 400, SUN_SB, scale=0.9, anim={"spin": -12, "bob": 12, "period": 2.0}),
                           O("kp", 270, 680, GIANT, scale=1.0, anim={"spin": 3})]})
# 22 loop: one sun, then two
scenes.append({"start": "What if we only", "bg": "space", "camera": "push", "transition": "flash",
               "fx": ["stars", {"type": "rays", "x": 270, "y": 330, "spin": 6, "opacity": 0.14, "color": "#FFD27A"}],
               "objects": two_suns("l", "one sun+0.3", True) + [O("earth2", 270, 820, EARTH, scale=1.6, anim={"spin": 4})]})

ep.update({
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/ominosity.mp3", "at": "Then the whole planet"},
              {"track": "music/destiny.mp3", "at": "So every country"}],
    "music_db_below_voice": 20,
    "thumbnail": "two shadows",
    "accent": "#FFD27A",
    "show_ep": False,
    "highlights": {"two suns": "amber", "eight minutes": "green", "twice the sunshine": "amber", "steam": "red", "melt lead": "amber"},
    "hud": [
        {"type": "title", "at": 0.05, "until": "A second sun", "small": "WHAT IF EARTH HAD", "text": "TWO SUNS?", "color": "#FFD27A", "top": 150},
        {"type": "title", "at": "about eight minutes", "until": "Then the sky", "small": "SUNLIGHT'S TRIP TO EARTH", "text": "8 MINUTES", "color": "#C8FF4D", "size": 70, "captions": True},
        {"type": "title", "at": "about seven meters", "until": "And then comes", "small": "GREENLAND'S ICE", "text": "+7 METERS", "sub": "OF SEA LEVEL", "color": "#7FD1FF", "size": 76},
        {"type": "title", "at": "steam", "until": "Hot oceans", "text": "STEAM.", "color": "#FF6B6B", "size": 110, "sfx": "thud"},
        {"type": "title", "at": "melt lead", "until": "So every country", "small": "VENUS", "text": "MELTS LEAD", "sub": "ABOUT 465 °C", "color": "#FFB547", "size": 70},
        {"type": "title", "at": "About half", "until": "In 2011", "small": "SUN-LIKE STARS", "text": "1 IN 2", "sub": "HAVE A PARTNER STAR", "color": "#C8FF4D", "size": 84, "captions": True},
    ],
    "shakes": [{"at": "Then the sky lights up", "amp": 10, "dur": 0.4}, {"at": "steam", "amp": 14, "dur": 0.5}, {"at": "melt lead", "amp": 10, "dur": 0.4}],
    "flashes": [{"at": "Then the sky lights up", "dur": 0.18, "color": "#FFF3B0"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
