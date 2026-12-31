import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
S = f"stroke='{INK}'"
SEA = "#2F7FE0"


def O(id, x, y, svg, **kw):
    d = {"id": id, "x": x, "y": y, "svg": svg}
    d.update(kw)
    return d


def hero(x, y, scale=1.0, **kw):
    d = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


# ---------- props ----------
ANT = (f"<path d='M-120 -10 Q-130 -70 -80 -95 Q-30 -125 20 -110 Q60 -130 100 -95 Q140 -60 128 -5 "
       f"Q140 50 95 80 Q50 110 0 100 Q-30 120 -60 95 Q-110 80 -118 40 Q-150 30 -120 -10 Z' fill='#F4FBFF' {S} stroke-width='7'/>"
       f"<path d='M-80 -95 Q-110 -130 -150 -150 Q-140 -128 -112 -100' fill='#F4FBFF' {S} stroke-width='6'/>"
       f"<path d='M-40 -40 Q0 -60 50 -30 M-60 30 Q-10 10 40 50' stroke='#BFE3FF' stroke-width='6' fill='none' stroke-linecap='round'/>")
ANT_ROCK = (f"<circle r='185' fill='#7FD1FF' opacity='0.18'/><circle r='165' fill='#1F5FB0' {S} stroke-width='7'/><path d='M-40 -100 Q20 -120 100 -90 Q140 -50 125 0 Q135 50 90 78 Q40 104 -10 92 Q-30 60 -20 20 Q-40 -30 -40 -100 Z' fill='#8A7A6A' {S} stroke-width='6'/>"
            + "".join(f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r*0.7}' fill='#8A7A6A' {S} stroke-width='4'/>"
                      for x, y, r in ((-70, -60, 16), (-95, -10, 12), (-75, 30, 18), (-105, 55, 10), (-50, 70, 12), (-130, -120, 9), (-110, -95, 8))))


def earth(r=110, cap=True):
    s = (f"<circle r='{r*1.25}' fill='#7FD1FF' opacity='0.15'/><circle r='{r}' fill='#4F9BFF' {S} stroke-width='7'/>"
         f"<path d='M{-r*0.6} {-r*0.4} Q{-r*0.2} {-r*0.75} {r*0.15} {-r*0.45} Q{r*0.05} {-r*0.1} {-r*0.3} {-r*0.05} Z' fill='#5BBF6A' {S} stroke-width='5'/>"
         f"<path d='M{r*0.2} {r*0.05} Q{r*0.7} {-r*0.05} {r*0.6} {r*0.45} Q{r*0.25} {r*0.6} {r*0.1} {r*0.35} Z' fill='#5BBF6A' {S} stroke-width='5'/>")
    if cap:
        s += f"<path d='M{-r*0.62} {r*0.78} Q0 {r*0.6} {r*0.62} {r*0.78} Q0 {r*1.05} {-r*0.62} {r*0.78} Z' fill='#F4FBFF' {S} stroke-width='5'/>"
    return s


ICEWALL = (f"<path d='M-300 0 L-300 -420 L-220 -440 L-140 -415 L-40 -450 L60 -420 L160 -455 L300 -425 L300 0 Z' fill='#DDF3FF' {S} stroke-width='8' stroke-linejoin='round'/>"
           f"<path d='M-200 -380 L-180 -60 M-60 -400 L-80 -150 M90 -390 L110 -40 M220 -400 L200 -200' stroke='#9FD4F5' stroke-width='8' stroke-linecap='round'/>"
           f"<path d='M-300 -300 L300 -300 M-300 -150 L300 -150' stroke='#BFE3FF' stroke-width='4' opacity='0.8'/>")
