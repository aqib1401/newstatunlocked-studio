import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
XB = "#7FD1FF"      # x-ray glow blue
BONE = "#F4F1FF"
FONT = "font-family='Chakra Petch' font-weight='700'"

EYE = (f"<ellipse rx='170' ry='92' fill='{BONE}' stroke='{INK}' stroke-width='9'/>"
       f"<circle r='70' fill='#5BE3C0' stroke='{INK}' stroke-width='7'/>"
       f"<circle r='70' fill='none' stroke='#C8FF4D' stroke-width='5' opacity='0.6'/>"
       f"<circle r='34' fill='{INK}'/><circle cx='-20' cy='-22' r='13' fill='#FFFFFF'/>"
       f"<path d='M-170 0 Q0 -150 170 0' fill='none' stroke='{INK}' stroke-width='9'/>")
BEAM = "<path d='M0 -40 L340 -150 L340 150 L0 40 Z' fill='#C8FF4D' opacity='0.22'/>"


def skeleton(s=1.0, col=BONE, arms="down"):
    sw = 7
    a = (f"<path d='M-14 -30 L-40 30 M14 -30 L40 30' stroke='{col}' stroke-width='{sw}' stroke-linecap='round'/>" if arms == "down" else
         f"<path d='M-14 -30 L-46 -10 L-30 -50 M14 -30 L46 -10 L30 -50' stroke='{col}' stroke-width='{sw}' stroke-linecap='round' fill='none'/>")
    return (f"<g transform='scale({s})'>"
            f"<circle cx='0' cy='-92' r='30' fill='{col}' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='-11' cy='-96' r='8' fill='{INK}'/><circle cx='11' cy='-96' r='8' fill='{INK}'/>"
            f"<path d='M-12 -76 L12 -76 M-6 -80 L-6 -72 M0 -80 L0 -72 M6 -80 L6 -72' stroke='{INK}' stroke-width='3'/>"
            f"<path d='M0 -60 L0 50' stroke='{col}' stroke-width='{sw}' stroke-linecap='round' stroke-dasharray='9 4'/>"
            + "".join(f"<path d='M-26 {y} Q0 {y+10} 26 {y}' stroke='{col}' stroke-width='5' fill='none'/>" for y in (-46, -32, -18, -4))
            + f"<path d='M-30 -50 L30 -50' stroke='{col}' stroke-width='{sw}' stroke-linecap='round'/>" + a +
            f"<path d='M-22 50 Q0 64 22 50' stroke='{col}' stroke-width='{sw}' fill='none'/>"
            f"<path d='M-14 58 L-24 150 M14 58 L24 150' stroke='{col}' stroke-width='{sw}' stroke-linecap='round'/></g>")


HAND = (f"<rect x='-60' y='40' width='120' height='170' rx='20' fill='{XB}' opacity='0.25'/>"
        f"<path d='M-50 -150 Q-90 -40 -60 60 Q-40 200 0 220 Q60 200 70 60 Q110 -60 60 -150 Z' fill='{XB}' opacity='0.18'/>"
        + "".join(f"<path d='M{x0} 90 L{x1} {y1} L{x2} {y2}' stroke='{BONE}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round' fill='none'/>"
                  for x0, x1, y1, x2, y2 in [(-40, -55, 0, -62, -80), (-14, -20, -30, -22, -140), (12, 14, -36, 16, -150), (36, 44, -24, 52, -120), (56, 92, 50, 120, 10)])
        + f"<rect x='-52' y='80' width='104' height='120' rx='14' fill='none' stroke='{BONE}' stroke-width='10'/>"
        + f"<rect x='-2' y='-74' width='34' height='14' rx='5' fill='#FFD27A' stroke='{INK}' stroke-width='4' transform='rotate(-4)'/>")
TIN = (f"<rect x='-55' y='-30' width='110' height='70' rx='12' fill='#4A4560' stroke='{INK}' stroke-width='6'/>"
       f"<rect x='-60' y='-44' width='120' height='20' rx='8' fill='#5E5870' stroke='{INK}' stroke-width='6'/>")
