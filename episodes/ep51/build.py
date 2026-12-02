import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"


def flipx(svg):
    return f"<g transform='scale(-1 1)'>{svg}</g>"


def bubble(text, w=200, col="#F4F1FF", fs=30):
    return (f"<rect x='{-w/2}' y='-40' width='{w}' height='80' rx='26' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-20 38 L-34 70 L6 40 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<rect x='-22' y='30' width='34' height='14' fill='{col}'/>"
            f"<text x='0' y='11' text-anchor='middle' {FONT} font-size='{fs}' fill='{INK}'>{text}</text>")


SHOUT = bubble("DON'T RUN IN THE HOUSE!", 330, col="#FFE9A8", fs=24)

# --- street pieces -------------------------------------------------------
def house(col, roof="#E0443E", w=120, h=110):
    return (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
            f"<rect x='{-w/2}' y='{-h}' width='{w}' height='{h}' fill='{col}'/>"
            f"<path d='M{-w/2-12} {-h} L0 {-h-60} L{w/2+12} {-h} Z' fill='{roof}'/>"
            f"<rect x='-18' y='-56' width='36' height='56' fill='#6B4A3A'/>"
            f"<rect x='{-w/2+12}' y='{-h+18}' width='26' height='26' fill='#FFE9A8'/>"
            f"<rect x='{w/2-38}' y='{-h+18}' width='26' height='26' fill='#FFE9A8'/></g>")


LAMP = (f"<rect x='-5' y='-200' width='10' height='200' fill='#4A4560' stroke='{INK}' stroke-width='3'/>"
        f"<rect x='-22' y='-214' width='44' height='18' rx='6' fill='#FFE9A8' stroke='{INK}' stroke-width='4'/>")
ROAD = (f"<rect x='0' y='812' width='540' height='150' fill='#4A4560'/>"
        + "".join(f"<rect x='{x}' y='870' width='50' height='8' fill='#F4F1FF'/>" for x in range(10, 540, 100)))


def street_objs(sfx, speed=-900):
    objs = []
    for i, (col, x) in enumerate([("#7FD1FF", 80), ("#C8FF4D", 330), ("#FFB547", 580), ("#F4F1FF", 830)]):
        objs.append({"id": f"h{sfx}{i}", "x": x, "y": 812, "svg": house(col), "anim": {"drift": [speed, 0]}})
    for i, x in enumerate([200, 450, 700, 950]):
        objs.append({"id": f"l{sfx}{i}", "x": x, "y": 812, "svg": LAMP, "front": True, "anim": {"drift": [speed * 1.4, 0]}})
    return objs


# --- other props -------------------------------------------------------------
GAUGE = (f"<circle r='150' fill='#2A2633' stroke='{INK}' stroke-width='8'/>"
         f"<path d='M-120 70 A140 140 0 1 1 120 70' stroke='#4A4560' stroke-width='22' fill='none'/>"
         f"<path d='M60 -120 A140 140 0 0 1 120 70' stroke='#FF6B6B' stroke-width='22' fill='none'/>"
         f"<text x='0' y='100' text-anchor='middle' {FONT} font-size='30' fill='#F4F1FF'>KM/H</text>")
NEEDLE = (f"<path d='M-8 0 L0 -130 L8 0 Z' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>"
          f"<circle r='16' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>")
DOOR = (f"<rect x='300' y='500' width='170' height='312' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
        f"<rect x='316' y='516' width='138' height='296' fill='#9BF6FF' opacity='.5'/>"
        f"<rect x='0' y='812' width='540' height='150' fill='#6B4A3A'/>")
DUST = (f"<g fill='#D9C7A8' stroke='{INK}' stroke-width='4'>"
        f"<circle cx='0' cy='0' r='34'/><circle cx='-40' cy='12' r='26'/><circle cx='36' cy='14' r='24'/><circle cx='-10' cy='-30' r='22'/></g>")