DROP = ("<defs><clipPath id='dropc'><path d='M0 -150 Q90 -30 90 40 Q90 130 0 130 Q-90 130 -90 40 Q-90 -30 0 -150 Z'/></clipPath></defs>"
        "<path d='M0 -150 Q90 -30 90 40 Q90 130 0 130 Q-90 130 -90 40 Q-90 -30 0 -150 Z' fill='#E8F6FF'/>"
        f"<rect x='-100' y='-62' width='200' height='200' fill='{SEA}' clip-path='url(#dropc)'/>"
        f"<path d='M0 -150 Q90 -30 90 40 Q90 130 0 130 Q-90 130 -90 40 Q-90 -30 0 -150 Z' fill='none' {S} stroke-width='8'/>"
        "<path d='M-50 20 Q-50 -10 -30 -40' stroke='#FFFFFF' stroke-width='9' fill='none' stroke-linecap='round' opacity='0.8'/>")
BED = (f"<rect x='40' y='700' width='300' height='70' rx='14' fill='#7A5BD5' {S} stroke-width='6'/>"
       f"<rect x='30' y='640' width='26' height='150' rx='8' fill='#6B4A3A' {S} stroke-width='5'/>"
       f"<rect x='60' y='676' width='80' height='34' rx='14' fill='#F4F1FF' {S} stroke-width='5'/>")


def water(w=700, h=900, op=0.75):
    return (f"<rect x='{-w/2}' y='0' width='{w}' height='{h}' fill='{SEA}' opacity='{op}'/>"
            f"<path d='M{-w/2} 0 " + " ".join(f"Q{-w/2+i*60+30} -14 {-w/2+(i+1)*60} 0" for i in range(int(w/60)+1)) + "' fill='none' stroke='#BFE9FF' stroke-width='6'/>")


def tower(floors=20, fh=20, w=110):
    h = floors * fh
    s = f"<rect x='{-w/2}' y='{-h}' width='{w}' height='{h}' fill='#B8C2D8' {S} stroke-width='6'/>"
    for f in range(floors):
        y = -h + f * fh + 5
        s += "".join(f"<rect x='{x}' y='{y}' width='16' height='10' fill='#FFE9A8'/>" for x in range(int(-w/2)+12, int(w/2)-14, 26))
    return s


HOUSE = (f"<rect x='-90' y='-120' width='180' height='120' fill='#F4E3C8' {S} stroke-width='6'/>"
         f"<path d='M-110 -116 L0 -200 L110 -116 Z' fill='#C9503A' {S} stroke-width='6' stroke-linejoin='round'/>"
         f"<rect x='-22' y='-74' width='44' height='74' fill='#6B4A3A' {S} stroke-width='5'/><circle cx='12' cy='-36' r='4' fill='#FFD27A'/>"
         f"<rect x='-72' y='-96' width='36' height='32' fill='#FFE9A8' {S} stroke-width='4'/><rect x='38' y='-96' width='36' height='32' fill='#FFE9A8' {S} stroke-width='4'/>")
WINDMILL = (f"<path d='M-30 0 L-20 -170 L20 -170 L30 0 Z' fill='#3F6F80' {S} stroke-width='5'/>"
            f"<g transform='translate(0 -170)'>" + "".join(f"<rect x='-8' y='-110' width='16' height='110' fill='#5F8F9F' {S} stroke-width='4' transform='rotate({a})'/>" for a in (20, 110, 200, 290)) + "</g>")
PEARL = (f"<path d='M-6 0 L-6 -300 L6 -300 L6 0 Z' fill='#3F6F80' {S} stroke-width='4'/>"
         f"<circle cy='-90' r='34' fill='#5F8F9F' {S} stroke-width='5'/><circle cy='-220' r='24' fill='#5F8F9F' {S} stroke-width='5'/><path d='M0 -300 L0 -350' stroke='{INK}' stroke-width='5'/>")