TIN_LID = f"<rect x='-60' y='-10' width='120' height='20' rx='8' fill='#5E5870' stroke='{INK}' stroke-width='6'/>"
TIN_BODY = f"<rect x='-55' y='-35' width='110' height='70' rx='12' fill='#4A4560' stroke='{INK}' stroke-width='6'/>"
NOTE = (f"<rect x='-90' y='-60' width='180' height='120' rx='6' fill='#FFF8D6' stroke='{INK}' stroke-width='6' transform='rotate(-6)'/>"
        + "".join(f"<path d='M-70 {y} q12 -10 24 0 t24 0 t24 0 t24 0 t24 0' stroke='#3A3350' stroke-width='5' fill='none' opacity='0.35' transform='rotate(-6)'/>" for y in (-30, -2, 26)))
BOOK = (f"<path d='M-150 -90 L0 -70 L150 -90 L150 90 L0 110 L-150 90 Z' fill='{BONE}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M0 -70 L0 110' stroke='{INK}' stroke-width='5'/>")
PHONE = (f"<rect x='-50' y='-95' width='100' height='190' rx='16' fill='{XB}' opacity='0.35' stroke='{BONE}' stroke-width='5'/>"
         f"<rect x='-34' y='-10' width='68' height='80' rx='6' fill='#2A2140' stroke='{BONE}' stroke-width='3'/>"
         f"<rect x='-30' y='-70' width='30' height='30' rx='3' fill='#2A2140'/>")
SIGNPOST = (f"<rect x='-90' y='-50' width='180' height='80' rx='8' fill='{XB}' opacity='0.3' stroke='{BONE}' stroke-width='5'/>"
            f"<rect x='-6' y='30' width='12' height='120' fill='#2A2140'/>")
EXIT = (f"<rect x='-110' y='-45' width='220' height='90' rx='10' fill='#2E7D4F' stroke='{INK}' stroke-width='7'/>"
        f"<rect x='-94' y='-30' width='188' height='60' rx='6' fill='#3FA86A' opacity='0.5'/>")
BRICKS = ("<g opacity='0.35'>" + "".join(
    f"<rect x='{x + (20 if r % 2 else 0)}' y='{360 + r * 34}' width='76' height='30' fill='#B8576A' stroke='{INK}' stroke-width='3'/>"
    for r in range(13) for x in range(-40, 560, 80)) + "</g>")
TELESCOPE = (f"<rect x='-120' y='-34' width='240' height='68' rx='14' fill='#C9C4D8' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='120' y='-40' width='30' height='80' rx='6' fill='#7A748C' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='-60' y='-130' width='50' height='96' fill='#4F7BFF' stroke='{INK}' stroke-width='5'/>"
             f"<rect x='-60' y='34' width='50' height='96' fill='#4F7BFF' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M-60 -82 L-10 -82 M-60 82 L-10 82' stroke='{INK}' stroke-width='3'/>")
SUN = (f"<circle r='70' fill='#FFD27A' stroke='{INK}' stroke-width='6'/>"
       + "".join(f"<path d='M0 -84 L0 -110' stroke='#FFD27A' stroke-width='10' stroke-linecap='round' transform='rotate({a})'/>" for a in range(0, 360, 30)))
XRAY_ARROW = f"<path d='M0 -40 L10 -14 L-6 -2 L8 26' stroke='#C8FF4D' stroke-width='8' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
KITCHEN = (f"<rect x='0' y='600' width='540' height='18' fill='#C9A24C' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='0' y='618' width='540' height='180' fill='#E8D2A6' stroke='{INK}' stroke-width='5'/>"
           + "".join(f"<rect x='{20 + i * 130}' y='640' width='110' height='140' rx='8' fill='#D9BC86' stroke='{INK}' stroke-width='4'/>" for i in range(4)))
XTINT = f"<rect x='0' y='0' width='540' height='960' fill='#0B2A4A' opacity='0.55'/>"
BED = (f"<rect x='20' y='700' width='330' height='60' rx='12' fill='#9B7BFF' stroke='{INK}' stroke-width='6'/>"
       f"<rect x='20' y='640' width='30' height='130' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/>"
       f"<rect x='40' y='676' width='90' height='34' rx='12' fill='{BONE}' stroke='{INK}' stroke-width='5'/>")
WALL = f"<rect x='400' y='300' width='140' height='520' fill='#C9A07A' stroke='{INK}' stroke-width='6'/>"


