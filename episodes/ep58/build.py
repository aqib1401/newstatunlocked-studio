import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
GLOW = "#9BF6FF"
AMBER = "#FFB547"


# --- props -----------------------------------------------------------------
def atom(r=200, e_col=GLOW):
    """Nucleus + three tilted orbits with electrons, centred on (0,0)."""
    orbits = ""
    for a in (0, 60, 120):
        orbits += (f"<g transform='rotate({a})'><ellipse rx='{r}' ry='{r*.36}' fill='none' stroke='{e_col}' stroke-width='{max(3, r/40):.1f}' opacity='.75'/>"
                   f"<circle cx='{r}' cy='0' r='{max(5, r/14):.1f}' fill='{e_col}' stroke='{INK}' stroke-width='3'/></g>")
    n = max(6, r / 18)
    nuc = "".join(f"<circle cx='{dx*n:.1f}' cy='{dy*n:.1f}' r='{n:.1f}' fill='{c}' stroke='{INK}' stroke-width='2'/>"
                  for dx, dy, c in [(-.6, -.4, '#FF6B6B'), (.6, -.4, '#7FB3FF'), (0, .5, '#FF6B6B'), (-.7, .5, '#7FB3FF'), (.7, .5, '#FF6B6B'), (0, -.3, '#7FB3FF')])
    return orbits, f"<circle r='{r*.12:.1f}' fill='#FFD27A' opacity='.25'/>{nuc}"


ORB, NUC = atom(200)
ORB_S, NUC_S = atom(90)

PENCIL = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<rect x='-300' y='-34' width='520' height='68' fill='#FFD27A'/>"
          f"<path d='M220 -34 L320 0 L220 34 Z' fill='#E8C49A'/><path d='M290 -10 L320 0 L290 10 Z' fill='{INK}'/>"
          f"<rect x='-360' y='-34' width='60' height='68' fill='#FF8AA8'/></g>")
CRUMB = f"<path d='M-60 20 L-40 -40 L20 -55 L65 -10 L50 35 L-20 45 Z' fill='#D9A35B' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
ANT = (f"<g stroke='{INK}' stroke-width='4' stroke-linecap='round'>"
       f"<path d='M-40 20 L-55 45 M-10 20 L-10 48 M20 20 L35 46 M-40 10 L-60 -5 M20 10 L40 -8' fill='none'/>"
       f"<ellipse cx='-45' cy='5' rx='26' ry='20' fill='#3A2A20'/><ellipse cx='0' cy='8' rx='14' ry='12' fill='#3A2A20'/>"
       f"<circle cx='34' cy='0' r='17' fill='#3A2A20'/><path d='M42 -14 Q55 -40 70 -42 M36 -16 Q40 -44 52 -52' fill='none'/></g>"
       f"<circle cx='40' cy='-4' r='4' fill='#F4F1FF'/>")
BED = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
       f"<rect x='-130' y='-260' width='30' height='260' fill='#6B4A3A'/><rect x='-110' y='-120' width='260' height='80' fill='#7FB3FF'/>"
       f"<rect x='-100' y='-150' width='70' height='34' rx='12' fill='#F4F1FF'/><rect x='-110' y='-40' width='260' height='40' fill='#6B4A3A'/></g>")
LAMP = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
        f"<path d='M-60 -380 L60 -380 L90 -300 L-90 -300 Z' fill='#FFD27A'/><rect x='-8' y='-300' width='16' height='290' fill='#8E7F72'/>"
        f"<rect x='-60' y='-14' width='120' height='14' fill='#8E7F72'/></g>")
DROP = (f"<path d='M0 -170 Q120 -20 120 50 Q120 150 0 150 Q-120 150 -120 50 Q-120 -20 0 -170 Z' fill='#5B9BFF' fill-opacity='.45' stroke='{INK}' stroke-width='7'/>"
        f"<path d='M-70 20 Q-70 -40 -30 -90' stroke='#F4F1FF' stroke-width='12' fill='none' opacity='.6' stroke-linecap='round'/>")
BACT = (f"<g stroke='{INK}' stroke-width='4'><path d='M48 0 Q70 -16 88 0 Q104 16 122 0' fill='none'/>"
        f"<rect x='-50' y='-22' width='100' height='44' rx='22' fill='#7EDC8A'/></g>"
        f"<circle cx='-18' cy='-4' r='6' fill='#3FAE6A'/><circle cx='12' cy='6' r='5' fill='#3FAE6A'/>")