SUNK = "".join(f"<rect x='{x}' y='{820-h}' width='{w}' height='{h}' fill='#2E5F70' {S} stroke-width='5' opacity='0.95'/>" for x, w, h in ((20, 80, 260), (300, 70, 200), (380, 110, 330)))
FISH = f"<path d='M-26 0 Q0 -18 22 0 Q0 18 -26 0 Z M22 0 L36 -12 L36 12 Z' fill='#FFB547' {S} stroke-width='4'/><circle cx='-12' cy='-3' r='3' fill='{INK}'/>"
FLORIDA = (f"<path d='M-200 -150 L120 -150 L120 -120 Q60 -110 40 -60 Q60 20 90 80 Q110 140 70 170 Q30 150 10 100 Q-20 40 -30 -40 Q-60 -100 -200 -100 Z' fill='#E8D29A' {S} stroke-width='7' stroke-linejoin='round'/>"
           f"<circle cx='60' cy='110' r='6' fill='#FF6B6B'/><circle cx='-20' cy='-20' r='6' fill='#FF6B6B'/>")
MAPSEA = f"<rect x='40' y='380' width='460' height='420' rx='18' fill='#2F7FE0' {S} stroke-width='7'/>"
ARROW = f"<path d='M-60 -14 L30 -14 L30 -40 L80 0 L30 40 L30 14 L-60 14 Z' fill='#C8FF4D' {S} stroke-width='6' stroke-linejoin='round'/>"
BULGE = f"<ellipse rx='150' ry='175' fill='#7FD1FF' opacity='0.35' {S} stroke-width='3'/>"
ICECAP = f"<path d='M-80 0 Q0 -36 80 0 Q0 40 -80 0 Z' fill='#F4FBFF' {S} stroke-width='6'/>"
CLOCK = (f"<circle r='130' fill='#F4F1FF' {S} stroke-width='9'/><circle r='118' fill='none' stroke='#BFB8D8' stroke-width='3'/>"
         + "".join(f"<rect x='-4' y='-112' width='8' height='22' fill='{INK}' transform='rotate({a})'/>" for a in range(0, 360, 30)))
HAND = f"<rect x='-5' y='-100' width='10' height='100' rx='5' fill='#FF6B6B' {S} stroke-width='3'/>"
HAND2 = f"<rect x='-7' y='-62' width='14' height='62' rx='6' fill='{INK}'/>"
RINK = "<ellipse cx='270' cy='815' rx='330' ry='70' fill='#DDF3FF' stroke='#9FD4F5' stroke-width='6'/>"
ISLANDS = (f"<rect x='-60' y='640' width='660' height='400' fill='{SEA}'/>")


def isle(w, h):
    return (f"<path d='M{-w} 0 Q{-w*0.6} {-h} 0 {-h} Q{w*0.6} {-h} {w} 0 Z' fill='#8A7A6A' {S} stroke-width='5'/>"
            f"<path d='M{-w*0.5} {-h*0.75} Q0 {-h*1.15} {w*0.5} {-h*0.75}' fill='#F4FBFF' {S} stroke-width='4'/>")


ROCKSLAB = (f"<path d='M-320 0 L-320 -40 Q-160 -40 -120 -40 Q0 40 120 -40 L320 -40 L320 260 L-320 260 Z' fill='#8A6A52' {S} stroke-width='7'/>"
            f"<path d='M-320 60 Q0 120 320 60' stroke='#6B4E3A' stroke-width='6' fill='none'/>")
ICEBLOCK = (f"<path d='M-140 -220 L140 -220 L150 -40 Q0 40 -150 -40 Z' fill='#DDF3FF' {S} stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-60 -180 L-70 -60 M40 -200 L50 -80' stroke='#9FD4F5' stroke-width='6'/>")
LAND = (f"<path d='M-200 0 Q-120 -120 -20 -110 Q60 -170 140 -90 Q190 -50 210 0 Z' fill='#8A7A6A' {S} stroke-width='7'/>"
        f"<path d='M-100 -90 Q-40 -130 0 -112 Q60 -160 120 -100' fill='none' stroke='#F4FBFF' stroke-width='10' stroke-linecap='round'/>")