def house(walls=3):
    s = (f"<path d='M40 470 L270 300 L500 470 Z' fill='none' stroke='{XB}' stroke-width='8' stroke-linejoin='round'/>"
         f"<rect x='60' y='470' width='420' height='340' fill='{XB}' opacity='0.12' stroke='{XB}' stroke-width='8'/>")
    for i in range(walls):
        x = 160 + i * 100
        s += f"<rect x='{x}' y='470' width='14' height='340' fill='{XB}' opacity='0.55'/>"
    return s


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#C8FF4D", size=74, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def pop_in(oid, x, y, svg, at, **kw):
    o = {"id": oid, "x": x, "y": y, "svg": svg, "opacity": 0, "scale": 0.4,
         "keys": [{"at": at, "opacity": 1, "scale": kw.pop("scale", 1.0), "dur": 0.25, "ease": "back"}]}
    o.update(kw)
    return o


def eye_scene(sid, **kw):
    s = {"bg": "void", "camera": "static",
         "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 10, "opacity": 0.16, "color": "#C8FF4D"},
                {"type": "pulse", "x": 270, "y": 600, "r": 110, "period": 1.0, "color": "#C8FF4D"}],
         "objects": [{"id": "beam" + sid, "x": 270, "y": 600, "svg": BEAM, "anim": {"sway": 25, "period": 2.2}},
                     {"id": "eye" + sid, "x": 270, "y": 600, "svg": EYE, "anim": {"pulse": 0.04, "period": 0.9}}]}
    s.update(kw)
    return s


