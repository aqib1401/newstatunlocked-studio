import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
GLOW = "#FFD27A"
CYAN = "#9BF6FF"
LIME = "#C8FF4D"
RED = "#FF6B6B"
ORANGE = "#FFB547"
HULL = "#C9C4D9"
HULL_D = "#8E88A6"
PANEL = "#2E5BBA"

# --- props -----------------------------------------------------------------
STATION = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
           f"<rect x='-110' y='-34' width='70' height='68' fill='{PANEL}'/><rect x='40' y='-34' width='70' height='68' fill='{PANEL}'/>"
           f"<path d='M-110 -12 L-40 -12 M-110 12 L-40 12 M40 -12 L110 -12 M40 12 L110 12' stroke-width='3'/>"
           f"<rect x='-40' y='-8' width='80' height='16' fill='{HULL}'/>"
           f"<rect x='-22' y='-24' width='44' height='48' rx='10' fill='#F4F1FF'/></g>")

# a big station hull filling the left of the frame, with a round hatch and a handrail
HULL_WALL = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
             f"<path d='M-40 180 L250 180 Q300 180 300 230 L300 900 L-40 900 Z' fill='{HULL}'/>"
             f"<path d='M-40 330 L300 330 M-40 520 L300 520 M-40 720 L300 720' stroke='{HULL_D}' stroke-width='5'/>"
             + "".join(f"<circle cx='{x}' cy='{y}' r='5' fill='{HULL_D}' stroke='none'/>" for x in (30, 130, 230) for y in (350, 540, 740))
             + f"<circle cx='160' cy='620' r='92' fill='#1E2340'/><circle cx='160' cy='620' r='92' fill='none' stroke='{HULL_D}' stroke-width='14'/>"
             f"<circle cx='160' cy='620' r='100' fill='none'/>"
             f"<path d='M300 420 L340 420 L340 560 L300 560' fill='none' stroke='{GLOW}' stroke-width='12' stroke-linecap='round'/></g>")
HATCH_DOOR = (f"<g stroke='{INK}' stroke-width='6'><circle r='86' fill='{HULL}'/><circle r='56' fill='none' stroke='{HULL_D}' stroke-width='6'/>"
              f"<rect x='-10' y='-40' width='20' height='80' rx='6' fill='{HULL_D}'/></g>")

# vacuum chamber: a big round steel tank with a porthole
CHAMBER = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
           f"<rect x='40' y='380' width='460' height='430' rx='60' fill='#7D8698'/>"
           f"<path d='M40 470 L500 470 M40 720 L500 720' stroke='#5E6678' stroke-width='6'/>"
           + "".join(f"<circle cx='{x}' cy='{y}' r='6' fill='#5E6678' stroke='none'/>" for x in range(70, 500, 40) for y in (420, 760))
           + f"<circle cx='270' cy='595' r='118' fill='#1E2340'/><circle cx='270' cy='595' r='118' fill='none' stroke='#B8BFCC' stroke-width='18'/>"
           f"<rect x='450' y='520' width='60' height='150' fill='#5E6678'/>"
           f"<text x='270' y='365' text-anchor='middle' font-size='30' font-weight='900' fill='{GLOW}' stroke='none' font-family='Inter'>VACUUM CHAMBER · 1966</text></g>")
GAUGE = (f"<g stroke='{INK}' stroke-width='5'><circle r='46' fill='#F4F1FF'/>"
         f"<path d='M-30 10 A32 32 0 0 1 30 10' fill='none' stroke='{RED}' stroke-width='6'/></g>")
NEEDLE = f"<path d='M0 0 L0 -36' stroke='{INK}' stroke-width='6' stroke-linecap='round'/><circle r='6' fill='{INK}'/>"
HELMET = (f"<g stroke='{INK}' stroke-width='6'><circle r='60' fill='#9BD6FF' fill-opacity='0.25'/>"
          f"<path d='M-40 -30 Q-20 -50 10 -48' stroke='#fff' stroke-width='8' fill='none' opacity='0.7' stroke-linecap='round'/></g>")