DOWN = f"<path d='M-14 -40 L14 -40 L14 0 L32 0 L0 36 L-32 0 L-14 0 Z' fill='#FF6B6B' {S} stroke-width='5'/>"
UP = f"<path d='M-14 40 L14 40 L14 0 L32 0 L0 -36 L-32 0 L-14 0 Z' fill='#C8FF4D' {S} stroke-width='5'/>"

scenes = []
# 1 hook: Antarctica from space, starting to melt
HOOK = dict(bg="earth_orbit", fx=["stars", {"type": "pulse", "x": 270, "y": 560, "r": 150, "period": 1.6, "color": "#BFE3FF"}])
scenes.append({**HOOK, "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.25,
               "objects": [O("rk1", 270, 560, ANT_ROCK, scale=1.3),
                           O("an1", 270, 560, ANT, scale=1.3, anim={"spin": 4},
                             keys=[{"at": "melted overnight", "opacity": 0.35, "scale": 1.15, "dur": 2.0}])]})
# 2 the ice wall, five km thick, tiny hero for scale
scenes.append({"start": "That ice is almost", "bg": "snow", "camera": "tilt_up", "from_y": 760, "to_y": 450, "zoom": 1.3, "transition": "cut",
               "fx": [{"type": "snow", "n": 30}],
               "objects": [O("wall", 270, 830, ICEWALL, scale=1.0)],
               "actors": [hero(120, 815, 0.35, pose="walk_a", face="shocked", look=0.8,
                               keys=[{"at": "That ice is almost", "x": 200, "dur": 3.0, "cycle": "walk"}])]})
# 3 the water drop: 70% of fresh water
scenes.append({"start": "and it holds about", "bg": "void", "camera": "push", "transition": "zoom",
               "fx": [{"type": "bubbles", "n": 16, "speed": 0.6}],
               "objects": [O("drop", 270, 580, DROP, scale=1.3, anim={"bob": 8, "period": 1.6})]})
# 4 you wake up, the room floods
scenes.append({"start": "So when you wake up", "bg": "warm_interior", "camera": "static", "transition": "cut",
               "props": BED, "fx": [{"type": "bubbles", "n": 10, "speed": 0.5}],
               "objects": [O("w4", 270, 980, water(), front=True, anim={"bob": 6, "period": 1.2},
                             keys=[{"at": "the sea is fifty-eight", "y": 740, "dur": 1.6, "ease": "out", "sfx": "whoosh"}])],
               "actors": [hero(190, 700, 1.0, pose="idle", face="neutral", rot=-90, shadow=False,
                               keys=[{"at": "So when you wake up+0.3", "rot": 0, "pose": "sit", "dur": 0.4},
                                     {"at": "the sea is fifty-eight", "pose": "stand", "face": "shocked", "dur": 0.15}])]})
# 5 a twenty-story building, water climbs to the top
scenes.append({"start": "That's a twenty-story", "bg": "city_day", "camera": "tilt_up", "from_y": 700, "to_y": 470, "zoom": 1.3, "transition": "whip",
               "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.5}],
               "objects": [O("tw5", 270, 815, tower(), scale=1.0),
                           O("w5", 270, 980, water(), front=True, anim={"bob": 5, "period": 1.0},
                             keys=[{"at": "That's a twenty-story", "y": 400, "dur": 3.2, "ease": "inout"}])]})
# 6 underwater cities
scenes.append({"start": "Amsterdam, Venice", "bg": "underwater", "camera": "pan_right", "transition": "cut",
               "props": SUNK, "fx": [{"type": "bubbles", "n": 24, "speed": 0.8}],
               "objects": [O("wm", 170, 820, WINDMILL, scale=0.9, anim={"sway": 2, "period": 2.5}),
                           O("pt", 330, 820, PEARL, scale=0.9),
                           O("f1", -40, 520, FISH, keys=[{"at": "Amsterdam, Venice", "x": 600, "dur": 5.0, "ease": "linear"}], anim={"bob": 6, "period": 0.7}),
                           O("f2", 600, 640, FISH, scale=0.8, flip=True, rot=180, keys=[{"at": "Amsterdam, Venice+0.5", "x": -60, "dur": 5.0, "ease": "linear"}])]})
