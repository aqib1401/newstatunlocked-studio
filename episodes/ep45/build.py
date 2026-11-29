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


def eye_objs(pfx, y=560, closing_at=None):
    objs = [{"id": f"{pfx}g{k}", "x": 270, "y": y, "svg": f"<g opacity='.18'>{eye()}</g>", "scale": 1.0,
             "anim": {"drift": [60 + 25 * k, 0], "pulse": 0.03, "period": 1.2}} for k in range(2)]
    objs += [{"id": f"{pfx}e", "x": 270, "y": y, "svg": eye()},
             {"id": f"{pfx}i", "x": 270, "y": y, "svg": iris(), "anim": {"spin": 160}}]
    if closing_at:
        objs[-2]["keys"] = [{"at": closing_at, "opacity": 0, "dur": 0.5}]
        objs[-1]["keys"] = [{"at": closing_at, "opacity": 0, "dur": 0.4, "stop_anim": True}]
        objs.append({"id": f"{pfx}c", "x": 270, "y": y, "svg": CLOSED_EYE, "opacity": 0,
                     "keys": [{"at": closing_at, "opacity": 1, "dur": 0.5}]})
    return objs


scenes = [
    # 1. Open: a giant eye with a racing clock for an iris, ghost copies running ahead.
    {"bg": "void", "transition": "none",
     "fx": [{"type": "warp", "x": 270, "y": 560, "n": 60, "speed": 1.2, "color": "#BFE3FF"}],
     "cam_start": {"zoom": 1.35, "cx": 270, "cy": 560},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 520, "dur": 2.6, "ease": "out"}],
     "objects": eye_objs("a")},
    # 2. Through your own eyes: a film strip running ahead of another.
    {"start": "You see it through", "bg": "space", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "f1", "x": 330, "y": 470, "svg": film(780, "#C8FF4D"), "anim": {"drift": [-70, 0]}},
                 {"id": "f2", "x": 230, "y": 680, "svg": film(780, "#9AA3C4", 0.6), "anim": {"drift": [-70, 0]}}]},
    # 3. A glass slips: the ghost falls first, your hand is already there.
    {"start": "A glass slips", "bg": "warm_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 18}],
     "props": TABLE,
     "objects": [{"id": "gg", "x": 470, "y": 574, "svg": GHOST_GLASS,
                  "keys": [{"at": "A glass slips", "x": 400, "y": 790, "rot": 120, "dur": 0.6, "ease": "in", "arc": 20},
                           {"at": "A glass slips+0.7", "opacity": 0, "dur": 0.2}]},
                 {"id": "gl", "x": 470, "y": 574, "front": True, "svg": GLASS, "anim": {"sway": 4, "period": 0.5},
                  "keys": [{"at": "and your hand", "x": 420, "y": 640, "rot": 60, "dur": 0.4, "ease": "in", "arc": 18, "stop_anim": True},
                           {"at": "waiting underneath", "attach": "hero.hand", "dx": 0, "dy": -22, "rot": 0, "sfx": "swish"}]}],
     "actors": [hero(250, 810, 1.3, pose="idle", face="neutral", look=0.5,
                     keys=[{"at": "A glass slips", "pose": "reach_up", "face": "focused", "x": 330, "dur": 0.35}])]},
    # 4. Your brain already does it: a brain with a lag pulse.
    {"start": "And this is less crazy", "bg": "lab", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 120, "period": 1.1, "color": "#FF9EC4"}],
     "objects": [{"id": "br", "x": 270, "y": 560, "svg": BRAIN, "anim": {"pulse": 0.04, "period": 0.8, "bob": 6}}]},
    # 5. You predict ten seconds further: a clock spinning, an arrow shooting forward.
    {"start": "You just predict", "bg": "earth_orbit", "camera": "pull", "transition": "cut",
     "fx": ["stars", {"type": "speedlines", "dir": "right", "speed": 1.4}],
     "objects": [{"id": "ck", "x": 200, "y": 560, "svg": clock(130)},
                 {"id": "ckh", "x": 200, "y": 560, "svg": HAND, "anim": {"spin": 540}},
                 {"id": "ar", "x": 120, "y": 760, "scale": 0.4, "svg": ARROW, "opacity": 0,
                  "keys": [{"at": "ten seconds further", "opacity": 1, "scale": 1.0, "x": 150, "dur": 0.5, "ease": "back"}]}]},
    # 6. The street: the ghost bus runs the red light first.
    {"start": "So you step out", "bg": "city_day", "camera": "static", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "speed": 1.6}],
     "props": ROAD + LIGHT,
     "objects": [{"id": "gb", "x": 760, "y": 770, "svg": GHOST_BUS,
                  "keys": [{"at": "and you watch", "x": -260, "dur": 1.2, "ease": "linear"}]},
                 {"id": "bs", "x": 820, "y": 770, "front": True, "svg": BUS, "anim": {"bob": 3, "period": 0.3},
                  "keys": [{"at": "that hasn't happened", "x": -300, "dur": 1.4, "ease": "linear", "sfx": "whoosh"}]}],
     "actors": [hero(150, 745, 0.9, pose="walk_a", face="happy", look=0.5,
                     keys=[{"at": "So you step out", "cycle": "walk", "x": 220, "dur": 1.0},
                           {"at": "and you watch", "cycle": None, "pose": "idle", "face": "focused", "dur": 0.2}])]},
    # 7. Forty times the reaction time: close on you stepping back and waving.
    {"start": "A normal person needs", "bg": "city_day", "camera": "closeup", "focus": "hero", "zoom": 1.9, "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "left", "speed": 2.2}],
     "props": ROAD,
     "objects": [{"id": "bs2", "x": 900, "y": 770, "front": True, "svg": BUS,
                  "keys": [{"at": "so you just step back", "x": -400, "dur": 1.0, "ease": "linear"}]}],
     "actors": [hero(250, 745, 1.3, pose="idle", face="neutral", look=0.3,
                     keys=[{"at": "so you just step back", "x": 190, "pose": "stand", "face": "smug", "dur": 0.3},
                           {"at": "and wave", "pose": "wave", "face": "happy", "dur": 0.2}])]},
    # 8. The stadium: the World Cup final, a penalty.
    {"start": "Then the stadium", "bg": "stadium", "camera": "reveal", "cx": 270, "cy": 640, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 300, "spin": 5, "opacity": 0.12, "color": "#FFF3A8"}, {"type": "pulse", "x": 270, "y": 760, "r": 40, "period": 1.3, "color": "#F4F1FF"}],
     "props": GOAL,
     "objects": [{"id": "pb", "x": 270, "y": 860, "front": True, "svg": BALL, "anim": {"bob": 4, "period": 0.6}}],
     "actors": [hero(270, 800, 1.0, pose="crouch", face="focused", look=0.0)]},
    # 9. Under half a second: the ghost ball goes first, you dive the right way.
    {"start": "The ball reaches", "bg": "stadium", "camera": "push", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 300, "spin": 8, "opacity": 0.14, "color": "#FFF3A8"}],
     "props": GOAL,
     "objects": [{"id": "gb9", "x": 270, "y": 870, "front": True, "svg": GHOST_BALL,
                  "keys": [{"at": "so keepers have", "x": 400, "y": 620, "dur": 0.5, "ease": "out"},
                           {"at": "so keepers have+0.6", "opacity": 0, "dur": 0.2}]},
                 {"id": "b9", "x": 270, "y": 870, "front": True, "svg": BALL, "anim": {"spin": 360},
                  "keys": [{"at": "You save every", "x": 400, "y": 620, "dur": 0.35, "ease": "out", "sfx": "thud"},
                           {"at": "You save every+0.36", "attach": "hero.hand", "dx": 0, "dy": -10, "stop_anim": True}]}],
     "actors": [hero(270, 800, 1.0, pose="crouch", face="focused", look=0.0,
                     keys=[{"at": "You already know", "look": 0.8, "face": "smug", "dur": 0.2},
                           {"at": "You save every", "pose": "dive", "x": 380, "lift": 120, "rot": -25, "face": "determined", "dur": 0.3, "ease": "out"},
                           {"at": "a whole country", "lift": 0, "rot": 0, "pose": "cheer", "face": "happy", "dur": 0.4}])]},
    # 10. A whole country loses its mind: fireworks and confetti over the night city.
    {"start": "and a whole country", "bg": "night_city", "camera": "pan_left", "transition": "flash",
     "fx": ["confetti", {"type": "pulse", "x": 150, "y": 330, "r": 50, "period": 0.9, "color": "#FFD27A"},
            {"type": "pulse", "x": 400, "y": 400, "r": 60, "period": 1.1, "color": "#FF9EC4"}],
     "actors": [{"id": f"x{i}", "char": "extra", "x": 80 + i * 95, "y": 815, "scale": 0.8, "shirt": c, "pose": "cheer", "face": "happy",
                 "keys": [{"at": "loses its mind", "lift": 30, "dur": 0.25, "ease": "out"}, {"at": "loses its mind+0.3", "lift": 0, "dur": 0.25}]}
                for i, c in enumerate(["#FF6B6B", "#6BCB77", "#FFD27A", "#5BA8FF"])]},
    # 11. The ground starts to shake: the city sways, cracks open.
    {"start": "Then the ground starts", "bg": "day_park", "camera": "drift", "transition": "cut",
     "fx": [{"type": "dust", "n": 40, "color": "#C9B89A"}],
     "front_props": CRACK,
     "objects": [{"id": f"bd{i}", "x": x, "y": 815, "svg": building(w, h), "anim": {"sway": 3.5, "period": 0.35 + 0.05 * i}}
                 for i, (x, w, h) in enumerate([(90, 110, 380), (250, 130, 300), (420, 120, 420)])]},
    # 12. You give your whole city ten: warning rings over the neon city.
    {"start": "You give your whole city", "bg": "future_city", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 600, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 80, "period": 0.8, "color": "#C8FF4D"}, {"type": "alarm", "period": 1.0, "color": "#C8FF4D"}],
     "actors": [hero(270, 815, 0.8, pose="point", face="determined", look=0.4,
                     keys=[{"at": "city ten", "pose": "cheer", "dur": 0.2}])]},
    # 13. Everyone on Earth wants you: dishes, chips raining, tiny you over the planet.
    {"start": "By now, scientists", "bg": "earth_orbit", "camera": "tilt_up", "from_y": 700, "to_y": 480, "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "d1", "x": 90, "y": 760, "svg": DISH, "anim": {"sway": 10, "period": 1.4}},
                 {"id": "d2", "x": 450, "y": 760, "svg": DISH, "anim": {"sway": 10, "period": 1.2}}]
     + [{"id": f"ch{i}", "x": 60 + i * 70, "y": 200 - (i % 3) * 60, "front": True, "svg": CHIP(c), "anim": {"drift": [0, 140], "spin": 90}}
        for i, c in enumerate(["#FF6B6B", "#5BA8FF", "#6BCB77", "#FFD27A", "#FF6B6B", "#5BA8FF", "#FFD27A"])],
     "actors": [hero(270, 600, 0.8, pose="shrug", face="smug", look=0.0, **FLOAT,
                     keys=[{"at": "every casino", "face": "shocked", "dur": 0.15}])]},
    # 14. The future goes black.
    {"start": "Until one morning", "bg": "void", "camera": "static", "transition": "flash",
     "fx": [{"type": "glitch"}, {"type": "dust", "n": 14, "color": "#4A4166"}],
     "objects": [{"id": "b14", "x": 270, "y": 560, "svg": f"<rect x='-400' y='-600' width='800' height='1200' fill='{INK}'/>", "opacity": 0,
                  "keys": [{"at": "the future goes black", "opacity": 1, "dur": 0.4}]},
                 {"id": "e14", "x": 270, "y": 540, "svg": f"<g opacity='.22'>{eye()}</g>", "anim": {"pulse": 0.05, "period": 1.6}}]},
    # 15. Heart pounding, every disaster spinning around you.
    {"start": "Your heart pounds", "bg": "dusk", "camera": "drift", "transition": "cut",
     "fx": [{"type": "alarm", "period": 0.8}],
     "objects": [{"id": f"dz{i}", "x": 270 + dx, "y": 560 + dy, "front": True, "svg": s, "anim": {"bob": 12, "spin": 40 if i % 2 else -40, "period": 0.9 + 0.2 * i}}
                 for i, (dx, dy, s) in enumerate([(-170, -60, METEOR), (170, -80, WAVE), (-160, 120, BOLT), (165, 110, QMARK)])],
     "actors": [hero(270, 812, 1.3, pose="idle", face="worried", look=0.0,
                     keys=[{"at": "every disaster", "pose": "think", "face": "shocked", "dur": 0.2}])]},
    # 16. Reveal: you're in bed, the alarm still ringing.
    {"start": "and then you notice", "bg": "warm_interior", "camera": "reveal", "focus": "hero", "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "pulse", "x": 425, "y": 560, "r": 40, "period": 0.5, "color": "#FFD27A"}],
     "props": BED + NIGHTSTAND,
     "front_props": BLANKET,
     "objects": [{"id": "al", "x": 425, "y": 555, "svg": ALARM, "anim": {"sway": 14, "period": 0.18}}],
     "actors": [hero(330, 682, 1.0, pose="idle", face="sad", rot=-90, look=0.0, **FLOAT,
                     keys=[{"at": "Alarm still ringing", "face": "bored", "dur": 0.2}])]},
    # 17. Loop: the giant eye again... and it closes.
    {"start": "You see the future through your own eyes", "bg": "void", "camera": "push", "transition": "zoom",
     "fx": [{"type": "warp", "x": 270, "y": 560, "n": 60, "speed": 1.2, "color": "#BFE3FF"}],
     "objects": eye_objs("z", closing_at="they'll be closed")},
]