TORNADO = (f"<g stroke='{INK}' stroke-width='5' fill='#9AA3C4' stroke-linejoin='round'>"
           f"<path d='M-110 -160 L110 -160 L70 -90 L-70 -90 Z'/><path d='M-70 -90 L70 -90 L40 -20 L-40 -20 Z'/>"
           f"<path d='M-40 -20 L40 -20 L18 50 L-18 50 Z'/><path d='M-18 50 L18 50 L4 120 L-4 120 Z'/></g>")
ARROW = (f"<path d='M-230 -40 L120 -40 L120 -90 L240 0 L120 90 L120 40 L-230 40 Z' fill='#C8FF4D' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
DRYER = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
         f"<rect x='-40' y='0' width='70' height='190' rx='20' fill='#E0443E'/>"
         f"<rect x='-150' y='-110' width='300' height='130' rx='60' fill='#FF6B6B'/>"
         f"<rect x='150' y='-90' width='70' height='90' rx='10' fill='#2A2633'/>"
         f"<circle cx='-80' cy='-45' r='34' fill='#2A2633'/></g>")
HEAT = "".join(f"<path d='M{230+i*0} {-90+i*30} Q{280} {-110+i*30} {330} {-90+i*30} T{430} {-90+i*30}' stroke='#FFB547' stroke-width='7' fill='none' stroke-linecap='round'/>" for i in range(4))
USMAP = (f"<path d='M-200 -60 L-150 -110 L-40 -112 L40 -100 L110 -118 L170 -140 L200 -100 L190 -50 L150 0 L150 50 L110 40 L60 70 L10 60 L-60 80 L-110 60 L-170 40 L-205 0 Z' fill='#6BCB77' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
         f"<circle cx='-185' cy='10' r='12' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>"
         f"<circle cx='175' cy='-75' r='12' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>"
         f"<text x='-185' y='60' text-anchor='middle' {FONT} font-size='26' fill='#F4F1FF'>LA</text>"
         f"<text x='175' y='-100' text-anchor='middle' {FONT} font-size='26' fill='#F4F1FF'>NY</text>")