BRAIN = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
         f"<path d='M-90 10 Q-110 -60 -50 -80 Q-20 -120 30 -95 Q90 -100 95 -40 Q120 10 80 45 Q60 85 0 70 Q-60 90 -80 50 Q-110 40 -90 10 Z' fill='#FF9EC4'/>"
         f"<path d='M-50 -40 Q-20 -20 -40 10 M10 -70 Q0 -30 30 -10 M50 -40 Q70 0 40 30 M-20 30 Q10 50 30 40' fill='none' stroke-width='5'/></g>")

BUBBLE = f"<circle r='9' fill='#9BD6FF' stroke='{INK}' stroke-width='3'/>"

SUN = (f"<g stroke='{INK}' stroke-width='6'><circle r='58' fill='{ORANGE}'/><circle r='34' fill='#FFE9A8' stroke='none'/></g>")
SMALL_SUN = f"<g stroke='{INK}' stroke-width='4'><circle r='20' fill='{ORANGE}'/></g>"

CONT = ("M-90 -70 Q-60 -110 -20 -95 Q10 -80 -10 -45 Q-30 -20 -60 -30 Q-100 -35 -90 -70 Z "
        "M30 -40 Q70 -60 100 -30 Q120 10 90 40 Q60 70 40 40 Q20 10 30 -40 Z "
        "M-80 30 Q-50 20 -40 50 Q-35 90 -70 100 Q-100 80 -80 30 Z")
GLOBE = (f"<g stroke='{INK}' stroke-linejoin='round'><circle r='150' fill='#3F8FD2' stroke-width='8'/>"
         f"<path d='{CONT}' fill='#6CC46A' stroke-width='5'/>"
         f"<path d='M0 -150 A150 150 0 0 1 0 150 A70 150 0 0 0 0 -150 Z' fill='#0B1030' opacity='0.55' stroke='none'/></g>")
ORBIT_RING = f"<ellipse cx='0' cy='0' rx='215' ry='70' fill='none' stroke='{CYAN}' stroke-width='5' stroke-dasharray='14 12' opacity='0.8'/>"

# night side of Earth from orbit: dark curve with glowing city clusters
NIGHT_EARTH = (f"<circle cx='270' cy='1500' r='860' fill='#0D1430' stroke='{INK}' stroke-width='6'/>"
               f"<circle cx='270' cy='1500' r='875' fill='none' stroke='#3A5BA8' stroke-width='10' opacity='0.6'/>")
CITY_LIGHTS = "".join(
    f"<circle cx='{x}' cy='{y}' r='{r}' fill='{GLOW}' opacity='{o}'/>"
    for x, y, r, o in [(60, 760, 6, .9), (80, 775, 4, .8), (100, 768, 5, .9), (140, 790, 7, 1), (160, 805, 4, .7),
                       (210, 742, 5, .8), (235, 755, 8, 1), (260, 770, 5, .9), (300, 748, 6, .9), (330, 790, 9, 1),
                       (360, 775, 4, .7), (395, 760, 6, .9), (420, 800, 5, .8), (455, 780, 7, 1), (490, 820, 4, .7),
                       (120, 860, 6, .9), (200, 880, 5, .8), (280, 850, 8, 1), (350, 870, 5, .8), (430, 890, 6, .9),
                       (180, 830, 3, .7), (310, 820, 3, .7), (240, 900, 4, .8), (380, 920, 4, .8)])

THERMO = (f"<g stroke='{INK}' stroke-width='6'><rect x='-16' y='-110' width='32' height='190' rx='16' fill='#F4F1FF'/>"
          f"<circle cx='0' cy='95' r='30' fill='COL'/><rect x='-8' y='LVL' width='16' height='HGT' fill='COL' stroke='none'/></g>")
