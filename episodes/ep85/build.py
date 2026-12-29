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
    d = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


# ---------- props ----------
SIDEWALK = (f"<rect x='-20' y='812' width='580' height='160' fill='#B9B4C8' {S} stroke-width='6'/>"
            + "".join(f"<path d='M{x} 812 L{x-20} 960' stroke='{INK}' stroke-width='4' opacity='0.5'/>" for x in range(60, 560, 120)))
SHOCK = (f"<ellipse rx='90' ry='22' fill='none' stroke='#F4F1FF' stroke-width='8' opacity='0.9'/>"
         f"<ellipse rx='150' ry='36' fill='none' stroke='#7FD1FF' stroke-width='5' opacity='0.6'/>")


def building(w=300, h=520, cols=4, rows=6, color="#5A6BD5"):
    s = f"<rect x='{-w/2}' y='{-h}' width='{w}' height='{h}' fill='{color}' {S} stroke-width='7'/>"
    gw, gh = w / cols, (h - 60) / rows
    for r in range(rows):
        for c in range(cols):
            s += (f"<rect x='{-w/2 + c*gw + 12}' y='{-h + 30 + r*gh}' width='{gw-24}' height='{gh-22}' fill='#BFF6FF' {S} stroke-width='4'/>"
                  f"<path d='M{-w/2 + c*gw + 18} {-h + 36 + r*gh} L{-w/2 + c*gw + 30} {-h + 48 + r*gh}' stroke='#FFFFFF' stroke-width='4'/>")
    return s


CONE = (f"<path d='M0 0 L-160 260 M0 0 L160 260' stroke='#F4F1FF' stroke-width='6' opacity='0.85'/>"
        f"<path d='M0 40 L-120 260 M0 40 L120 260' stroke='#7FD1FF' stroke-width='4' opacity='0.6'/>"
        f"<circle r='16' fill='#7FD1FF' {S} stroke-width='4'/>")
JET = (f"<path d='M-200 0 Q-200 -34 -150 -38 L170 -38 Q215 -34 230 0 Q215 30 170 34 L-150 34 Q-200 30 -200 0 Z' fill='#F4F1FF' {S} stroke-width='7'/>"
       f"<path d='M-150 -38 L-205 -110 L-165 -110 L-100 -38 Z' fill='#5A6BD5' {S} stroke-width='6' stroke-linejoin='round'/>"
       f"<path d='M-20 10 L-90 90 L-40 90 L60 10 Z' fill='#D8D4E8' {S} stroke-width='6' stroke-linejoin='round'/>"
       f"<path d='M200 -14 Q215 -10 222 0 L196 0 Z' fill='{INK}'/>"
       + "".join(f"<circle cx='{x}' cy='-10' r='9' fill='#7FD1FF' {S} stroke-width='3'/>" for x in range(-120, 180, 32)))
SHOES = (f"<path d='M-150 0 L-150 -50 Q-150 -70 -120 -70 L-70 -70 Q-40 -40 -10 -36 Q20 -30 20 0 Z' fill='#7FD1FF' {S} stroke-width='7' stroke-linejoin='round'/>"
         f"<rect x='-154' y='-4' width='178' height='16' rx='6' fill='#F4F1FF' {S} stroke-width='5'/>"
         f"<path d='M10 0 L10 -50 Q10 -70 40 -70 L90 -70 Q120 -40 150 -36 Q180 -30 180 0 Z' fill='#7FD1FF' {S} stroke-width='7' stroke-linejoin='round'/>"
         f"<rect x='6' y='-4' width='178' height='16' rx='6' fill='#F4F1FF' {S} stroke-width='5'/>")
SCALE_TXT = f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='30' fill='#FFD27A'>400+ TONNES</text>"
CRATER = (f"<rect x='-20' y='560' width='580' height='420' fill='#B9B4C8' {S} stroke-width='6'/>"
          f"<ellipse cx='270' cy='660' rx='190' ry='70' fill='#5E5A70' {S} stroke-width='7'/>"
          f"<ellipse cx='270' cy='675' rx='130' ry='42' fill='#3A3648'/>"
          + "".join(f"<path d='M{270+dx} {660+dy} L{270+dx*1.7} {660+dy*2.2} L{270+dx*2.3} {660+dy*2.6}' stroke='{INK}' stroke-width='5' fill='none'/>"
                    for dx, dy in ((-180, 20), (180, 25), (-120, 60), (130, 60), (0, 70), (-200, -10), (200, -5))))