scenes = [
    # 1 the eye scanning
    eye_scene("1", transition="none", cam_start={"zoom": 1.4, "cx": 270, "cy": 600},
              cam=[{"at": 0, "zoom": 1.0, "cx": 270, "cy": 580, "dur": 2.4, "ease": "out"}]),
    # 2 x-ray house with skeletons walking
    {"start": "Walls, bodies", "bg": "night_city", "props": XTINT + house(0), "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 640, "r": 90, "period": 1.2, "color": XB}],
     "objects": [{"id": "sk2a", "x": 140, "y": 650, "scale": 0.85, "svg": skeleton(), "keys": [{"at": 0, "x": 230, "dur": 4, "ease": "linear"}], "anim": {"bob": 4, "period": 0.5}},
                 {"id": "sk2b", "x": 400, "y": 650, "scale": 0.7, "svg": skeleton(arms="up"), "anim": {"bob": 8, "period": 0.4}}]},
    # 3 wake up, stare at wall, darkness
    {"start": "You wake up", "bg": "warm_interior", "props": BED + WALL, "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "dark", "x": 270, "y": 480, "svg": "<rect x='-400' y='-600' width='800' height='1200' fill='#05040A'/>", "opacity": 0, "front": True,
                  "keys": [{"at": "total darkness", "opacity": 0.93, "dur": 0.2}]}],
     "actors": [hero(230, 812, 1.2, pose="tired", face="bored",
                     keys=[{"at": "stare at your bedroom wall", "pose": "idle", "face": "focused", "look": 1, "dur": 0.2},
                           {"at": "total darkness", "face": "shocked", "dur": 0.1}])]},
    # 4 sun's x-rays die in the air
    {"start": "Because X-ray eyes need", "bg": "earth_orbit", "camera": "tilt_down", "from_y": 420, "to_y": 600, "zoom": 1.1, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 860, "r": 140, "period": 1.1, "color": XB}],
     "objects": [{"id": "sun4", "x": 420, "y": 420, "svg": SUN, "anim": {"spin": 12}}]
     + [{"id": f"xa{i}", "x": 160 + i * 70, "y": 300, "svg": XRAY_ARROW, "rot": -20, "anim": {"flicker": 0.4},
         "keys": [{"at": f"Because X-ray eyes need+{0.3 + i * 0.35:.2f}", "y": 760, "dur": 0.9, "ease": "in"},
                  {"at": f"Because X-ray eyes need+{1.2 + i * 0.35:.2f}", "opacity": 0, "scale": 2.0, "dur": 0.25}]} for i in range(5)]},
    # 5 telescope in space
    {"start": "That's why", "bg": "space", "camera": "drift", "transition": "cut",
     "fx": ["stars"],
     "objects": [{"id": "tel", "x": 160, "y": 640, "rot": -12, "svg": TELESCOPE, "anim": {"bob": 10, "sway": 4, "period": 2.4},
                  "keys": [{"at": 0, "x": 330, "dur": 4, "ease": "linear"}]}]},
    # 6 your eyes shine, stuck on
    {"start": "So your eyes start shining", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.3, "transition": "flash",
     "fx": [{"type": "rays", "x": 280, "y": 580, "spin": 14, "opacity": 0.2, "color": "#C8FF4D"},
            {"type": "pulse", "x": 280, "y": 580, "r": 80, "period": 0.6, "color": "#C8FF4D"}],
     "objects": [{"id": "b6", "x": 290, "y": 584, "scale": 0.5, "svg": BEAM, "opacity": 0, "front": True, "anim": {"flicker": 0.3},
                  "keys": [{"at": "So your eyes start shining+0.4", "opacity": 1, "scale": 1.0, "dur": 0.3}]}],
     "actors": [hero(250, 800, 1.3, pose="idle", face="focused", shadow=False,
                     keys=[{"at": "stronger than any", "pose": "cheer", "face": "happy", "dur": 0.15},
                           {"at": "won't switch off", "pose": "facepalm", "face": "worried", "dur": 0.15}])]},
    # 7 breakfast: mom is a skeleton
    {"start": "Now it works", "bg": "warm_interior", "props": KITCHEN + XTINT, "camera": "drift", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "pulse", "x": 360, "y": 500, "r": 70, "period": 1.0, "color": XB}],
     "objects": [{"id": "sk7", "x": 360, "y": 560, "scale": 1.15, "svg": skeleton(), "anim": {"bob": 3, "sway": 2, "period": 1.1}},
                 {"id": "cup7", "x": 400, "y": 590, "svg": f"<rect x='-18' y='-22' width='36' height='40' rx='6' fill='{XB}' opacity='0.4' stroke='{BONE}' stroke-width='4'/>"}],
     "actors": [hero(110, 812, 1.1, pose="idle", face="shocked", look=1,
                     keys=[{"at": "grinning skeleton", "pose": "point", "face": "shocked", "dur": 0.12}])]},
    # 8 1895 hand
    {"start": "Her wedding ring", "bg": "void", "camera": "reveal", "cx": 280, "cy": 540, "zoom": 2.2, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 6, "opacity": 0.12, "color": XB}, "dust"],
     "objects": [{"id": "hand", "x": 270, "y": 640, "svg": HAND, "anim": {"sway": 3, "bob": 6, "period": 2.0}}]},
    # 9 mom hides the tin
    {"start": "She hides", "bg": "cool_interior", "camera": "static", "transition": "cut",
     "fx": [{"type": "dust", "n": 10}, {"type": "pulse", "x": 410, "y": 690, "r": 50, "period": 0.8, "color": XB}],
     "objects": [{"id": "tin9", "x": 420, "y": 690, "scale": 0.6, "svg": TIN, "anim": {"bob": 3, "period": 0.6}, "front": True}],
     "actors": [{"id": "mom", "char": "mom", "x": 380, "y": 812, "scale": 1.2, "flip": True, "pose": "idle", "face": "smug",
                 "keys": [{"at": "you see it anyway", "face": "shocked", "dur": 0.12}]},
                hero(140, 812, 1.15, pose="idle", face="neutral",
                     keys=[{"at": "you see it anyway", "pose": "point", "face": "smug", "dur": 0.12}])]},
    # 10 blank math book
    {"start": "Then you open", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 1.7, "transition": "cut",
     "fx": [{"type": "dust", "n": 10}],
     "objects": [{"id": "bk10", "x": 300, "y": 640, "scale": 0.55, "svg": BOOK, "keys": [{"at": 0, "attach": "hero.hand", "dx": 30, "dy": -40}]}],
     "actors": [hero(230, 812, 1.25, pose="hold", face="happy",
                     keys=[{"at": "every page is blank", "face": "shocked", "dur": 0.1}])]},
    # 11 floating blank things
    {"start": "Paper and ink", "bg": "void", "props": XTINT, "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "bubbles", "n": 14, "color": XB}],
     "objects": [{"id": "bk11", "x": 150, "y": 520, "scale": 0.6, "svg": BOOK, "anim": {"bob": 10, "sway": 6, "period": 1.6}},
                 pop_in("ph11", 400, 560, PHONE, "even phone screens", scale=1.0, anim={"bob": 8, "sway": 5, "period": 1.3}),
                 pop_in("sg11", 260, 720, SIGNPOST, "signs", scale=0.9, anim={"bob": 6, "period": 1.9})]},
    # 12 brick wall + empty exit sign
    {"start": "You can see through a brick wall", "bg": "city_day", "props": BRICKS, "camera": "push", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 520, "r": 70, "period": 0.7, "color": "#FF6B6B"}],
     "objects": [{"id": "sk12", "x": 400, "y": 650, "scale": 0.7, "svg": skeleton(), "anim": {"bob": 4, "period": 0.5}, "keys": [{"at": 0, "x": 300, "dur": 3, "ease": "linear"}]},
                 {"id": "exit", "x": 270, "y": 520, "svg": EXIT, "anim": {"pulse": 0.05, "period": 0.7}, "front": True}]},
    # 13 that night: scan the house
    {"start": "That night", "bg": "night_city", "props": XTINT + house(3), "camera": "pan_right", "transition": "flash",
     "fx": ["stars", {"type": "pulse", "x": 430, "y": 700, "r": 60, "period": 0.8, "color": "#C8FF4D"}],
     "objects": [{"id": "scan", "x": 90, "y": 640, "scale": 0.7, "svg": BEAM, "anim": {"sway": 18, "period": 1.6}},
                 pop_in("tin13", 430, 720, TIN, "there it is", scale=0.7, anim={"bob": 4, "period": 0.6})]},
    # 14 open the tin
    {"start": "You open it", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 620, "zoom": 1.3, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 620, "spin": 8, "opacity": 0.14, "color": "#FFD27A"}],
     "objects": [{"id": "tb", "x": 270, "y": 680, "scale": 1.6, "svg": TIN_BODY},
                 {"id": "tl", "x": 270, "y": 610, "scale": 1.6, "svg": TIN_LID,
                  "keys": [{"at": "You open it+0.2", "x": 420, "y": 420, "rot": 60, "dur": 0.5, "arc": 80, "ease": "out", "sfx": "click"}]},
                 pop_in("nt14", 270, 520, NOTE, "Just a note", scale=1.4, anim={"sway": 4, "bob": 6, "period": 1.2}, front=True)]},
    # 15 loop: the eye again
    eye_scene("15", start="read#2+0.3", transition="cut"),
]