HONEY = "<rect x='-100' y='-100' width='740' height='1160' fill='#FFB547' opacity='.42'/>"
MOL = f"<circle r='16' fill='#7FB3FF' stroke='{INK}' stroke-width='3'/><circle cx='12' cy='-10' r='9' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/><circle cx='-12' cy='-10' r='9' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>"


def light_wave(amp=150, wl=420, col="#FFD27A", w=18):
    d = "M-600 0"
    x = -600
    while x < 1200:
        d += f" Q{x + wl/4} {-amp} {x + wl/2} 0 Q{x + 3*wl/4} {amp} {x + wl} 0"
        x += wl
    return f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' opacity='.85' stroke-linecap='round'/>"


WAVE = (f"<path d='M-260 60 Q-200 -120 -40 -150 Q80 -160 140 -60 Q60 -90 20 -20 Q0 40 60 60 Z' fill='#3E7BD8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-20 -140 Q60 -150 120 -80' stroke='#F4F1FF' stroke-width='10' fill='none' stroke-linecap='round'/>")
PEBBLE = f"<ellipse rx='18' ry='11' fill='#8E7F72' stroke='{INK}' stroke-width='4'/>"
SEA = f"<rect x='-40' y='760' width='620' height='240' fill='#3E7BD8'/><path d='M-40 760 L580 760' stroke='{INK}' stroke-width='5'/><rect x='-40' y='820' width='620' height='200' fill='#E8C49A'/>"
HAIR = (f"<path d='M-700 0 Q0 -60 700 0' stroke='#6B4A3A' stroke-width='150' fill='none'/>"
        f"<path d='M-700 -40 Q0 -100 700 -40' stroke='#8C6450' stroke-width='22' fill='none'/>"
        f"<path d='M-700 -2 Q0 -62 700 -2' stroke='{INK}' stroke-width='4' fill='none' opacity='.5' stroke-dasharray='40 30'/>")
PEA = f"<circle r='9' fill='#7EDC8A' stroke='{INK}' stroke-width='3'/><circle cx='-3' cy='-3' r='3' fill='#C8FF4D'/>"
FADE = "<rect x='-400' y='-600' width='800' height='1200' fill='#05040A'/>"
HAND = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
        + "".join(f"<rect x='{x}' y='{y}' width='28' height='{160-y}' rx='14' fill='#F4D9C0'/>" for x, y in [(-62, -60), (-30, -90), (2, -82), (34, -50)])
        + f"<rect x='-66' y='10' width='132' height='160' rx='30' fill='#F4D9C0'/>"
        + f"<rect x='52' y='40' width='28' height='90' rx='14' fill='#F4D9C0' transform='rotate(-35 66 85)'/></g>")


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def ttl(at, until, text, small=None, color="#FFD27A", size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def atom_objs(pfx, x, y, orb=ORB, nuc=NUC, spin=40, **kw):
    return [{"id": f"{pfx}o", "x": x, "y": y, "svg": orb, "anim": {"spin": spin}, **kw},
            {"id": f"{pfx}n", "x": x, "y": y, "svg": nuc, "anim": {"pulse": 0.08, "period": 1.2}, **kw}]


def open_shot(pfx, start=None, transition="none", end=False):
    s = {"bg": "void", "camera": "push", "transition": transition,
         "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 60, "period": 1.3, "color": GLOW},
                {"type": "rays", "x": 270, "y": 600, "spin": 6, "opacity": 0.12, "color": GLOW}],
         "objects": atom_objs(pfx, 270, 600, opacity=0.55)}
    if start:
        s["start"] = start
    return s


s1 = open_shot("s1")
s1["actors"] = [hero(270, 760, 1.3, shadow=False, pose="idle", face="happy", look=0.2,
                     keys=[{"at": 0.6, "scale": 0.35, "y": 640, "dur": 1.8, "ease": "in", "face": "shocked", "pose": "cheer"}])]

s18 = open_shot("s18", start="including the fingers", transition="zoom")
s18["objects"] = [{"id": "s18h", "x": 270, "y": 820, "svg": HAND, "front": False, "anim": {"bob": 5, "period": 2}}] + \
    atom_objs("s18a", 255, 640, orb=ORB_S, nuc=NUC_S, spin=90, front=True) + s18["objects"]