# 7 Florida disappears off the map
scenes.append({"start": "and most of Florida", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 590, "zoom": 1.2, "transition": "cut",
               "props": MAPSEA, "fx": [{"type": "pulse", "x": 300, "y": 600, "r": 110, "period": 1.2, "color": "#BFE9FF"}],
               "objects": [O("fl", 300, 590, FLORIDA, scale=1.0, keys=[{"at": "most of Florida is gone", "opacity": 0.12, "scale": 0.85, "dur": 1.6}])]})
# 8 the sea at your front door
scenes.append({"start": "Hundreds of millions", "bg": "day_park", "camera": "pull", "transition": "cut",
               "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5}],
               "objects": [O("hs8", 300, 790, HOUSE, scale=1.1),
                           O("w8", 270, 770, water(op=0.8), front=True, anim={"bob": 7, "period": 1.1})],
               "actors": [hero(300, 790, 1.0, pose="idle", face="shocked", look=-0.4,
                               keys=[{"at": "at their front door", "pose": "facepalm", "face": "worried", "dur": 0.3}])]})
# 9 the part nobody expects: Earth reveal
scenes.append({"start": "But here's the part", "bg": "space", "camera": "reveal", "cx": 270, "cy": 650, "zoom": 2.2, "transition": "flash",
               "fx": ["stars", {"type": "glitch"}],
               "objects": [O("e9", 270, 560, earth(140), anim={"spin": 8})]})
# 10 gravity diagram: the ice pulls the ocean toward it
scenes.append({"start": "The sea doesn't rise", "bg": "space", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.15, "transition": "cut",
               "fx": ["stars", {"type": "pulse", "x": 270, "y": 700, "r": 70, "period": 1.0, "color": "#F4FBFF"}],
               "objects": [O("bg10", 270, 610, BULGE, anim={"pulse": 0.03, "period": 1.2}),
                           O("e10", 270, 560, earth(120, cap=False)),
                           O("ic10", 270, 680, ICECAP, scale=1.1, anim={"pulse": 0.06, "period": 0.8}),
                           O("a1", 120, 520, ARROW, scale=0.6, rot=60, anim={"bob": 5, "period": 0.6}),
                           O("a2", 420, 520, ARROW, scale=0.6, rot=120, anim={"bob": 5, "period": 0.6})]})
# 11 the pull is gone: the ice vanishes, the water sloshes north
scenes.append({"start": "Now that pull is gone", "bg": "void", "camera": "drift", "transition": "cut",
               "fx": [{"type": "stars", "n": 30}],
               "objects": [O("bg11", 270, 610, BULGE, keys=[{"at": "the water sloshes away", "y": 520, "dur": 1.4, "ease": "out"}], anim={"pulse": 0.03, "period": 1.0}),
                           O("e11", 270, 560, earth(120, cap=False)),
                           O("ic11", 270, 680, ICECAP, scale=1.1, keys=[{"at": "Now that pull is gone", "opacity": 0, "scale": 0.3, "dur": 0.6, "sfx": "pop"}]),
                           O("a3", 270, 420, ARROW, scale=0.7, rot=-90, opacity=0, keys=[{"at": "the water sloshes away", "opacity": 1, "dur": 0.3, "ease": "back"}], anim={"bob": 6, "period": 0.6})]})
# 12 far away, North America gets even more
scenes.append({"start": "and places far away", "bg": "night_city", "camera": "push", "transition": "whip", "whip_dir": "right",
               "fx": ["stars", {"type": "pulse", "x": 270, "y": 560, "r": 80, "period": 1.2, "color": "#FF6B6B"}],
               "objects": [O("tw12", 270, 815, tower(18, 20, 120).replace("#B8C2D8", "#3A3F66")),
                           O("w12", 270, 760, water(), front=True, anim={"bob": 6, "period": 1.0},
                             keys=[{"at": "get even more", "y": 520, "dur": 2.0, "ease": "inout"}])]})