HOT = THERMO.replace("COL", RED).replace("LVL", "-95").replace("HGT", "180")
COLD = THERMO.replace("COL", CYAN).replace("LVL", "60").replace("HGT", "30")

SHOE = (f"<g stroke='{INK}' stroke-width='4' stroke-linejoin='round'><path d='M-26 -8 L4 -8 L10 2 L26 6 Q30 14 24 16 L-26 16 Z' fill='{RED}'/>"
        f"<path d='M-26 12 L26 12' stroke='#F4F1FF' stroke-width='4'/></g>")
SOCK = (f"<g stroke='{INK}' stroke-width='4' stroke-linejoin='round'><path d='M-8 -24 L8 -24 L8 6 L22 10 Q26 20 16 22 L-8 22 Z' fill='#F4F1FF'/>"
        f"<path d='M-8 -16 L8 -16' stroke='{LIME}' stroke-width='5'/></g>")
TSHIRT = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<path d='M-30 -50 Q0 -36 30 -50 L66 -30 L50 0 L36 -8 L36 56 L-36 56 L-36 -8 L-50 0 L-66 -30 Z' fill='#00B3FF'/>"
          f"<path d='M-14 -46 Q0 -34 14 -46' fill='none' stroke-width='4'/></g>")
BALL = f"<circle r='22' fill='{GLOW}' stroke='{INK}' stroke-width='5'/>"
ARROW_L = f"<path d='M60 0 L-50 0 M-30 -22 L-55 0 L-30 22' fill='none' stroke='{GLOW}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"
ARROW_R = f"<path d='M-60 0 L50 0 M30 -22 L55 0 L30 22' fill='none' stroke='{CYAN}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "shadow": False}
    a.update(kw)
    return a