SNEAK_PRINT = (f"<ellipse cx='225' cy='675' rx='26' ry='12' fill='#2A2638'/><ellipse cx='315' cy='675' rx='26' ry='12' fill='#2A2638'/>")
TOWER = (f"<path d='M-70 0 L-50 -500 L-30 -800 L-14 -1100 L-6 -1300 L0 -1500 L6 -1300 L14 -1100 L30 -800 L50 -500 L70 0 Z' fill='#C9C5D8' {S} stroke-width='7' stroke-linejoin='round'/>"
         + "".join(f"<path d='M{-60+i*3} {-i*120} L{60-i*3} {-i*120}' stroke='{INK}' stroke-width='3' opacity='0.6'/>" for i in range(1, 12))
         + f"<circle cx='0' cy='-1500' r='8' fill='#FF6B6B' {S} stroke-width='3'/>")
THERMO = (f"<rect x='-26' y='-170' width='52' height='260' rx='26' fill='#F4F1FF' {S} stroke-width='7'/>"
          f"<circle cy='110' r='44' fill='#5BE7FF' {S} stroke-width='7'/><rect x='-11' y='-60' width='22' height='170' fill='#5BE7FF'/>"
          + "".join(f"<path d='M26 {y} L44 {y}' stroke='{INK}' stroke-width='4'/>" for y in range(-140, 80, 30))
          + f"<text x='90' y='-10' {FONT} font-size='56' fill='#5BE7FF' {S} stroke-width='2'>-6°C</text>")
CITY_SIL = "".join(f"<rect x='{x}' y='{-h}' width='{w}' height='{h}' fill='#3A5AD5' {S} stroke-width='3'/>"
                   for x, w, h in ((-60, 22, 40), (-34, 18, 70), (-12, 26, 52), (18, 20, 86), (42, 24, 48)))
HORIZON = (f"<path d='M-80 720 Q270 600 620 720 L620 1000 L-80 1000 Z' fill='#5BBF6A' {S} stroke-width='7'/>"
           f"<path d='M-80 720 Q270 600 620 720' stroke='#BFF6FF' stroke-width='14' opacity='0.5' fill='none'/>"
           f"<path d='M110 760 L430 700' stroke='#FFD27A' stroke-width='4' stroke-dasharray='10 10'/>")
ISS = (f"<rect x='-150' y='-8' width='300' height='16' fill='#9A98A8' {S} stroke-width='5'/>"
       + "".join(f"<rect x='{x}' y='-70' width='40' height='54' fill='#3A5AD5' {S} stroke-width='4'/><rect x='{x}' y='16' width='40' height='54' fill='#3A5AD5' {S} stroke-width='4'/>" for x in (-150, -100, 60, 110))
       + f"<rect x='-40' y='-24' width='80' height='48' rx='14' fill='#F4F1FF' {S} stroke-width='5'/>")
STREAKS = "".join(f"<path d='M{x} {y} L{x} {y+90}' stroke='#F4F1FF' stroke-width='5' opacity='0.55' stroke-linecap='round'/>"
                  for x, y in ((60, 80), (150, 300), (230, 120), (330, 420), (420, 200), (490, 520), (100, 620), (380, 700)))
CITY_BELOW = (f"<rect x='-20' y='760' width='580' height='220' fill='#5BBF6A' {S} stroke-width='6'/>"
              + "".join(f"<rect x='{x}' y='{760-h}' width='34' height='{h}' fill='#5A6BD5' {S} stroke-width='4'/>" for x, h in ((40, 60), (90, 100), (140, 70), (300, 120), (350, 80), (420, 90))))
SPRING = "".join(f"<path d='M-70 {y} Q0 {y-24} 70 {y} Q0 {y+24} -70 {y}' fill='none' stroke='#C8FF4D' stroke-width='10'/>" for y in range(-120, 140, 40))
SPRING_CAPS = (f"<rect x='-110' y='-170' width='220' height='34' rx='10' fill='#F4F1FF' {S} stroke-width='6'/>"
               f"<rect x='-110' y='140' width='220' height='34' rx='10' fill='#F4F1FF' {S} stroke-width='6'/>")