# 13 every day gets longer: the clock
scenes.append({"start": "Next, every day", "bg": "lab", "camera": "zoom_in", "cx": 270, "cy": 590, "zoom": 1.25, "transition": "zoom",
               "fx": [{"type": "dust", "n": 20, "speed": 0.4}],
               "objects": [O("clk", 270, 590, CLOCK),
                           O("h1", 270, 590, HAND2, anim={"spin": 12}),
                           O("h2", 270, 590, HAND, anim={"spin": 90})]})
# 14 water spreads to the middle, Earth spins slower
scenes.append({"start": "The water spreads", "bg": "space", "camera": "pan_left", "transition": "cut",
               "fx": ["stars"],
               "objects": [O("e14", 270, 590, earth(130, cap=False), anim={"spin": 30},
                             keys=[{"at": "so Earth spins slower", "stop_anim": True}]),
                           O("u1", 200, 700, UP, scale=1.0, anim={"bob": 8, "period": 0.6}),
                           O("u2", 340, 700, UP, scale=1.0, anim={"bob": 8, "period": 0.6})]})
# 15 the skater: spins fast, arms out, slows down
spin = []
t = 0.0
while t < 1.8:
    spin.append({"at": f"the same way a spinning+{t:.2f}", "flip": len(spin) % 2 == 1, "dur": 0.05})
    t += 0.16
t = 0.0
while t < 2.4:
    spin.append({"at": f"stretches out her arms+{t:.2f}", "flip": len(spin) % 2 == 1, "dur": 0.1})
    t += 0.55
spin.append({"at": "stretches out her arms", "pose": "cheer", "face": "happy", "dur": 0.2})
scenes.append({"start": "the same way a spinning", "bg": "snow", "camera": "closeup", "focus": "hero", "zoom": 1.7, "transition": "cut",
               "props": RINK, "fx": [{"type": "snow", "n": 20}, {"type": "speedlines", "dir": "left", "n": 6, "speed": 1.0}],
               "actors": [hero(270, 812, 1.2, pose="hug", face="focused", keys=spin)]})
# 16 look at Antarctica itself: the ice melts off to show the rock
scenes.append({"start": "Then you look at", "bg": "earth_orbit", "camera": "reveal", "cx": 230, "cy": 560, "zoom": 1.9, "transition": "whip",
               "fx": ["stars"],
               "objects": [O("rk16", 270, 560, ANT_ROCK, scale=1.4),
                           O("an16", 270, 560, ANT, scale=1.4, keys=[{"at": "hiding under the ice", "opacity": 0, "dur": 1.8}])]})
# 17 a chain of islands at sunset
scenes.append({"start": "the whole western part", "bg": "dusk", "camera": "pan_right", "transition": "flash",
               "props": ISLANDS, "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.4}],
               "front_props": "",
               "objects": [O(f"is{i}", x, 660, isle(w, h), anim={"bob": 3, "period": 1.4 + i * 0.2})
                           for i, (x, w, h) in enumerate(((60, 50, 60), (170, 70, 90), (290, 40, 50), (390, 80, 110), (500, 45, 55)))]
               + [O("w17", 270, 662, water(800, 400, 0.55), front=True, anim={"bob": 4, "period": 1.0})]})
# 18 cross-section: the ice pushed the rock down
scenes.append({"start": "And the ice was so heavy", "bg": "desert", "camera": "push", "transition": "cut",
               "fx": [{"type": "dust", "n": 14, "speed": 0.5}],
               "objects": [O("rs18", 270, 700, ROCKSLAB),
                           O("ib18", 270, 690, ICEBLOCK, anim={"pulse": 0.02, "period": 0.9}),
                           O("dn18", 430, 560, DOWN, scale=1.2, anim={"bob": 8, "period": 0.5})]})