scenes = [
    # 1. Earth orbit: you float in a T-shirt above the planet; title, then the rule.
    {"bg": "earth_orbit", "camera": "static",
     "cam_start": {"zoom": 1.25, "cx": 270, "cy": 560},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 520, "dur": 3.5, "ease": "out"}],
     "fx": [{"type": "stars", "n": 50, "speed": 0.6}],
     "objects": [{"id": "st1", "x": 400, "y": 470, "scale": 0.7, "svg": STATION, "anim": {"bob": 6, "period": 3, "sway": 2}}],
     "actors": [hero(230, 690, 1.1, pose="cheer", face="happy", rot=-8,
                     keys=[{"at": 0.2, "rot": 8, "lift": 20, "dur": 2.0, "ease": "inout"},
                           {"at": "The rule", "pose": "shrug", "face": "smug", "rot": -4, "dur": 0.3}])]},
    # 2. The station hull: the hatch swings open, you step out.
    {"start": "So you open the hatch", "bg": "space", "camera": "push", "transition": "cut",
     "props": HULL_WALL, "fx": [{"type": "stars", "n": 40, "speed": 0.8}],
     "objects": [{"id": "door", "x": 160, "y": 620, "svg": HATCH_DOOR,
                  "keys": [{"at": "So you open the hatch+0.3", "x": 40, "y": 520, "rot": -70, "scale": 0.7, "dur": 0.6, "ease": "out", "sfx": "click"}]}],
     "actors": [hero(160, 700, 0.6, pose="idle", face="neutral", opacity=0,
                     keys=[{"at": "and step outside", "opacity": 1, "dur": 0.2},
                           {"at": "and step outside+0.1", "x": 400, "y": 640, "scale": 0.95, "dur": 1.2, "pose": "jump", "face": "happy", "ease": "out"}])]},
    # 3. Vacuum chamber exterior: the gauge needle falls (no hero).
    {"start": "Anyone else", "bg": "cool_interior", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 600, "transition": "whip", "whip_dir": "left",
     "props": CHAMBER, "fx": [{"type": "pulse", "x": 270, "y": 595, "r": 70, "period": 1.2, "color": RED}],
     "objects": [{"id": "brain", "x": 270, "y": 595, "scale": 0.8, "svg": BRAIN, "anim": {"pulse": 0.06, "period": 0.7},
                  "keys": [{"at": "black out", "opacity": 0.25, "dur": 1.2, "ease": "in"}]}]},
    # 4. 1966: a tester in a suit inside the chamber; the gauge drops (no hero).
    {"start": "In 1966", "bg": "cool_interior", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "alarm", "period": 0.9}],
     "objects": [{"id": "gauge", "x": 410, "y": 520, "svg": GAUGE},
                 {"id": "needle", "x": 410, "y": 530, "rot": 60, "front": True, "svg": NEEDLE,
                  "keys": [{"at": "leaked", "rot": -60, "dur": 0.8, "ease": "in", "sfx": "buzz"}]},
                 {"id": "helm4", "x": 200, "y": 622, "front": True, "svg": HELMET}],
     "actors": [{"id": "tester", "char": "extra", "shirt": "#E8E4F0", "x": 200, "y": 810, "scale": 1.2, "pose": "idle", "face": "neutral",
                 "keys": [{"at": "leaked", "face": "worried", "pose": "catch", "dur": 0.15}]}]},
    # 5. Close on the tester: bubbles rise, he fades out (no hero).
    {"start": "He stayed awake", "bg": "cool_interior", "camera": "closeup", "focus": "tester", "zoom": 2.4, "transition": "none",
     "fx": [{"type": "bubbles", "n": 26, "speed": 1.4}, {"type": "alarm", "period": 0.9}],
     "actors": [{"id": "tester", "char": "extra", "shirt": "#E8E4F0", "x": 200, "y": 810, "scale": 1.2, "pose": "catch", "face": "worried",
                 "keys": [{"at": "his last memory", "face": "shocked", "dur": 0.15},
                          {"at": "starting to boil+0.4", "pose": "slump", "face": "sad", "dur": 0.5}]}]},
    # 6. Orbit: you yawn... the camera pulls out and the sun rises over the Pacific.
    {"start": "You? You yawn", "bg": "earth_orbit", "camera": "static", "transition": "flash",
     "cam_start": {"zoom": 1.8, "cx": 270, "cy": 450},
     "cam": [{"at": "Below you", "zoom": 1.0, "cx": 270, "cy": 520, "dur": 1.6, "ease": "inout"}],
     "fx": [{"type": "stars", "n": 50, "speed": 0.5}, {"type": "rays", "x": 270, "y": 730, "spin": 8, "opacity": 0.18, "color": ORANGE}],
     "objects": [{"id": "sun6", "x": 270, "y": 820, "scale": 1.2, "svg": SUN, "anim": {"pulse": 0.05, "period": 1},
                  "keys": [{"at": "the sun rises", "y": 700, "dur": 2.2, "ease": "out"}]}],
     "actors": [hero(270, 560, 1.1, pose="shrug", face="bored", rot=-5,
                     keys=[{"at": "You yawn", "pose": "tired", "face": "bored", "dur": 0.3},
                           {"at": "Below you", "pose": "idle", "face": "happy", "look": 0.5, "dur": 0.3}])]},
    # 7. Diagram: the station whips round the globe, suns pile up (no hero).
    {"start": "You and the station", "bg": "void", "camera": "pull", "transition": "zoom",
     "fx": [{"type": "stars", "n": 30, "speed": 1.5}],
     "objects": [{"id": "g7", "x": 270, "y": 630, "scale": 1.0, "svg": GLOBE, "anim": {"spin": 20}},
                 {"id": "ring7", "x": 270, "y": 630, "svg": ORBIT_RING},
                 {"id": "st7", "x": 60, "y": 630, "scale": 0.35, "front": True, "svg": STATION,
                  "keys": [{"at": "You and the station+0.3", "x": 480, "y": 670, "dur": 1.4, "ease": "linear"},
                           {"at": "twenty-eight thousand", "x": 60, "y": 590, "dur": 1.4, "ease": "linear"},
                           {"at": "so you get", "x": 480, "y": 670, "dur": 1.2, "ease": "linear"}]}]
                + [{"id": f"s7_{i}", "x": 60 + (i % 8) * 60, "y": 830 + (i // 8) * 50, "scale": 0, "svg": SMALL_SUN,
                    "keys": [{"at": f"sixteen sunrises+{0.08 * i:.2f}", "scale": 1, "dur": 0.15, "ease": "back"}]} for i in range(16)]},
    # 8. Night side: the dark curve of Earth sparkles with cities; the station is a tiny dot (no hero).
    {"start": "Forty-five minutes later", "bg": "space", "camera": "tilt_down", "from_y": 420, "to_y": 640, "zoom": 1.3, "transition": "cut",
     "props": NIGHT_EARTH, "fx": [{"type": "stars", "n": 50, "speed": 0.4}],
     "objects": [{"id": "lights", "x": 0, "y": 0, "svg": CITY_LIGHTS, "anim": {"flicker": 0.35, "period": 0.5}},
                 {"id": "st8", "x": 40, "y": 450, "scale": 0.3, "svg": STATION,
                  "keys": [{"at": "Forty-five minutes later", "x": 500, "y": 420, "dur": 6.0, "ease": "linear"}]}]},
    # 9. Hot side, cold side: you, unbothered, between a red and a blue thermometer.
    {"start": "Your sunny side", "bg": "lab", "camera": "drift", "transition": "whip", "whip_dir": "right",
     "props": f"<rect x='0' y='0' width='270' height='960' fill='{ORANGE}' opacity='0.22'/><rect x='270' y='0' width='270' height='960' fill='{CYAN}' opacity='0.22'/>",
     "fx": [{"type": "embers", "n": 18, "color": ORANGE}, {"type": "snow", "n": 30, "speed": 0.8}],
     "objects": [{"id": "th_h", "x": 90, "y": 600, "svg": HOT, "anim": {"sway": 3, "period": 1.2}},
                 {"id": "th_c", "x": 450, "y": 600, "svg": COLD, "anim": {"sway": 3, "period": 1.4}}],
     "actors": [hero(270, 830, 1.2, pose="idle", face="neutral",
                     keys=[{"at": "bakes", "look": -0.8, "dur": 0.2},
                           {"at": "drops to minus", "look": 0.8, "dur": 0.2},
                           {"at": "you don't even notice", "pose": "shrug", "face": "bored", "look": 0, "dur": 0.2}])]},
    # 10. Back at the hull: you push off... and your hand misses the rail.
    {"start": "So you push off", "bg": "space", "camera": "static", "transition": "cut",
     "cam": [{"at": 0, "zoom": 1.15, "cx": 300, "cy": 520, "dur": 0.1},
             {"at": "and miss the handrail", "zoom": 1.35, "cx": 330, "cy": 520, "dur": 0.5, "ease": "out"}],
     "props": HULL_WALL, "fx": [{"type": "stars", "n": 40, "speed": 0.6}],
     "actors": [hero(320, 640, 0.95, pose="crouch", face="determined", flip=False,
                     keys=[{"at": "So you push off+0.2", "pose": "dive", "x": 350, "y": 580, "rot": 30, "dur": 0.8, "ease": "out", "sfx": "swish"},
                           {"at": "and miss the handrail", "pose": "reach_up", "face": "shocked", "flip": True, "dur": 0.12},
                           {"at": "and miss the handrail+0.3", "x": 370, "y": 550, "rot": 50, "dur": 1.2, "ease": "linear"}])]},
    # 11. Wide: a tiny you drifts away from a shrinking station, slowly tumbling.
    {"start": "Now you're drifting", "bg": "void", "camera": "pull", "transition": "cut",
     "fx": [{"type": "stars", "n": 60, "speed": 0.3}, {"type": "alarm", "period": 1.2}],
     "objects": [{"id": "st11", "x": 150, "y": 420, "scale": 0.8, "svg": STATION,
                  "keys": [{"at": "Now you're drifting+0.2", "scale": 0.35, "x": 120, "y": 400, "dur": 4.5, "ease": "out"}]}],
     "actors": [hero(260, 600, 0.6, pose="reach_up", face="worried", rot=20, flip=True,
                     keys=[{"at": "Now you're drifting+0.2", "x": 380, "y": 680, "rot": 200, "dur": 4.5, "ease": "linear"},
                           {"at": "nothing to push against", "face": "shocked", "dur": 0.2}])]},
    # 12. Diagram: throw the ball left, the stick-you slides right (no hero).
    {"start": "The only thing", "bg": "void", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 600, "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 6, "opacity": 0.12, "color": GLOW}],
     "objects": [{"id": "ball12", "x": 250, "y": 640, "svg": BALL,
                  "keys": [{"at": "Throw something one way", "x": 60, "dur": 1.0, "ease": "out", "sfx": "whoosh"}]},
                 {"id": "aL", "x": 150, "y": 740, "opacity": 0, "svg": ARROW_L,
                  "keys": [{"at": "Throw something one way", "opacity": 1, "dur": 0.2}]},
                 {"id": "stick", "x": 300, "y": 660, "scale": 2.0,
                  "svg": f"<circle cx='0' cy='-44' r='13' fill='#00B3FF' stroke='{INK}' stroke-width='4'/><path d='M0 -31 L0 0 M0 0 L-12 24 M0 0 L12 24 M0 -22 L-16 -8 M0 -22 L16 -8' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>",
                  "keys": [{"at": "and you drift the other", "x": 440, "dur": 1.6, "ease": "out"}]},
                 {"id": "aR", "x": 390, "y": 740, "opacity": 0, "svg": ARROW_R,
                  "keys": [{"at": "and you drift the other", "opacity": 1, "dur": 0.2}]}]},
    # 13. You throw your shoes, then your socks, and drift back toward the hatch.
    {"start": "So you throw your shoes", "bg": "space", "camera": "pan_left", "transition": "cut",
     "props": HULL_WALL.replace("<g ", "<g transform='translate(-120 0)' ", 1), "fx": [{"type": "stars", "n": 40, "speed": 0.6}],
     "objects": [{"id": "shoe1", "x": 400, "y": 600, "opacity": 0, "front": True, "svg": SHOE,
                  "keys": [{"at": "So you throw your shoes", "opacity": 1, "dur": 0.05},
                           {"at": "So you throw your shoes+0.1", "x": 620, "y": 520, "rot": 400, "dur": 1.4, "ease": "out", "sfx": "swish"}]},
                 {"id": "shoe2", "x": 400, "y": 620, "opacity": 0, "front": True, "svg": SHOE,
                  "keys": [{"at": "So you throw your shoes+0.5", "opacity": 1, "dur": 0.05},
                           {"at": "So you throw your shoes+0.6", "x": 640, "y": 700, "rot": -380, "dur": 1.4, "ease": "out"}]},
                 {"id": "sock1", "x": 400, "y": 610, "opacity": 0, "front": True, "svg": SOCK,
                  "keys": [{"at": "then your socks", "opacity": 1, "dur": 0.05},
                           {"at": "then your socks+0.1", "x": 620, "y": 470, "rot": 300, "dur": 1.6, "ease": "out", "sfx": "swish"}]},
                 {"id": "sock2", "x": 400, "y": 610, "opacity": 0, "front": True, "svg": SOCK,
                  "keys": [{"at": "then your socks+0.4", "opacity": 1, "dur": 0.05},
                           {"at": "then your socks+0.5", "x": 630, "y": 760, "rot": -300, "dur": 1.6, "ease": "out"}]}],
     "actors": [hero(400, 680, 1.0, pose="throw_back", face="determined", flip=False,
                     keys=[{"at": "So you throw your shoes", "pose": "throw", "dur": 0.12},
                           {"at": "then your socks", "pose": "throw_back", "dur": 0.1},
                           {"at": "then your socks+0.1", "pose": "throw", "dur": 0.12},
                           {"at": "and very slowly", "pose": "idle", "face": "happy", "x": 180, "y": 640, "dur": 3.5, "ease": "inout"}])]},
    # 14. Loop: back in Earth orbit, same framing as the opening; a T-shirt tumbles past (punchline).
    {"start": "The toughest human", "bg": "earth_orbit", "camera": "static", "transition": "cut",
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 520, "dur": 0.1},
             {"at": "The T-shirt", "zoom": 1.25, "cx": 270, "cy": 560, "dur": 2.0, "ease": "inout"}],
     "fx": [{"type": "stars", "n": 50, "speed": 0.6}],
     "objects": [{"id": "st14", "x": 400, "y": 470, "scale": 0.7, "svg": STATION, "anim": {"bob": 6, "period": 3, "sway": 2}},
                 {"id": "shirt", "x": -80, "y": 520, "rot": -12, "scale": 1.3, "front": True, "svg": TSHIRT, "anim": {"sway": 10, "period": 2.2, "bob": 6},
                  "keys": [{"at": "The T-shirt", "x": 260, "y": 600, "dur": 1.6, "ease": "out"}]}],
     "actors": [hero(400, 540, 0.45, pose="cheer", face="happy", rot=0)]},
]


