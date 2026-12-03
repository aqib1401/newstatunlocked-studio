import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"

# --- props -----------------------------------------------------------------
SWITCH_BASE = (f"<rect x='-80' y='-120' width='160' height='240' rx='30' fill='#2A2633' stroke='{INK}' stroke-width='8'/>"
               f"<text x='0' y='-92' text-anchor='middle' {FONT} font-size='26' fill='#C8FF4D'>ON</text>"
               f"<text x='0' y='108' text-anchor='middle' {FONT} font-size='26' fill='#FF6B6B'>OFF</text>"
               f"<text x='0' y='160' text-anchor='middle' {FONT} font-size='34' fill='#F4F1FF'>GRAVITY</text>")
LEVER = (f"<rect x='-24' y='-72' width='48' height='72' rx='20' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
         f"<circle r='22' fill='#FFD27A' stroke='{INK}' stroke-width='6'/>")


def car(col):
    return (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
            f"<path d='M-60 0 L-60 -30 L-35 -32 L-20 -58 L30 -58 L45 -32 L60 -28 L60 0 Z' fill='{col}'/>"
            f"<path d='M-14 -50 L-4 -34 M-14 -50 L24 -50 L34 -34 L-26 -34 Z' fill='#9BF6FF'/>"
            f"<circle cx='-34' cy='2' r='14' fill='#2A2633'/><circle cx='34' cy='2' r='14' fill='#2A2633'/></g>")


COW = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
       f"<rect x='-50' y='-40' width='90' height='50' rx='18' fill='#F4F1FF'/>"
       f"<circle cx='-18' cy='-20' r='10' fill='{INK}'/><circle cx='18' cy='-10' r='8' fill='{INK}'/>"
       f"<rect x='34' y='-60' width='40' height='34' rx='12' fill='#F4F1FF'/>"
       f"<path d='M-40 10 L-40 32 M-20 10 L-20 32 M10 10 L10 32 M28 10 L28 32' stroke-linecap='round'/></g>")
BALL = f"<circle r='24' fill='#FF6B6B' stroke='{INK}' stroke-width='5'/><path d='M-24 0 Q0 -14 24 0' stroke='{INK}' stroke-width='4' fill='none'/>"
BENCH = (f"<g stroke='{INK}' stroke-width='5'><rect x='-60' y='-30' width='120' height='12' fill='#6B4A3A'/>"
         f"<rect x='-60' y='-56' width='120' height='12' fill='#6B4A3A'/><path d='M-50 -18 L-50 0 M50 -18 L50 0'/></g>")
BIRD = f"<path d='M-26 0 Q-12 -18 0 0 Q12 -18 26 0' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>"
CLOUD = (f"<g fill='#F4F1FF' stroke='{INK}' stroke-width='5'><circle cx='-40' cy='0' r='34'/><circle cx='10' cy='-18' r='44'/>"
         f"<circle cx='56' cy='4' r='30'/><rect x='-74' y='0' width='160' height='34' rx='16'/></g>")
DROP = f"<path d='M0 -22 Q16 0 0 14 Q-16 0 0 -22 Z' fill='#7FD1FF' stroke='{INK}' stroke-width='4'/>"


def floor_lines(n):
    return "".join(f"<path d='M-70 {-i*40} L70 {-i*40}' stroke='{INK}' stroke-width='3' opacity='.4'/>" for i in range(1, n))


TOWER = (f"<g stroke='{INK}' stroke-width='6'><rect x='-80' y='-620' width='160' height='620' fill='#7FD1FF'/></g>"
         + "".join(f"<rect x='{-60 + c*48}' y='{-600 + r*60}' width='28' height='34' fill='#FFE9A8' stroke='{INK}' stroke-width='3'/>"
                   for r in range(10) for c in range(3)))
FLOORS = "".join(f"<text x='0' y='{-r*60 - 6}' text-anchor='middle' {FONT} font-size='22' fill='#F4F1FF'>{r}F</text>" for r in range(1, 5))