# 19 the land bounces back up out of the sea
scenes.append({"start": "Now the land slowly", "bg": "snow", "camera": "tilt_up", "from_y": 720, "to_y": 560, "zoom": 1.2, "transition": "cut",
               "fx": [{"type": "snow", "n": 16}],
               "objects": [O("ld19", 270, 860, LAND, scale=1.3, keys=[{"at": "bounces back up", "y": 760, "dur": 4.0, "ease": "out"}]),
                           O("w19", 270, 790, water(800, 400, 0.85), front=True, anim={"bob": 5, "period": 1.1}),
                           O("up19", 440, 600, UP, scale=1.2, anim={"bob": 8, "period": 0.6})]})
# 20 fifty-eight meters: about twenty floors, you on the roof
scenes.append({"start": "Fifty-eight meters#3", "bg": "city_day", "camera": "pull", "transition": "cut",
               "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.5}],
               "objects": [O("tw20", 270, 815, tower(), scale=1.0),
                           O("w20", 270, 420, water(), front=True, anim={"bob": 5, "period": 1.0})],
               "actors": [hero(240, 415, 0.45, pose="wave", face="worried")]})
# 21 loop: Antarctica from space again
scenes.append({**HOOK, "start": "So if all the ice", "camera": "pull", "transition": "cut",
               "objects": [O("rk21", 270, 560, ANT_ROCK, scale=1.3),
                           O("an21", 270, 560, ANT, scale=1.3, anim={"spin": 4})]})

ep.update({
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "But here's the part"},
              {"track": "music/fate.mp3", "at": "Then you look at"}],
    "music_db_below_voice": 20,
    "thumbnail": "That's a twenty-story+2.6",
    "accent": "#7FD1FF",
    "show_ep": False,
    "highlights": {"five kilometers": "amber", "seventy percent": "green", "fifty-eight meters": "red",
                   "gravity": "amber", "North America": "red", "slower": "amber", "chain of islands": "green",
                   "hundreds of meters": "amber", "dry": "green"},
    "hud": [
        {"type": "title", "at": 0.05, "until": "That ice is almost", "small": "WHAT IF ANTARCTICA", "text": "MELTED OVERNIGHT?", "color": "#BFE3FF", "size": 54, "top": 150},
        {"type": "title", "at": "five kilometers", "until": "and it holds", "small": "ICE THICKNESS", "text": "~5 KM", "color": "#FFD27A", "size": 96, "captions": True},
        {"type": "title", "at": "seventy percent", "until": "So when you wake", "small": "OF EARTH'S FRESH WATER", "text": "70%", "color": "#C8FF4D", "size": 100, "captions": True},
        {"type": "title", "at": "fifty-eight meters", "until": "That's a twenty-story", "small": "SEA LEVEL", "text": "+58 M", "color": "#FF6B6B", "size": 110, "captions": True, "sfx": "thud"},
        {"type": "title", "at": "get even more", "until": "Next, every day", "small": "NORTH AMERICA", "text": "MORE THAN 58 M", "color": "#FF6B6B", "size": 58, "captions": True},
        {"type": "title", "at": "Next, every day", "until": "The water spreads", "small": "EVERY DAY GETS", "text": "LONGER", "color": "#FFD27A", "size": 84, "captions": True},
        {"type": "title", "at": "chain of islands", "until": "And the ice was so", "small": "UNDER THE ICE", "text": "ISLANDS", "color": "#C8FF4D", "size": 90, "captions": True},
        {"type": "endcard", "at": "would your home", "text": "Would your home stay dry?", "a": "DRY", "b": "UNDERWATER"},
    ],
    "shakes": [{"at": "the sea is fifty-eight", "amp": 14, "dur": 0.6}, {"at": "Now that pull is gone", "amp": 10, "dur": 0.4},
               {"at": "pushed the rock down", "amp": 10, "dur": 0.5}],
    "flashes": [{"at": "chain of islands", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