def ttl(at, until, text, small=None, color=GLOW, size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


hud = [
    {"type": "title", "at": 0.05, "until": "The rule", "small": "WHAT IF YOU COULD", "text": "SURVIVE IN SPACE?", "sub": "IN JUST A T-SHIRT", "color": CYAN, "size": 64, "top": 150},
    {"type": "note", "at": "The rule", "until": "So you open the hatch", "label": "THE RULE", "text": "Your body ignores space."},
    ttl("fifteen seconds", "In 1966", "15 SECONDS", small="UNTIL A NORMAL PERSON BLACKS OUT", color=RED, size=96),
    ttl("starting to boil", "You? You yawn", "BOILING", small="THE WATER ON HIS TONGUE", color=CYAN, size=96),
    ttl("twenty-eight thousand", "so you get", "28,000 KM/H", small="YOUR SPEED AROUND EARTH", color=GLOW, size=86),
    ttl("sixteen sunrises", "Forty-five minutes", "16 SUNRISES", small="EVERY SINGLE DAY", color=ORANGE, size=96),
    ttl("one hundred and twenty", "drops to minus", "+120°C", color=RED, size=110),
    ttl("minus one hundred", "and you don't even", "−150°C", color=CYAN, size=110),
    ttl("Newton's third law", "and you drift the other+1.0", "NEWTON'S 3RD LAW", small="THE ONLY WAY HOME", color=LIME, size=72),
]

ep.update({
    "ep": 62,
    "voiceover": "voiceover.wav",
    "accent": CYAN,
    "show_ep": False,
    "thumbnail": "in just a T-shirt+0.3",
    "highlights": {"T-shirt": "green", "fifteen seconds": "amber", "fourteen seconds": "amber", "starting to boil": "amber",
                   "twenty-eight thousand kilometers": "amber", "sixteen sunrises": "green", "city lights": "green",
                   "one hundred and twenty degrees": "amber", "minus one hundred and fifty": "amber",
                   "miss the handrail": "amber", "Newton's third law": "green", "didn't make it": "green"},
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/surreptitious.mp3", "at": "So you push off"},
              {"track": "music/find-you.mp3", "at": "So you throw your shoes"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "leaked", "amp": 10, "dur": 0.4},
               {"at": "and miss the handrail", "amp": 14, "dur": 0.4}],
    "flashes": [{"at": "sixteen sunrises", "dur": 0.12, "color": "#FFE9A8"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