# Earth seen from above the North Pole (spinning in-plane is the real view from there)
POLE_EARTH = (f"<circle r='190' fill='#1D4E9A' stroke='{INK}' stroke-width='8'/>"
              f"<g fill='#3FAE6A' stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
              f"<path d='M-40 -170 Q40 -150 70 -90 Q30 -40 -30 -60 Q-80 -110 -40 -170 Z'/>"
              f"<path d='M90 20 Q160 10 170 70 Q120 130 70 90 Q50 50 90 20 Z'/>"
              f"<path d='M-160 20 Q-110 -10 -80 40 Q-90 120 -150 110 Q-180 70 -160 20 Z'/></g>"
              f"<circle r='40' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>")
SPIN_ARROW = (f"<path d='M0 -240 A240 240 0 0 1 208 -120' stroke='#C8FF4D' stroke-width='14' fill='none' stroke-linecap='round'/>"
              f"<path d='M228 -150 L214 -88 L172 -130 Z' fill='#C8FF4D' stroke='{INK}' stroke-width='5'/>")
# tangent diagram: big ground circle + dashed straight line
GROUND = (f"<circle r='640' fill='#3FAE6A' stroke='{INK}' stroke-width='8'/>"
          + "".join(f"<rect x='{-8}' y='-650' width='16' height='26' fill='{INK}' transform='rotate({a})'/>" for a in range(0, 360, 12)))
TANGENT = f"<path d='M-260 0 L260 0' stroke='#FFD27A' stroke-width='6' stroke-dasharray='18 14'/>"
STICK = (f"<circle cx='0' cy='-44' r='13' fill='#00B3FF' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M0 -31 L0 0 M0 0 L-12 24 M0 0 L12 24 M0 -22 L-16 -8 M0 -22 L16 -8' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
SEA = (f"<rect x='0' y='640' width='540' height='330' fill='#1D4E9A'/>"
       + "".join(f"<path d='M{x} 650 Q{x+45} 600 {x+90} 650' fill='#4FA3E8' stroke='{INK}' stroke-width='5'/>" for x in range(-20, 560, 90)))
STATION = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
           f"<rect x='-110' y='-34' width='70' height='68' fill='#2E5BBA'/><rect x='40' y='-34' width='70' height='68' fill='#2E5BBA'/>"
           f"<path d='M-110 -12 L-40 -12 M-110 12 L-40 12 M40 -12 L110 -12 M40 12 L110 12' stroke-width='3'/>"
           f"<rect x='-40' y='-8' width='80' height='16' fill='#C9C4D9'/>"
           f"<rect x='-22' y='-24' width='44' height='48' rx='10' fill='#F4F1FF'/></g>")
ORBIT_ARC = "<path d='M-40 420 Q270 250 580 420' stroke='#9BF6FF' stroke-width='5' fill='none' stroke-dasharray='14 12' opacity='.7'/>"
STRAIGHT = "<path d='M-40 330 L580 330' stroke='#FFD27A' stroke-width='5' fill='none' stroke-dasharray='14 12' opacity='.8'/>"
WINDOW = (f"<circle r='190' fill='#0B1030' stroke='#C9C4D9' stroke-width='26'/><circle r='190' fill='none' stroke='{INK}' stroke-width='6'/>"
          f"<circle cx='60' cy='120' r='120' fill='#1D4E9A' opacity='.9'/>")
LAYERS = (f"<circle r='230' fill='#3FAE6A' stroke='{INK}' stroke-width='8'/><circle r='214' fill='#E0443E'/>"
          f"<circle r='150' fill='#FF8A3D'/><circle r='90' fill='#FFB547'/><circle r='44' fill='#FFE9A8' stroke='{INK}' stroke-width='5'/>"
          f"<path d='M0 0 L230 0 A230 230 0 0 0 0 -230 Z' fill='#0B1030' opacity='0'/>")