ARROW_UP = f"<path d='M-20 60 L-20 -10 L-50 -10 L0 -70 L50 -10 L20 -10 L20 60 Z' fill='#C8FF4D' {S} stroke-width='6' stroke-linejoin='round'/>"
ARROW_DN = f"<path d='M-20 -60 L-20 10 L-50 10 L0 70 L50 10 L20 10 L20 -60 Z' fill='#FF6B6B' {S} stroke-width='6' stroke-linejoin='round'/>"
DUSTPUFF = f"<ellipse rx='120' ry='26' fill='#E8E4FF' opacity='0.7'/><ellipse cx='-80' cy='-14' rx='50' ry='22' fill='#F4F1FF' opacity='0.7'/><ellipse cx='80' cy='-12' rx='54' ry='22' fill='#F4F1FF' opacity='0.7'/>"

FLOOR = 812
scenes = []


def launch_scene(start=None, last=False):
    sc = {"bg": "city_day", "camera": "push", "props": SIDEWALK,
          "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.5}, {"type": "pulse", "x": 250, "y": 806, "r": 70, "period": 0.9, "color": "#C8FF4D"}],
          "objects": [O("shk" + ("b" if last else "a"), 250, 806, SHOCK, opacity=0, scale=0.4,
                        keys=[{"at": ("straighten your legs+0.25" if last else "and boom"), "opacity": 1, "scale": 1.6, "dur": 0.35, "ease": "out"},
                              {"at": ("straighten your legs+0.7" if last else "and boom+0.5"), "opacity": 0, "scale": 2.2, "dur": 0.4}])]}
    if last:
        sc.update({"start": start, "transition": "cut"})
        sc["actors"] = [hero(250, FLOOR, 1.3, pose="crouch", face="worried", look=0.2,
                             keys=[{"at": "straighten your legs", "pose": "stand", "face": "shocked", "dur": 0.15},
                                   {"at": "straighten your legs+0.25", "y": -300, "pose": "jump", "dur": 0.5, "ease": "in", "sfx": "boom"}])]
    else:
        sc["actors"] = [hero(250, FLOOR, 1.3, pose="idle", face="smug", look=0.3,
                             keys=[{"at": "You bend your knees", "pose": "crouch", "face": "determined", "dur": 0.3},
                                   {"at": "and boom", "y": -300, "pose": "jump", "face": "happy", "dur": 0.5, "ease": "in"}])]
    return sc


# 1 hook: street, crouch, launch
scenes.append(launch_scene())
# 2 faster than sound: tiny hero streaking up the sky, air pushing back
scenes.append({"start": "To get that high", "bg": "sky", "camera": "tilt_up", "from_y": 700, "to_y": 420, "zoom": 1.3, "transition": "whip",
               "fx": [{"type": "clouds", "speed": 3.0, "opacity": 0.6}],
               "objects": [O("str", 0, 0, STREAKS, anim={"drift": [0, 420]}),
                           O("cone", 270, 720, CONE, scale=0.8, anim={"pulse": 0.06, "period": 0.3})],
               "actors": [hero(270, 760, 0.55, pose="jump", face="determined", shadow=False,
                               keys=[{"at": "the air fights you", "y": 660, "dur": 2.0, "ease": "out"}])]})
# 3 sonic boom: the street's windows rattle
scenes.append({"start": "So every jump is", "bg": "city_day", "camera": "drift", "transition": "flash",
               "fx": [{"type": "pulse", "x": 270, "y": 360, "r": 150, "period": 0.7, "color": "#F4F1FF"}, {"type": "dust", "n": 20}],
               "objects": [O("b1", 150, 830, building(220, 470, 3, 6, "#5A6BD5"), anim={"sway": 1.6, "period": 0.18}),
                           O("b2", 400, 830, building(220, 400, 3, 5, "#C9503A"), anim={"sway": 1.6, "period": 0.21})]})
# 4 jumbo jet parked on your shoes
scenes.append({"start": "For that split second", "bg": "lab", "camera": "zoom_in", "cx": 270, "cy": 640, "zoom": 1.2, "transition": "cut",
               "fx": [{"type": "dust", "n": 14, "speed": 0.5}],
               "objects": [O("shoes", 260, 835, SHOES, scale=1.1),
                           O("jet", 270, 380, JET, scale=0.95, front=True,
                             keys=[{"at": "jumbo jet", "y": 720, "dur": 0.4, "ease": "in", "sfx": "thud"}], anim={"bob": 3, "period": 0.2})]})