scenes = [
    # 1. Void, hero shrinking in front of a glowing atom; title card.
    s1,
    # 2. Bedroom: the snap, the hero shrinks, the room shoots up.
    {"start": "You snap your fingers", "bg": "warm_interior", "camera": "zoom_in", "zoom": 1.6, "cx": 270, "cy": 780, "transition": "flash",
     "fx": [{"type": "pulse", "x": 270, "y": 700, "r": 40, "period": 0.9, "color": GLOW}, {"type": "speedlines", "dir": "left", "n": 14, "speed": 0.8}],
     "props": f"<rect x='300' y='560' width='220' height='16' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/><rect x='320' y='576' width='14' height='240' fill='#6B4A3A'/><rect x='490' y='576' width='14' height='240' fill='#6B4A3A'/>",
     "actors": [hero(200, 812, 1.3, pose="point", face="smug",
                     keys=[{"at": "fingers", "pose": "cheer", "dur": 0.1, "sfx": "click"},
                           {"at": "the whole world", "scale": 0.12, "dur": 1.0, "ease": "in", "face": "shocked"}])]},
    # 3. Ant size: giant pencil and crumb, an ant next to the tiny hero.
    {"start": "A thousand times smaller", "bg": "warm_interior", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 26, "color": "#FFD27A"}],
     "cam_start": {"zoom": 1.15, "cx": 270, "cy": 640},
     "objects": [{"id": "s3p", "x": 300, "y": 520, "svg": PENCIL, "rot": -8, "anim": {"sway": 1, "period": 4}},
                 {"id": "s3c", "x": 110, "y": 770, "svg": CRUMB, "scale": 1.2},
                 {"id": "s3a", "x": 330, "y": 790, "svg": ANT, "scale": 1.3,
                  "keys": [{"at": "A thousand times smaller", "x": 470, "dur": 2.6, "ease": "linear"}], "anim": {"bob": 3, "period": 0.25}}],
     "actors": [hero(250, 812, 0.55, pose="idle", face="shocked", look=0.6, flip=False,
                     keys=[{"at": "the size of an ant", "pose": "point", "face": "happy", "dur": 0.15}])]},
    # 4. The bedroom is a city: a giant bed and lamp among skyscrapers (no hero).
    {"start": "and your bedroom", "bg": "night_city", "camera": "reveal", "zoom": 2.1, "cx": 300, "cy": 700, "transition": "cut",
     "fx": ["stars", {"type": "dust", "n": 12, "color": "#FFD27A"}],
     "objects": [{"id": "s4b", "x": 330, "y": 812, "svg": BED, "scale": 1.3},
                 {"id": "s4l", "x": 120, "y": 812, "svg": LAMP, "scale": 1.1, "anim": {"flicker": 0.15, "period": 2}}]},
    # 5. Falling off the desk, drifting down like a leaf.
    {"start": "You fall off the desk", "bg": "sky", "camera": "tilt_down", "from_y": 420, "to_y": 640, "zoom": 1.2, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.7}],
     "actors": [hero(220, 380, 0.9, shadow=False, pose="fall", face="shocked", rot=-15,
                     keys=[{"at": "You fall off", "y": 560, "x": 300, "rot": 15, "dur": 1.4, "ease": "inout"},
                           {"at": "without a scratch", "pose": "cheer", "face": "happy", "y": 640, "x": 240, "rot": 0, "dur": 0.6},
                           {"at": "gentle drift", "y": 720, "x": 280, "rot": -8, "dur": 1.2}])]},
    # 6. Trapped in a drop of water on the desk.
    {"start": "But one drop", "bg": "cool_interior", "camera": "zoom_in", "zoom": 1.35, "cx": 270, "cy": 640, "transition": "cut",
     "fx": [{"type": "bubbles", "n": 10, "speed": 0.4}],
     "props": f"<rect x='-20' y='790' width='580' height='30' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/>",
     "objects": [{"id": "s6d", "x": 270, "y": 640, "svg": DROP, "front": True, "scale": 1.15, "anim": {"pulse": 0.03, "period": 1.6}}],
     "actors": [hero(270, 760, 0.55, shadow=False, pose="reach_up", face="worried",
                     keys=[{"at": "grabs you", "pose": "slump", "face": "shocked", "dur": 0.15, "sfx": "boing"}])]},
    # 7. Bacterium size: bacteria drifting past a tiny hero.
    {"start": "A million times smaller", "bg": "underwater", "camera": "pan_left", "transition": "zoom",
     "fx": [{"type": "bubbles", "n": 22}, {"type": "rays", "x": 270, "y": 100, "spin": 3, "opacity": 0.1}],
     "objects": [{"id": f"s7b{i}", "x": x, "y": y, "svg": BACT, "scale": s, "rot": r, "anim": {"drift": [d, 0], "bob": 6, "period": 1 + i * 0.3, "sway": 6}}
                 for i, (x, y, s, r, d) in enumerate([(80, 500, 1.4, 10, 18), (420, 610, 1.1, -20, -14), (160, 720, 0.9, 30, 10), (380, 440, 1.6, -5, -10)])],
     "actors": [hero(270, 640, 0.45, shadow=False, pose="jump", face="shocked", rot=-10)]},
    # 8. Swimming through honey, then stopping dead.
    {"start": "Water feels", "bg": "underwater", "camera": "static", "transition": "cut",
     "front_props": HONEY,
     "fx": [{"type": "bubbles", "n": 8, "speed": 0.25, "color": "#FFE9A8"}],
     "cam": [{"at": "Water feels", "zoom": 1.1, "cx": 270, "cy": 600, "dur": 0.1},
             {"at": "Stop swimming", "zoom": 1.5, "cx": 240, "cy": 600, "dur": 1.2, "ease": "out"}],
     "actors": [hero(70, 640, 0.9, shadow=False, pose="dive", face="determined", rot=80, cycle="walk",
                     keys=[{"at": "Water feels", "x": 250, "dur": 2.4, "ease": "linear"},
                           {"at": "you stop dead", "cycle": None, "pose": "idle", "face": "shocked", "dur": 0.08}])]},
    # 9. Lab grid: molecules punching from every side.
    {"start": "And invisible molecules", "bg": "lab", "camera": "drift", "transition": "whip", "whip_dir": "right",
     "objects": [{"id": f"s9m{i}", "x": 270 + 190 * __import__('math').cos(i * 0.785), "y": 620 + 190 * __import__('math').sin(i * 0.785), "svg": MOL,
                  "anim": {"spin": 160 + i * 25, "bob": 14, "period": 0.35 + (i % 3) * 0.1, "sway": 20}} for i in range(8)],
     "actors": [hero(270, 830, 0.9, pose="tired", face="worried",
                     keys=[{"at": "punch you", "x": 240, "rot": -8, "dur": 0.1, "sfx": "thud"},
                           {"at": "every side", "x": 300, "rot": 8, "dur": 0.1},
                           {"at": "never sit still", "x": 260, "rot": -5, "pose": "shrug", "dur": 0.12}])]},
    # 10. Smaller than light: huge light waves sweep through space (no hero).
    {"start": "At a billion", "bg": "space", "camera": "static", "transition": "flash",
     "fx": [{"type": "stars", "n": 40}],
     "objects": [{"id": "s10w", "x": 270, "y": 600, "svg": light_wave(), "anim": {"drift": [140, 0]}},
                 {"id": "s10w2", "x": 270, "y": 600, "svg": light_wave(150, 420, "#FF8A6B", 8), "anim": {"drift": [140, 0]}},
                 {"id": "s10s", "x": 270, "y": 600, "svg": f"<circle r='4' fill='{GLOW}'/>", "anim": {"pulse": 0.4, "period": 0.6}},
                 {"id": "s10d", "x": 270, "y": 480, "svg": FADE, "opacity": 0, "front": True,
                  "keys": [{"at": "the lights go out", "opacity": 0.6, "dur": 0.5}, {"at": "You're now smaller", "opacity": 0.25, "dur": 0.6}]}]},
    # 11. An ocean wave rolls past a pebble (no hero).
    {"start": "like an ocean wave", "bg": "dusk", "camera": "push", "transition": "cut",
     "props": SEA,
     "fx": [{"type": "dust", "n": 10, "color": "#F4F1FF"}],
     "objects": [{"id": "s11p", "x": 270, "y": 800, "svg": PEBBLE, "scale": 1.4},
                 {"id": "s11w", "x": -200, "y": 780, "svg": WAVE, "scale": 1.3, "front": True,
                  "keys": [{"at": "like an ocean wave", "x": 760, "dur": 2.0, "ease": "linear", "sfx": "whoosh"}]}]},
    # 12. Colors fade, then shapes, then everything: the bedroom goes dark (no hero).
    {"start": "Color fades", "bg": "warm_interior", "camera": "pull", "transition": "none", "slowmo": True,
     "fx": [{"type": "glitch"}, {"type": "dust", "n": 18}],
     "objects": [{"id": "s12b", "x": 330, "y": 812, "svg": BED, "anim": {"sway": 1, "period": 3},
                  "keys": [{"at": "Then shapes", "opacity": 0.2, "dur": 0.8}]},
                 {"id": "s12k", "x": 270, "y": 480, "svg": FADE, "opacity": 0, "front": True,
                  "keys": [{"at": "Then shapes", "opacity": 0.5, "dur": 0.6}, {"at": "Then everything", "opacity": 1, "dur": 0.6}]}]},
    # 13. The bottom: atom size.
    {"start": "Ten billion times smaller", "bg": "space", "camera": "reveal", "zoom": 2.2, "cx": 270, "cy": 700, "transition": "zoom",
     "fx": [{"type": "warp", "x": 270, "y": 600, "n": 40, "speed": 0.8, "color": GLOW}],
     "objects": atom_objs("s13", 270, 790, spin=25),
     "actors": [hero(270, 300, 0.8, shadow=False, pose="fall", face="shocked",
                     keys=[{"at": "Ten billion", "y": 640, "dur": 1.6, "ease": "in"},
                           {"at": "reach the bottom", "pose": "crouch", "face": "determined", "dur": 0.12, "sfx": "thud"}])]},
    # 14. A single hair: a brown band across the planet (no hero).
    {"start": "A single human hair", "bg": "earth_orbit", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "stars", "n": 50, "speed": 0.4}],
     "objects": [{"id": "s14h", "x": 270, "y": 720, "svg": HAIR, "rot": -14, "anim": {"sway": 1.5, "period": 4}}]},
    # 15. The atom: almost completely empty; tiny hero for scale.
    {"start": "And the atom in front", "bg": "void", "camera": "reveal", "zoom": 2.6, "cx": 270, "cy": 600, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 4, "opacity": 0.12, "color": GLOW}, {"type": "dust", "n": 20, "color": GLOW}],
     "objects": atom_objs("s15", 270, 600, spin=30),
     "actors": [hero(90, 820, 0.35, shadow=False, pose="point", face="shocked", look=0.8)]},
    # 16. Stadium with a pea in the middle (no hero).
    {"start": "If it were a football", "bg": "stadium", "camera": "zoom_in", "zoom": 1.8, "cx": 270, "cy": 760, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "pulse", "x": 270, "y": 760, "r": 30, "period": 1.0, "color": "#C8FF4D"}],
     "objects": [{"id": "s16p", "x": 270, "y": 760, "svg": PEA, "scale": 1.2, "anim": {"pulse": 0.2, "period": 0.8}}]},
    # 17. Everything is built like this: a city glowing with atoms (no hero).
    {"start": "Everything you've ever", "bg": "city_day", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5}],
     "objects": [o for i, (x, y) in enumerate([(110, 560), (300, 470), (430, 680), (200, 720)])
                 for o in atom_objs(f"s17a{i}", x, y, orb=ORB_S, nuc=NUC_S, spin=60 + i * 15)]},
    # 18. Loop: the snapping hand made of atoms, same glow as the opening.
    s18,
]