PLANE = (f"<path d='M-70 0 Q-60 -14 60 -10 Q80 -6 80 0 Q80 6 60 10 Q-60 14 -70 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M-6 -8 L-30 -50 L-12 -50 L20 -8 Z M-6 8 L-30 50 L-12 50 L20 8 Z M-58 -6 L-74 -30 L-62 -30 L-46 -6 Z' fill='#7FD1FF' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
DOT = f"<circle r='14' fill='#00B3FF' stroke='{INK}' stroke-width='4'/><path d='M-16 0 L-90 0' stroke='#00B3FF' stroke-width='8' stroke-linecap='round' opacity='.6'/>"
ARC = "<path d='M0 -150 Q60 0 0 150' stroke='#9BF6FF' stroke-width='9' fill='none' stroke-linecap='round'/>"
WALL = (f"<rect x='-30' y='-190' width='60' height='380' rx='24' fill='#F4F1FF' stroke='{INK}' stroke-width='6' opacity='.9'/>")
CRACK = "<path d='M0 -190 L-20 -90 L18 -40 L-16 30 L14 90 L-8 190' stroke='#FF6B6B' stroke-width='10' fill='none' stroke-linejoin='round'/>"
CONE = ("<path d='M0 0 L-420 -260 M0 0 L-420 260' stroke='#F4F1FF' stroke-width='10' fill='none' opacity='.85'/>"
        "<path d='M-60 0 L-480 -260 M-60 0 L-480 260' stroke='#9BF6FF' stroke-width='6' fill='none' opacity='.6'/>")
RUNNER = (f"<circle cx='0' cy='-34' r='12' fill='#00B3FF' stroke='{INK}' stroke-width='4'/>"
          f"<path d='M0 -22 L-6 6 M-6 6 L-20 26 M-6 6 L12 24 M-2 -12 L-20 -2 M-2 -12 L16 -20' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
SCHOOL = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<rect x='-220' y='-230' width='440' height='230' fill='#FFB547'/>"
          f"<path d='M-240 -230 L0 -320 L240 -230 Z' fill='#E0443E'/>"
          f"<rect x='-40' y='-110' width='80' height='110' fill='#6B4A3A'/>"
          f"<circle cx='0' cy='-268' r='26' fill='#F4F1FF'/></g>"
          f"<text x='0' y='-150' text-anchor='middle' {FONT} font-size='34' fill='{INK}'>SCHOOL</text>")
WIN = (f"<rect x='-34' y='-34' width='68' height='68' fill='#9BF6FF' stroke='{INK}' stroke-width='5'/>"
       f"<path d='M0 -34 L0 34 M-34 0 L34 0' stroke='{INK}' stroke-width='4'/>")
BIGWIN = (f"<rect x='-90' y='-130' width='180' height='260' fill='#9BF6FF' stroke='{INK}' stroke-width='8'/>"
          f"<path d='M0 -130 L0 130 M-90 0 L90 0' stroke='{INK}' stroke-width='7'/>")
DESK = (f"<rect x='40' y='690' width='200' height='16' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
        f"<rect x='300' y='690' width='200' height='16' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
        f"<rect x='60' y='706' width='12' height='104' fill='#6B4A3A'/><rect x='208' y='706' width='12' height='104' fill='#6B4A3A'/>"
        f"<rect x='320' y='706' width='12' height='104' fill='#6B4A3A'/><rect x='468' y='706' width='12' height='104' fill='#6B4A3A'/>")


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


def pop_in(oid, x, y, svg, at, **kw):
    o = {"id": oid, "x": x, "y": y, "svg": svg, "opacity": 0, "scale": 0.4,
         "keys": [{"at": at, "opacity": 1, "scale": kw.pop("scale", 1.0), "dur": 0.25, "ease": "back"}]}
    o.update(kw)
    return o


def street_scene(sfx, **kw):
    s = {"bg": "city_day", "props": ROAD,
         "fx": [{"type": "speedlines", "dir": "left", "n": 18, "speed": 2.2}],
         "objects": street_objs(sfx),
         "actors": [hero(230, 812, 1.25, pose="run_a", face="determined",
                         keys=[{"at": 0.0, "x": 250, "dur": 6.0, "cycle": "run", "ease": "linear"}])]}
    s.update(kw)
    return s


scenes = [
    # 1. Running down the street, houses streaming past. Title.
    street_scene("1", transition="none", cam_start={"zoom": 1.3, "cx": 250, "cy": 700},
                 cam=[{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 2.4, "ease": "out"}]),
    # 2. The speedometer needle swings into the red (no hero).
    {"start": "Over twelve hundred", "bg": "void", "camera": "push", "transition": "zoom",
     "fx": [{"type": "warp", "x": 270, "y": 600, "n": 40, "speed": 1.4}],
     "objects": [{"id": "g2", "x": 270, "y": 620, "svg": GAUGE},
                 {"id": "n2", "x": 270, "y": 620, "rot": -120, "svg": NEEDLE,
                  "keys": [{"at": "Over twelve hundred", "rot": 75, "dur": 1.2, "ease": "out", "sfx": "riser"}],
                  "anim": {"sway": 3, "period": 0.12}}]},
    # 3. Mom at the door shouting; only a dust cloud left (no hero).
    {"start": "Your mom shouts", "bg": "warm_interior", "props": DOOR, "camera": "static", "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "right", "n": 10, "speed": 2.0}],
     "objects": [{"id": "dust3", "x": 330, "y": 760, "svg": DUST, "anim": {"drift": [60, -10], "pulse": 0.1, "period": 0.5},
                  "keys": [{"at": "already three", "opacity": 0, "dur": 0.6}]},
                 pop_in("b3", 230, 470, SHOUT, "don't run in", front=True, anim={"sway": 3, "period": 0.3})],
     "actors": [{"id": "mom", "char": "mom", "x": 130, "y": 812, "scale": 1.25, "pose": "idle", "face": "neutral",
                 "keys": [{"at": "don't run in", "pose": "point", "face": "shocked", "dur": 0.12}]}]},
    # 4. Three streets away: tiny figure and dust trail across the park (tiny hero = no hero).
    {"start": "But you're already", "bg": "day_park", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.5, "y0": 140}, {"type": "dust", "n": 14}],
     "objects": [{"id": "r4", "x": 40, "y": 800, "svg": RUNNER, "scale": 0.9,
                  "keys": [{"at": "But you're already", "x": 520, "dur": 1.6, "ease": "linear"}]},
                 {"id": "d4", "x": 40, "y": 800, "svg": DUST, "scale": 0.5, "opacity": 0.8,
                  "keys": [{"at": "But you're already+0.2", "x": 480, "dur": 1.6, "ease": "linear"}], "anim": {"pulse": 0.2, "period": 0.3}}]},
    # 5. Legs blur on a running track: closeup on hero.
    {"start": "Your legs need", "bg": "stadium", "camera": "closeup", "focus": "hero", "zoom": 1.9, "focus_y": 700, "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "left", "n": 20, "speed": 3.0}],
     "actors": [hero(270, 820, 1.3, pose="run_a", face="determined",
                     keys=[{"at": "Your legs need", "x": 290, "dur": 5.0, "cycle": "run", "ease": "linear"},
                           {"at": "just a blur", "face": "happy", "dur": 0.15}])]},
    # 6. The air hits like a brick: hero leaning into the wind in the sky.
    {"start": "Then the air hits", "bg": "sky", "camera": "drift", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "n": 26, "speed": 3.2}, {"type": "clouds", "speed": 4.0, "opacity": 0.6}],
     "actors": [hero(250, 720, 1.3, pose="run_b", face="determined", shadow=False, rot=12,
                     keys=[{"at": "like a brick", "pose": "fall", "face": "shocked", "rot": -8, "dur": 0.12, "sfx": "thud"},
                           {"at": "like a brick+0.5", "pose": "run_b", "rot": 18, "face": "determined", "dur": 0.4}])]},
    # 7. Tornado vs you: a small spinning tornado and a huge arrow (no hero).
    {"start": "a wind more than twice", "bg": "dusk", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "dust", "n": 24, "speed": 2.0}, {"type": "clouds", "speed": 2.5, "opacity": 0.4}],
     "objects": [{"id": "t7", "x": 380, "y": 660, "scale": 0.9, "svg": TORNADO, "anim": {"sway": 6, "bob": 6, "period": 0.4}},
                 pop_in("a7", 250, 820, ARROW, "strongest tornado", scale=0.9, anim={"drift": [30, 0]})]},
    # 8. Giant hair dryer in the desert (no hero).
    {"start": "It's hot too", "bg": "desert", "camera": "zoom_in", "zoom": 1.25, "cx": 300, "cy": 560, "transition": "cut",
     "fx": [{"type": "embers", "n": 30, "speed": 1.6}, {"type": "rays", "x": 270, "y": 420, "spin": 6, "opacity": 0.12, "color": "#FFB547"}],
     "objects": [{"id": "dr8", "x": 170, "y": 600, "svg": DRYER, "anim": {"sway": 2, "period": 0.15}},
                 {"id": "ht8", "x": 0, "y": 600, "svg": HEAT, "anim": {"drift": [80, 0], "flicker": 0.4, "period": 0.3}}]},
    # 9. LA to New York: a blue dot streaks across the map past a jet (no hero).
    {"start": "At this speed", "bg": "void", "camera": "static", "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "map9", "x": 270, "y": 640, "scale": 1.2, "svg": USMAP},
                 {"id": "pl9", "x": 60, "y": 520, "scale": 0.5, "svg": PLANE,
                  "keys": [{"at": "Los Angeles", "x": 250, "dur": 4.5, "ease": "linear"}]},
                 {"id": "dot9", "x": 48, "y": 652, "svg": DOT, "opacity": 0,
                  "keys": [{"at": "Los Angeles", "opacity": 1, "dur": 0.1},
                           {"at": "Los Angeles+0.1", "x": 480, "y": 550, "dur": 3.0, "ease": "inout"}]}]},
    # 10. Mom's shout chasing you, never catching up (night city).
    {"start": "And here's the weird part", "bg": "night_city", "camera": "pan_right", "transition": "flash",
     "fx": ["stars", {"type": "speedlines", "dir": "left", "n": 14, "speed": 2.4},
            {"type": "pulse", "x": 150, "y": 560, "r": 50, "period": 0.7, "color": "#FFE9A8"}],
     "objects": [pop_in("b10", 150, 560, bubble("DON'T RUN...", 230, col="#FFE9A8", fs=28), "Your mom's shout", anim={"bob": 6, "sway": 4, "period": 0.5})],
     "actors": [hero(380, 812, 1.15, pose="run_a", face="happy",
                     keys=[{"at": "And here's the weird part", "x": 400, "dur": 7.0, "cycle": "run", "ease": "linear"},
                           {"at": "never catch up", "face": "smug", "look": -1, "dur": 0.2}])]},
    # 11. The air stacks up into a wall, then cracks (no hero).
    {"start": "Now push a tiny bit", "bg": "void", "camera": "zoom_in", "zoom": 1.3, "cx": 330, "cy": 600, "transition": "zoom",
     "fx": [{"type": "speedlines", "dir": "left", "n": 18, "speed": 2.6}],
     "objects": ([{"id": f"arc{i}", "x": 520, "y": 600, "svg": ARC, "opacity": 0,
                   "keys": [{"at": f"The air you're shoving+{i*0.25:.2f}", "opacity": 1, "x": 360 + i * 6, "dur": 0.4, "ease": "out"}]} for i in range(5)]
                 + [{"id": "r11", "x": 260, "y": 640, "scale": 1.6, "svg": RUNNER, "anim": {"bob": 6, "period": 0.15}},
                    pop_in("w11", 380, 600, WALL, "stacks up", scale=1.0, anim={"pulse": 0.04, "period": 0.3}),
                    pop_in("c11", 380, 600, CRACK, "until it cracks", scale=1.0, front=True)])},
    # 12. Sonic boom cone rolling behind a streaking figure (tiny hero).
    {"start": "a sonic boom", "bg": "sky", "camera": "pull", "transition": "flash",
     "fx": [{"type": "speedlines", "dir": "left", "n": 30, "speed": 3.6},
            {"type": "pulse", "x": 380, "y": 600, "r": 90, "period": 0.5, "color": "#F4F1FF"}],
     "objects": [{"id": "cone12", "x": 380, "y": 600, "svg": CONE, "anim": {"pulse": 0.06, "period": 0.25}},
                 {"id": "r12", "x": 380, "y": 600, "svg": RUNNER, "scale": 1.3, "anim": {"bob": 4, "period": 0.12}}]},
    # 13. School: you skid to a stop.
    {"start": "You reach school", "bg": "day_park", "camera": "static", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 18}, {"type": "clouds", "speed": 0.8, "opacity": 0.4, "y0": 120}],
     "objects": [{"id": "sch13", "x": 300, "y": 815, "svg": SCHOOL},
                 {"id": "d13", "x": 120, "y": 790, "svg": DUST, "scale": 0.7, "opacity": 0,
                  "keys": [{"at": "and stop", "opacity": 1, "dur": 0.1}, {"at": "and stop+0.2", "x": 260, "opacity": 0, "dur": 1.0}]}],
     "actors": [hero(-60, 812, 1.05, pose="run_a", face="happy",
                     keys=[{"at": "You reach school", "x": 150, "dur": 0.5, "cycle": "run"},
                           {"at": "and stop", "cycle": None, "pose": "crouch", "face": "smug", "dur": 0.15, "sfx": "swish"},
                           {"at": "and stop+0.5", "pose": "idle", "face": "happy", "dur": 0.3}])]},
    # 14. Seconds later: classroom windows rattle (no hero).
    {"start": "Seconds later", "bg": "cool_interior", "props": DESK, "camera": "drift", "transition": "cut",
     "fx": [{"type": "dust", "n": 26, "speed": 1.6}],
     "objects": [{"id": f"w14{i}", "x": 140 + i * 260, "y": 470, "svg": BIGWIN, "anim": {"sway": 0.5, "period": 0.3},
                  "keys": [{"at": "The boom rattles", "stop_anim": False, "dur": 0.1}]} for i in range(2)]
                + [{"id": "rings14", "x": 270, "y": 470, "svg": "", "opacity": 0}]},
    # 15. Loop: back on the street; the shout finally lands.
    {"start": "And finally", "bg": "city_day", "props": ROAD, "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "n": 10, "speed": 1.0}],
     "objects": [{"id": "b15", "x": -200, "y": 450, "svg": SHOUT, "front": True,
                  "keys": [{"at": "And finally+0.5", "x": 270, "dur": 0.45, "ease": "out", "sfx": "boing"}],
                  "anim": {"sway": 3, "period": 0.3}}],
     "actors": [hero(270, 812, 1.1, pose="idle", face="happy",
                     keys=[{"at": "don't run in the house#2", "pose": "facepalm", "face": "bored", "dur": 0.15}])]},
]