# 5 crater in the sidewalk
scenes.append({"start": "so the sidewalk cracks", "bg": "void", "camera": "reveal", "cx": 270, "cy": 670, "zoom": 1.8, "transition": "cut",
               "props": CRATER + SNEAK_PRINT, "fx": [{"type": "dust", "n": 40, "speed": 1.2, "color": "#E8E4FF"}],
               "objects": [O("puff", 270, 640, DUSTPUFF, front=True, anim={"drift": [0, -18], "pulse": 0.08, "period": 0.6})]})
# 6 past the tallest building
scenes.append({"start": "Seconds later", "bg": "sky", "camera": "static", "transition": "whip", "whip_dir": "left",
               "fx": [{"type": "clouds", "speed": 2.4, "opacity": 0.55}],
               "objects": [O("tw", 150, 2400, TOWER, scale=0.9,
                             keys=[{"at": "Seconds later", "y": 1300, "dur": 3.4, "ease": "out"}])],
               "actors": [hero(380, 520, 0.6, pose="jump", face="happy", shadow=False,
                               keys=[{"at": "you're still going", "y": 440, "dur": 1.5, "ease": "out", "pose": "cheer"}])]})
# 7 colder up here
scenes.append({"start": "Up here it's six", "bg": "snow", "camera": "push", "transition": "cut",
               "fx": [{"type": "snow", "n": 40, "speed": 0.8}],
               "objects": [O("th", 190, 610, THERMO, scale=1.05, anim={"bob": 4, "period": 1.4})]})
# 8 the view: two cities on the horizon
scenes.append({"start": "and you can see over", "bg": "void", "camera": "pull", "transition": "cut",
               "props": HORIZON, "fx": [{"type": "clouds", "speed": 0.4, "opacity": 0.5, "y0": 560, "h": 120}, "stars"],
               "objects": [O("c1", 120, 762, CITY_SIL, scale=1.2), O("c2", 430, 704, CITY_SIL, scale=0.6),
                           O("me", 270, 470, f"<circle r='10' fill='#7FD1FF' {S} stroke-width='3'/>", anim={"pulse": 0.3, "period": 0.6})]})
# 9 weightless at the top, like an astronaut
scenes.append({"start": "At the very top", "bg": "space", "camera": "reveal", "focus": "hero", "zoom": 2.2, "transition": "zoom",
               "fx": ["stars"],
               "objects": [O("iss", 700, 300, ISS, scale=0.6, keys=[{"at": "just like an astronaut", "x": 400, "dur": 2.0, "ease": "out"}], anim={"bob": 4, "period": 2.0})],
               "actors": [hero(210, 640, 1.1, pose="cheer", face="happy", shadow=False, rot=-20,
                               keys=[{"at": "you float", "rot": 25, "lift": 20, "dur": 2.6, "ease": "inout"},
                                     {"at": "because you're both falling", "face": "shocked", "dur": 0.12}])]})
# 10 the city rushes back up
scenes.append({"start": "Then the city starts", "bg": "sky", "camera": "drift", "transition": "whip", "whip_dir": "right",
               "fx": [{"type": "clouds", "speed": 4.0, "opacity": 0.6}],
               "objects": [O("cb", 0, 260, CITY_BELOW, keys=[{"at": "Then the city starts", "y": 0, "dur": 2.6, "ease": "in"}]),
                           O("str2", 0, 0, STREAKS, anim={"drift": [0, -480]})],
               "actors": [hero(270, 420, 0.9, pose="fall", face="shocked", shadow=False, rot=180,
                               keys=[{"at": "rushing back up", "rot": 160, "dur": 0.6}])]})
# 11 spread flat like a skydiver
scenes.append({"start": "You spread out flat", "bg": "dusk", "camera": "drift", "transition": "cut",
               "fx": [{"type": "speedlines", "dir": "left", "speed": 1.4}, {"type": "clouds", "speed": 3.0, "opacity": 0.5}],
               "actors": [hero(400, 560, 1.0, pose="cheer", face="determined", shadow=False, rot=-90,
                               keys=[{"at": "the air holds you", "face": "happy", "dur": 0.2}])]})