hud = [
    mtitle(0.05, "Walls, bodies", "SEE THROUGH ANYTHING?", small="WHAT IF YOUR EYES COULD", size=48, captions=False),
    mtitle("real X-ray eyes", "You wake up", "X-RAY EYES", color=XB, size=96, top=180),
    mtitle("soaks up", "That's why", "AIR BLOCKS X-RAYS", small="REAL SCIENCE", color="#C8FF4D", size=44, top=170),
    mtitle("won't switch off", "Now it works", "STUCK ON", color="#FF6B6B", size=100, sfx="thud"),
    {"type": "note", "at": "because X-rays slide", "until": "Her wedding ring", "label": "REAL SCIENCE", "text": "Bone and metal stop X-rays. Skin doesn't."},
    mtitle("in 1895", "She hides", "1895", small="THE FIRST X-RAY PHOTO", color="#FFD27A", size=120, top=170),
    mtitle("every page is blank", "Paper and ink", "BLANK", color=BONE, size=110, top=170),
    mtitle("three walls away", "You open it", "3 WALLS AWAY", color="#C8FF4D", size=70, top=180),
]

ep.update({
    "voiceover": "voiceover.wav",
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/crossroads.mp3", "at": "So your eyes start shining"},
              {"track": "music/surreptitious.mp3", "at": "That night"}],
    "music_db_below_voice": 20,
    "thumbnail": "grinning skeleton",
    "accent": "#C8FF4D",
    "highlights": {"X-ray eyes": "green", "skeleton": "amber", "blank": "amber", "can't read": "amber"},
    "shakes": [{"at": "won't switch off", "amp": 14, "dur": 0.45},
               {"at": "No cookies", "amp": 12, "dur": 0.4}],
    "flashes": [{"at": "total darkness", "dur": 0.12, "color": "#000"}],
    "sfx": [{"name": "glitch", "at": "total darkness", "gain": 0.6}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