hud = [
    {"type": "title", "at": 0.05, "until": "You snap your fingers", "small": "WHAT IF YOU SHRANK TO", "text": "ATOM SIZE?",
     "color": GLOW, "size": 104, "top": 150},
    ttl("A thousand times smaller", "and your bedroom", "×1,000", small="ANT SIZE", color="#C8FF4D", size=100),
    ttl("A million times smaller", "Water feels", "×1,000,000", small="BACTERIUM SIZE", color="#7EDC8A", size=84),
    ttl("Ten billion times smaller", "A single human hair", "ATOM SIZE", small="×10,000,000,000", color=GLOW, size=96),
    ttl("seven hundred", "And the atom in front", "700 KM WIDE", small="ONE HUMAN HAIR", color=AMBER, size=88),
    ttl("almost completely empty", "If it were a football", "EMPTY", small="ALMOST COMPLETELY", color="#FFD27A", size=110),
]

ep.update({
    "ep": 58,
    "voiceover": "voiceover.wav",
    "accent": GLOW,
    "show_ep": False,
    "thumbnail": "almost completely empty+0.4",
    "highlights": {"ant": "green", "bacterium": "green", "thick as honey": "amber", "smaller than a single wave of light": "amber",
                   "seven hundred kilometers": "amber", "almost completely empty": "green", "a pea": "green"},
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/unknown.mp3", "at": "At a billion"},
              {"track": "music/find-you.mp3", "at": "And the atom in front"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "you stop dead", "amp": 12, "dur": 0.4},
               {"at": "reach the bottom", "amp": 16, "dur": 0.5}],
    "flashes": [{"at": "the whole world", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