# 12 good news: you land in the park
scenes.append({"start": "And here's the good news", "bg": "day_park", "camera": "pull", "transition": "flash",
               "fx": [{"type": "dust", "n": 30, "speed": 1.0}],
               "objects": [O("puff2", 260, 815, DUSTPUFF, front=True, opacity=0, keys=[{"at": "And here's the good news+0.25", "opacity": 1, "dur": 0.2}],
                             anim={"drift": [0, -10], "pulse": 0.06, "period": 0.6})],
               "actors": [hero(260, -200, 1.2, pose="jump", face="worried",
                               keys=[{"at": "And here's the good news", "y": 815, "dur": 0.25, "ease": "in", "pose": "crouch", "sfx": "thud"},
                                     {"at": "the good news+0.4", "face": "smug", "dur": 0.2}])]})
# 13 legs are springs
scenes.append({"start": "Legs strong enough", "bg": "void", "camera": "push", "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 160, "period": 1.2, "color": "#C8FF4D"}],
               "objects": [O("spr", 270, 600, SPRING_CAPS + SPRING, anim={"pulse": 0.12, "period": 0.9}),
                           O("up", 100, 600, ARROW_UP, scale=1.0, anim={"bob": 10, "period": 0.9}),
                           O("dn", 440, 600, ARROW_DN, scale=1.0, opacity=0, keys=[{"at": "easily catch you", "opacity": 1, "dur": 0.3, "ease": "back"}], anim={"bob": 10, "period": 0.9})]})
# 14 knees bent, perfectly safe... the problem is standing up
scenes.append({"start": "You land, knees bent", "bg": "day_park", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "cut",
               "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.5}],
               "actors": [hero(250, 815, 1.3, pose="crouch", face="happy", look=0.3,
                               keys=[{"at": "The only problem", "face": "worried", "dur": 0.2},
                                     {"at": "is standing up", "look": -0.4, "face": "shocked", "dur": 0.15}])]})
# 15 loop: same street, same launch
scenes.append(launch_scene("Because the moment", last=True))

ep.update({
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/now-or-never.mp3", "at": "Then the city starts"},
              {"track": "music/destiny.mp3", "at": "And here's the good news"}],
    "music_db_below_voice": 20,
    "thumbnail": "For that split second+1.3",
    "accent": "#C8FF4D",
    "show_ep": False,
    "highlights": {"speed of sound": "green", "sonic boom": "amber", "jumbo jet": "amber", "tallest building": "green",
                   "six degrees colder": "green", "hundred kilometers": "green", "two hundred kilometers": "red", "good news": "green",
                   "standing up": "red"},
    "hud": [
        {"type": "title", "at": 0.05, "until": "You bend your knees", "small": "WHAT IF EVERY JUMP", "text": "WENT 1 KM UP?", "color": "#C8FF4D", "size": 60, "top": 150},
        {"type": "title", "at": "faster than the speed of sound", "until": "So every jump is", "small": "LAUNCH SPEED", "text": "FASTER THAN SOUND", "color": "#FFD27A", "size": 40, "captions": True},
        {"type": "title", "at": "jumbo jet", "until": "so the sidewalk cracks", "small": "YOUR FEET PUSH LIKE A", "text": "JUMBO JET", "color": "#FF6B6B", "size": 84, "captions": True},
        {"type": "title", "at": "tallest building", "until": "Up here it's six", "small": "TALLEST BUILDING", "text": "828 M", "color": "#C8FF4D", "size": 96, "captions": True},
        {"type": "title", "at": "over a hundred kilometers", "until": "At the very top", "small": "YOU CAN SEE", "text": "100+ KM", "color": "#C8FF4D", "size": 96, "captions": True},
        {"type": "title", "at": "two hundred kilometers", "until": "And here's the good news", "small": "SKYDIVER SPEED", "text": "200 KM/H", "color": "#FF6B6B", "size": 96, "captions": True},
    ],
    "shakes": [{"at": "and boom", "amp": 16, "dur": 0.5}, {"at": "sonic boom", "amp": 12, "dur": 0.6},
               {"at": "sidewalk cracks", "amp": 14, "dur": 0.5, "sfx": "thud"}, {"at": "straighten your legs+0.25", "amp": 16, "dur": 0.5}],
    "flashes": [{"at": "and boom", "dur": 0.12, "color": "#fff"}, {"at": "straighten your legs+0.25", "dur": 0.15, "color": "#fff"}],
    "sfx": [{"name": "riser", "at": "Then the city starts", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