CORE_GLOW = "<circle r='60' fill='#FFE9A8' opacity='.55'/>"
CRACKS = ("<g stroke='#FFE9A8' stroke-width='8' fill='none' stroke-linejoin='round'>"
          "<path d='M0 -230 L-20 -150 L14 -90 L-10 -20'/><path d='M200 110 L120 70 L90 10 L20 0'/>"
          "<path d='M-190 130 L-120 80 L-80 30 L-10 10'/><path d='M-215 -80 L-140 -60 L-60 -20'/></g>")
ARROWS_OUT = "".join(f"<path d='M0 -250 L0 -300 M-14 -286 L0 -300 L14 -286' stroke='#FFD27A' stroke-width='8' fill='none' stroke-linecap='round' transform='rotate({a})'/>" for a in range(0, 360, 45))
QMARK = f"<text x='0' y='30' text-anchor='middle' {FONT} font-size='120' fill='#FFD27A' stroke='{INK}' stroke-width='5'>?</text>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#FFD27A", size=90, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def floaters(sfx, at, items, rise=140, dur=6.0):
    """Objects resting, then rising slowly and tumbling from `at`."""
    out = []
    for i, (svg, x, y, sc) in enumerate(items):
        out.append({"id": f"{sfx}{i}", "x": x, "y": y, "scale": sc, "svg": svg,
                    "keys": [{"at": f"{at}+{0.1*i:.1f}", "y": y - rise - 30 * (i % 3), "rot": (-1) ** i * 25, "dur": dur, "ease": "linear"}],
                    "anim": {"bob": 4, "sway": 4, "period": 1.6 + 0.3 * i}})
    return out


def switch(sfx, start_rot, at=None, to_rot=None, x=270, y=470, scale=1.0):
    lever = {"id": f"lv{sfx}", "x": x, "y": y, "rot": start_rot, "scale": scale, "svg": LEVER, "front": True}
    if at is not None:
        lever["keys"] = [{"at": at, "rot": to_rot, "dur": 0.18, "ease": "back", "sfx": "click"}]
    return [{"id": f"sw{sfx}", "x": x, "y": y, "scale": scale, "svg": SWITCH_BASE}, lever]


CITY_STUFF = [(car("#FF6B6B"), 90, 800, 0.85), (BALL, 210, 790, 1.0), (COW, 320, 790, 0.85), (car("#7FD1FF"), 450, 800, 0.7)]