# clean helpers
scenes[13]["objects"] = [o for o in scenes[13]["objects"] if o["id"] != "rings14"]
for o in scenes[13]["objects"]:
    o.pop("keys", None)
    o["anim"] = {"sway": 1.5, "bob": 3, "period": 0.09}
scenes[13]["fx"].append({"type": "pulse", "x": 270, "y": 470, "r": 120, "period": 0.5, "color": "#F4F1FF"})

hud = [
    {"type": "title", "at": 0.05, "until": "Over twelve hundred", "small": "WHAT IF YOU COULD RUN AT", "text": "THE SPEED OF SOUND?", "color": "#C8FF4D", "size": 60, "top": 150},
    mtitle("Over twelve hundred", "Your mom shouts", "1,235 KM/H", small="ON FOOT", color="#FFD27A", size=96),
    mtitle("a hundred and forty", "Then the air hits", "140 STEPS", small="EVERY SECOND", color="#C8FF4D", size=96),
    {"type": "compare", "at": "a wind more than twice", "until": "It's hot too", "label": "WIND SPEED · COMPARE",
     "a": ["Fastest tornado", "484 km/h", 0.39], "b": ["You", "1,235 km/h", 1.0]},
    mtitle("heats up by almost", "At this speed", "+60°C", small="AIR ON YOUR FACE", color="#FF6B6B", size=110),
    mtitle("Los Angeles", "And here's the weird part", "3 HOURS", small="LA TO NEW YORK", color="#9BF6FF", size=100),
    mtitle("until it cracks", "You reach school", "SONIC BOOM", color="#F4F1FF", size=88, captions=False, sfx="boom"),
]

ep.update({
    "ep": 51,
    "voiceover": "voiceover.wav",
    "accent": "#C8FF4D",
    "show_ep": False,
    "thumbnail": "a sonic boom+0.3",
    "highlights": {"speed of sound": "green", "a hundred and forty": "green", "strongest tornado": "amber",
                   "almost sixty degrees": "amber", "three hours": "green", "never catch up": "amber"},
    "music": [{"track": "music/find-you.mp3", "at": 0},
              {"track": "music/surreptitious.mp3", "at": "And here's the weird part"},
              {"track": "music/fate.mp3", "at": "Now push"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "like a brick", "amp": 12, "dur": 0.4, "sfx": ""},
               {"at": "until it cracks", "amp": 18, "dur": 0.6},
               {"at": "The boom rattles", "amp": 14, "dur": 0.7}],
    "flashes": [{"at": "until it cracks", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