hud = [
    {"type": "title", "at": 0.05, "until": "You see it through", "small": "WHAT IF YOU COULD SEE", "text": "10 SECONDS AHEAD?", "color": "#C8FF4D", "size": 70, "top": 150},
    mtitle("about a tenth of a second", "You just predict", "0.1 SECONDS", small="EVERYTHING YOU SEE IS ALREADY OLD", color="#FF9EC4", size=72),
    {"type": "compare", "at": "A normal person needs", "until": "Then the stadium", "label": "TIME TO REACT · COMPARE",
     "a": ["Normal human", "0.25 s", 0.025], "b": ["You", "10 s", 1.0]},
    mtitle("under half a second", "You already know", "< 0.5 S", small="PENALTY KICK TO GOAL", color="#F4F1FF", size=96),
    mtitle("You give your whole city", "By now, scientists", "+10 SECONDS", small="EARTHQUAKE WARNING", color="#C8FF4D", size=80),
    mtitle("there's just nothing", "Your heart pounds", "NOTHING.", color="#FF6B6B", size=100, captions=False, sfx="boom"),
    mtitle("You hit snooze", None, "SNOOZE.", color="#FFD27A", size=110, sfx="ding"),
]

ep.update({
    "ep": 45,
    "voiceover": "voiceover.wav",
    "accent": "#C8FF4D",
    "show_ep": False,
    "thumbnail": "You save every+0.25",
    "highlights": {"ten seconds into the future": "green", "a tenth of a second": "amber", "forty times": "green",
                   "under half a second": "amber", "the future goes black": "amber", "snooze": "green"},
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/from-here.mp3", "at": "Then the stadium"},
              {"track": "music/surreptitious.mp3", "at": "Until one morning"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "You save every", "amp": 12, "dur": 0.4},
               {"at": "Then the ground starts", "amp": 18, "dur": 1.4}],
    "flashes": [{"at": "the future goes black", "dur": 0.12, "color": "#fff"}],
    "sfx": [{"name": "crowd", "at": "a whole country", "gain": 0.7},
            {"name": "heartbeat", "at": "Your heart pounds", "gain": 0.7}],
    "scenes": scenes,
})
for h in ep["hud"]:
    if h.get("until") is None:
        h.pop("until", None)
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