scenes = [
    # 1. Earth from orbit, the gravity switch flips OFF, little things lift off the planet.
    {"bg": "earth_orbit", "transition": "none", "fx": ["stars"],
     "cam_start": {"zoom": 1.3, "cx": 270, "cy": 520},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 520, "dur": 2.4, "ease": "out"}],
     "objects": switch("1", -25, at=0.5, to_rot=155, y=560)
                + [{"id": f"f1{i}", "x": 80 + i * 95, "y": 760, "scale": 0.5, "svg": s,
                    "keys": [{"at": 0.7 + 0.1 * i, "y": 640 - 20 * (i % 2), "rot": 40 * (-1) ** i, "dur": 3.0, "ease": "out"}],
                    "anim": {"sway": 6, "period": 1.4}} for i, s in enumerate([car("#FF6B6B"), COW, BALL, BENCH, car("#FFD27A")])]},
    # 2. A city street: cars, a cow, a bench lift together (no hero).
    {"start": "Everywhere on Earth", "bg": "city_day", "camera": "pan_right", "transition": "zoom",
     "fx": [{"type": "dust", "n": 18, "speed": 0.8}],
     "objects": floaters("c2", "Everywhere on Earth", CITY_STUFF, rise=120, dur=4.0)},
    # 3. Something deep under your feet: a glowing core with a question mark (no hero).
    {"start": "And there's one thing", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 600, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 70, "period": 0.9, "color": "#FFB547"}, "glitch"],
     "objects": [{"id": "l3", "x": 270, "y": 600, "svg": LAYERS, "opacity": 0.85, "anim": {"spin": 4}},
                 {"id": "g3", "x": 270, "y": 600, "svg": CORE_GLOW, "anim": {"pulse": 0.2, "period": 0.8}},
                 {"id": "q3", "x": 270, "y": 600, "svg": QMARK, "front": True, "anim": {"bob": 6, "period": 1.0}}]},
    # 4. You in the park: your feet leave the grass.
    {"start": "But first", "bg": "day_park", "camera": "closeup", "focus": "hero", "zoom": 1.7, "focus_y": 650, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5, "y0": 140}, {"type": "dust", "n": 12}],
     "actors": [hero(250, 815, 1.3, pose="idle", face="neutral", shadow=True,
                     keys=[{"at": "you start to float", "lift": 40, "pose": "reach_up", "face": "shocked", "dur": 2.5, "ease": "out"}])]},
    # 5. Earth from above the North Pole, spinning, the equator racing (no hero).
    {"start": "At the equator", "bg": "space", "camera": "push", "transition": "cut", "fx": ["stars"],
     "objects": [{"id": "pe5", "x": 270, "y": 600, "svg": POLE_EARTH, "anim": {"spin": 40}},
                 {"id": "ar5", "x": 270, "y": 600, "svg": SPIN_ARROW, "front": True, "anim": {"spin": 40}}]},
    # 6. Diagram: you go straight, the ground curves away (tiny hero for scale).
    {"start": "Without gravity", "bg": "void", "camera": "static", "transition": "zoom",
     "fx": [{"type": "stars", "n": 30}],
     "objects": [{"id": "gr6", "x": 270, "y": 1300, "svg": GROUND, "anim": {"spin": 5}},
                 {"id": "tg6", "x": 270, "y": 660, "svg": TANGENT, "opacity": 0,
                  "keys": [{"at": "keep going straight", "opacity": 1, "dur": 0.4}]},
                 {"id": "st6", "x": 270, "y": 660, "scale": 1.4, "svg": STICK, "front": True,
                  "keys": [{"at": "keep going straight", "x": 330, "y": 600, "dur": 5.0, "ease": "linear"}],
                  "anim": {"sway": 6, "period": 1.2}}]},
    # 7. Mid jump: rising past the floors of a tower, camera tilts up with you.
    {"start": "If you were mid jump", "bg": "city_day", "camera": "tilt_up", "from_y": 700, "to_y": 360, "zoom": 1.25, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "n": 8, "speed": 0.6}],
     "objects": [{"id": "tw7", "x": 390, "y": 815, "svg": TOWER + FLOORS}],
     "actors": [hero(170, 815, 1.15, pose="crouch", face="determined", shadow=False,
                     keys=[{"at": "If you were mid jump+0.2", "pose": "jump", "face": "happy", "lift": 60, "dur": 0.4, "sfx": "swish"},
                           {"at": "You keep rising", "lift": 420, "pose": "reach_up", "face": "worried", "dur": 5.0, "ease": "linear"},
                           {"at": "nothing to pull you back", "face": "shocked", "dur": 0.15}])]},
    # 8. The air lifting: clouds drifting up out of the sky (no hero).
    {"start": "Above you, the air", "bg": "sky", "camera": "tilt_up", "from_y": 620, "to_y": 420, "zoom": 1.2, "transition": "cut",
     "fx": [{"type": "dust", "n": 30, "speed": 1.2, "color": "#F4F1FF"}],
     "objects": [{"id": f"cl8{i}", "x": 90 + i * 180, "y": 620 + 60 * (i % 2), "svg": CLOUD, "scale": 0.9 - 0.15 * (i % 2),
                  "anim": {"drift": [0, -55], "bob": 4, "period": 2.0}} for i in range(3)]
                + [{"id": f"bd8{i}", "x": 120 + i * 150, "y": 760, "svg": BIRD, "anim": {"drift": [10, -70], "sway": 12, "period": 0.4}} for i in range(3)]},
    # 9. Ocean spray climbing off the waves (no hero).
    {"start": "Spray flying off", "bg": "dusk", "props": SEA, "camera": "pan_left", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "bubbles", "n": 30, "speed": 1.4, "color": "#9BF6FF"}],
     "objects": [{"id": f"dr9{i}", "x": 50 + i * 55, "y": 640 - 30 * (i % 3), "svg": DROP, "scale": 0.8 + 0.2 * (i % 2),
                  "anim": {"drift": [0, -60 - 10 * (i % 4)], "sway": 10, "period": 1.0}} for i in range(9)]},
    # 10. The space station leaves its curved orbit and flies straight (no hero).
    {"start": "Up in orbit", "bg": "earth_orbit", "camera": "pan_right", "transition": "zoom",
     "fx": ["stars"], "props": ORBIT_ARC + STRAIGHT,
     "objects": [{"id": "iss10", "x": 40, "y": 330, "scale": 0.8, "svg": STATION,
                  "keys": [{"at": "Up in orbit", "x": 500, "dur": 4.0, "ease": "linear"}], "anim": {"sway": 2, "period": 2.0}}]},
    # 11. Inside: an astronaut floating calmly at the window.
    {"start": "and the astronauts inside", "bg": "cool_interior", "camera": "drift", "transition": "cut",
     "fx": [{"type": "stars", "n": 40}, {"type": "dust", "n": 10}],
     "props": "<rect x='0' y='0' width='540' height='960' fill='#2A2633' opacity='.6'/>",
     "objects": [{"id": "wn11", "x": 340, "y": 460, "svg": WINDOW}],
     "actors": [{"id": "astro", "char": "extra", "shirt": "#F4F1FF", "x": 150, "y": 720, "scale": 1.15, "pose": "idle",
                 "face": "bored", "shadow": False, "rot": -20,
                 "keys": [{"at": "and the astronauts inside", "rot": 15, "lift": 40, "dur": 5.0, "ease": "inout"},
                          {"at": "already weightless", "face": "smug", "dur": 0.2}]}]},
    # 12. Back to the core: cross-section reveal, pressure (no hero).
    {"start": "Now, that thing", "bg": "void", "camera": "reveal", "cx": 270, "cy": 600, "zoom": 2.2, "transition": "flash",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 60, "period": 0.6, "color": "#FFE9A8"},
            {"type": "embers", "n": 20, "speed": 1.0}],
     "objects": [{"id": "l12", "x": 270, "y": 600, "svg": LAYERS, "anim": {"spin": 3}},
                 {"id": "g12", "x": 270, "y": 600, "svg": CORE_GLOW, "anim": {"pulse": 0.25, "period": 0.5}}]},
    # 13. Leave it off long enough: the planet cracks and pushes outward (no hero).
    {"start": "Leave it off long enough", "bg": "space", "camera": "drift", "transition": "cut",
     "fx": ["stars", "glitch", {"type": "alarm", "period": 1.0}],
     "objects": [{"id": "l13", "x": 270, "y": 600, "svg": LAYERS, "anim": {"pulse": 0.04, "period": 0.4}},
                 {"id": "c13", "x": 270, "y": 600, "svg": CRACKS, "front": True, "opacity": 0,
                  "keys": [{"at": "pushing itself apart", "opacity": 1, "dur": 0.3}], "anim": {"flicker": 0.4, "period": 0.2}},
                 {"id": "a13", "x": 270, "y": 600, "svg": ARROWS_OUT, "opacity": 0, "front": True,
                  "keys": [{"at": "pushing itself apart", "opacity": 1, "scale": 1.12, "dur": 0.6}], "anim": {"pulse": 0.05, "period": 0.3}}]},
    # 14. Five seconds is too short: switch snaps back ON.
    {"start": "Five seconds is too short", "bg": "night_city", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": ["stars", {"type": "rays", "x": 270, "y": 520, "spin": 8, "opacity": 0.12}],
     "objects": switch("14", 155, at="snaps back on", to_rot=-25, y=560)},
    # 15. Everything falls at once: you, four floors up, and the street stuff.
    {"start": "and everything that floated", "bg": "city_day", "camera": "drift", "transition": "flash",
     "fx": [{"type": "speedlines", "dir": "right", "n": 6, "speed": 0.4}, {"type": "rain", "n": 30, "speed": 2.4}],
     "objects": [{"id": "tw15", "x": 400, "y": 815, "svg": TOWER + FLOORS}]
                + [{"id": f"fa15{i}", "x": x, "y": 330 + 40 * (i % 2), "scale": sc, "svg": s, "rot": 30,
                    "keys": [{"at": "falls at once", "y": 790, "rot": 0, "dur": 0.7, "ease": "in"}]}
                   for i, (s, x, sc) in enumerate([(car("#FF6B6B"), 90, 0.7), (COW, 260, 0.7), (BIRD, 180, 1.0)])],
     "actors": [hero(150, 815, 1.1, pose="fall", face="shocked", shadow=False,
                     keys=[{"at": "and everything that floated", "lift": 330, "dur": 0.01},
                           {"at": "four floors up", "rot": 10, "dur": 0.8},
                           {"at": "falls at once", "lift": 0, "rot": 0, "pose": "crouch", "dur": 0.75, "ease": "in", "sfx": "thud"}])]},
    # 16. Loop: back to the orbit shot, a question mark over the planet.
    {"start": "So where would you", "bg": "earth_orbit", "camera": "pull", "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 720, "r": 40, "period": 1.0, "color": "#FFD27A"}],
     "objects": switch("16", -25, y=560)},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Everywhere on Earth", "small": "WHAT IF GRAVITY", "text": "SWITCHED OFF?", "sub": "FOR 5 SECONDS",
     "color": "#C8FF4D", "size": 70, "top": 150},
    mtitle("sixteen hundred", "Without gravity", "1,670 KM/H", small="THE GROUND AT THE EQUATOR", color="#C8FF4D", size=92),
    mtitle("about forty centimeters", "If you were mid jump", "+40 CM", small="YOU JUST FLOAT UP", color="#9BF6FF", size=110),
    mtitle("twelve meters up", "Above you, the air", "12 METERS UP", small="ONE JUMP", color="#FFD27A", size=88),
    mtitle("three million times", "Leave it off long enough", "3,000,000x", small="AIR PRESSURE AT EARTH'S CORE", color="#FF6B6B", size=74),
    mtitle("snaps back on", "and everything that floated", "GRAVITY: ON", color="#C8FF4D", size=96, captions=False, sfx="thud"),
    {"type": "endcard", "at": "So where would you", "text": "Where would you be standing?"},
]

ep.update({
    "ep": 54,
    "voiceover": "voiceover.wav",
    "accent": "#C8FF4D",
    "show_ep": False,
    "thumbnail": "You keep rising+2.5",
    "highlights": {"five seconds": "green", "sixteen hundred kilometers an hour": "green", "forty centimeters": "green",
                   "twelve meters up": "amber", "three million times": "amber", "falls at once": "amber"},
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/ominosity.mp3", "at": "Now, that thing"},
              {"track": "music/destiny.mp3", "at": "So gravity snaps"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "pushing itself apart", "amp": 16, "dur": 0.7},
               {"at": "falls at once+0.6", "amp": 20, "dur": 0.6}],
    "flashes": [{"at": "snaps back on", "dur": 0.15, "color": "#fff"}],
    "sfx": [{"name": "riser", "at": "You keep rising", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
