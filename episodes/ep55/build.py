import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"

# --- props -----------------------------------------------------------------
BUS = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
       f"<rect x='-90' y='-70' width='180' height='70' rx='12' fill='#FFC93C'/>"
       + "".join(f"<rect x='{-78 + i*36}' y='-60' width='26' height='24' fill='#9BF6FF'/>" for i in range(5))
       + f"<rect x='-90' y='-28' width='180' height='8' fill='{INK}' stroke='none'/>"
       f"<circle cx='-52' cy='2' r='15' fill='#2A2633'/><circle cx='52' cy='2' r='15' fill='#2A2633'/></g>")
BUG = (f"<g stroke='{INK}' stroke-width='3'><ellipse cx='-7' cy='-7' rx='8' ry='5' fill='#F4F1FF' opacity='.85'/>"
       f"<ellipse cx='7' cy='-7' rx='8' ry='5' fill='#F4F1FF' opacity='.85'/><ellipse rx='6' ry='9' fill='#2A2633'/></g>")
SPLAT = f"<path d='M0 -10 L4 -3 L11 -4 L6 2 L9 9 L1 5 L-6 10 L-5 2 L-11 -2 L-3 -3 Z' fill='#C8FF4D' stroke='{INK}' stroke-width='3'/>"
BED = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
       f"<rect x='-150' y='-60' width='300' height='50' rx='10' fill='#6B4A3A'/>"
       f"<rect x='-140' y='-90' width='280' height='36' rx='14' fill='#F4F1FF'/>"
       f"<rect x='-140' y='-98' width='70' height='30' rx='12' fill='#FFE9A8'/>"
       f"<rect x='-40' y='-92' width='180' height='40' rx='14' fill='#7FB3FF'/>"
       f"<rect x='-160' y='-150' width='22' height='150' rx='6' fill='#6B4A3A'/>"
       f"<path d='M-140 -10 L-140 0 M140 -10 L140 0' stroke-width='10'/></g>")
THERMO = (f"<g stroke='{INK}' stroke-width='7'>"
          f"<rect x='-34' y='-300' width='68' height='420' rx='34' fill='#F4F1FF'/>"
          f"<circle cx='0' cy='150' r='62' fill='#FF6B6B'/></g>"
          + "".join(f"<path d='M40 {-260 + i*60} L70 {-260 + i*60}' stroke='{INK}' stroke-width='6'/>"
                    f"<text x='84' y='{-250 + i*60}' {FONT} font-size='30' fill='#F4F1FF'>{-6*(6-i)}°</text>" for i in range(7)))
# mercury column: anchored at its bottom (y=0) so scaling down shrinks it toward the bulb
MERCURY = "<rect x='-18' y='-380' width='36' height='380' rx='18' fill='#FF6B6B'/>"
MOUNTAIN = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
            f"<path d='M-300 0 L-40 -420 L30 -330 L80 -380 L320 0 Z' fill='#5B6C8F'/>"
            f"<path d='M-40 -420 L-100 -320 L-60 -330 L-30 -290 L10 -340 L30 -330 Z' fill='#F4F1FF'/>"
            f"<path d='M80 -380 L50 -330 L80 -340 L110 -320 Z' fill='#F4F1FF'/></g>")
FLAG = f"<path d='M0 0 L0 -50' stroke='{INK}' stroke-width='5'/><path d='M0 -50 L30 -42 L0 -34 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='3'/>"
O2BAR = (f"<g stroke='{INK}' stroke-width='6'><rect x='-150' y='-26' width='300' height='52' rx='14' fill='#2A2633'/></g>"
         f"<text x='0' y='-40' text-anchor='middle' {FONT} font-size='30' fill='#9BF6FF'>OXYGEN</text>")
O2FILL = "<rect x='0' y='-18' width='284' height='36' rx='10' fill='#9BF6FF'/>"
JET = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
       f"<path d='M-170 -10 Q-170 -34 -140 -34 L150 -34 Q200 -30 210 0 Q200 26 150 26 L-140 26 Q-170 26 -170 -10 Z' fill='#F4F1FF'/>"
       f"<path d='M-20 0 L-90 90 L-50 90 L50 0 Z' fill='#C9C4D9'/><path d='M-20 -20 L-80 -100 L-50 -100 L40 -20 Z' fill='#C9C4D9'/>"
       f"<path d='M-150 -30 L-180 -100 L-140 -100 L-110 -30 Z' fill='#FF6B6B'/></g>"
       + "".join(f"<circle cx='{-100 + i*36}' cy='-12' r='8' fill='#9BF6FF' stroke='{INK}' stroke-width='3'/>" for i in range(7)))
VULTURE = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
           f"<path d='M-150 -10 Q-80 -70 0 -10 Q80 -70 150 -10 Q80 -30 0 10 Q-80 -30 -150 -10 Z' fill='#5A3E2B'/>"
           f"<ellipse cx='0' cy='6' rx='34' ry='22' fill='#7A5A40'/>"
           f"<circle cx='42' cy='-6' r='14' fill='#E8C9A8'/><path d='M54 -8 L70 -2 L54 2 Z' fill='#FFB547'/>"
           f"<circle cx='45' cy='-9' r='3' fill='{INK}'/></g>")
SWIFT = (f"<g stroke='{INK}' stroke-width='4' stroke-linejoin='round'>"
         f"<path d='M-110 30 Q-50 -10 0 -6 Q50 -10 110 30 Q50 6 10 10 L30 50 L0 26 L-30 50 L-10 10 Q-50 6 -110 30 Z' fill='#2A2633'/>"
         f"<circle cx='0' cy='-6' r='12' fill='#2A2633'/><circle cx='4' cy='-9' r='3' fill='#F4F1FF' stroke='none'/></g>")
MOON = f"<circle r='70' fill='#FFE9A8' stroke='{INK}' stroke-width='6'/><circle cx='-20' cy='-10' r='12' fill='#F0D58A'/><circle cx='22' cy='20' r='9' fill='#F0D58A'/>"
ZZZ = f"<text x='0' y='0' {FONT} font-size='44' fill='#9BF6FF' stroke='{INK}' stroke-width='3'>z z z</text>"
CLOUD = (f"<g fill='#F4F1FF' stroke='{INK}' stroke-width='5'><circle cx='-40' cy='0' r='34'/><circle cx='10' cy='-18' r='44'/>"
         f"<circle cx='56' cy='4' r='30'/><rect x='-74' y='0' width='160' height='34' rx='16'/></g>")
HOUSE = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
         f"<rect x='-90' y='-140' width='180' height='140' fill='#E8D7C0'/><path d='M-110 -136 L0 -220 L110 -136 Z' fill='#C0504D'/>"
         f"<rect x='-20' y='-80' width='44' height='80' fill='#6B4A3A'/><rect x='-70' y='-110' width='36' height='36' fill='#9BF6FF'/>"
         f"<rect x='34' y='-110' width='36' height='36' fill='#9BF6FF'/></g>")
GRASS = ("<rect x='0' y='790' width='540' height='160' fill='#3FAE6A'/>"
         + "".join(f"<path d='M{x} 792 L{x+6} 776 L{x+12} 792' fill='#2E8F55' stroke='{INK}' stroke-width='2'/>" for x in range(0, 540, 30)))
GAP = f"<path d='M-16 0 L16 0 M0 -40 L0 0 M-10 -30 L0 -40 L10 -30 M-10 -10 L0 0 L10 -10' stroke='#FFD27A' stroke-width='5' fill='none' stroke-linecap='round'/>"
DARK = "<rect x='0' y='0' width='540' height='960' fill='#0B0A12' opacity='.55'/>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "shadow": False}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#FFD27A", size=90, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def clouds(pfx, n, vy, y0=420, sc=0.8):
    return [{"id": f"{pfx}{i}", "x": 60 + i * 200, "y": y0 + 170 * (i % 2), "scale": sc - 0.15 * (i % 2), "svg": CLOUD,
             "anim": {"drift": [-120, vy], "bob": 4, "period": 2.0}} for i in range(n)]


def bugs(pfx, n, at, tx, ty):
    """Bugs flying in from the right and hitting a point."""
    return [{"id": f"{pfx}{i}", "x": 560 + 40 * i, "y": ty - 120 + 70 * i, "scale": 1.1, "svg": BUG, "front": True,
             "anim": {"bob": 6, "period": 0.2},
             "keys": [{"at": f"{at}+{0.35*i:.2f}", "x": tx + 8 * i, "y": ty + 10 * (i % 2) - 10, "dur": 0.35, "ease": "in", **({"sfx": "click"} if i == 0 else {})}]}
            for i in range(n)]


scenes = [
    # 1. Sky: you soar sideways through the clouds.
    {"bg": "sky", "transition": "none", "camera": "drift",
     "fx": [{"type": "speedlines", "dir": "left", "n": 10, "speed": 1.4}],
     "objects": clouds("c1", 3, 0, y0=480),
     "actors": [hero(150, 600, 1.2, pose="reach_up", face="happy", rot=78,
                     keys=[{"at": 0.2, "y": 570, "dur": 1.5, "ease": "inout"},
                           {"at": "never land", "face": "shocked", "dur": 0.15}])]},
    # 2. City from above: the school bus crawls, a tiny you zips past (wide).
    {"start": "Day one is amazing", "bg": "city_day", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "left", "n": 6, "speed": 1.0}],
     "objects": [{"id": "bus2", "x": 130, "y": 812, "svg": BUS, "anim": {"bob": 1.5, "period": 0.3},
                  "keys": [{"at": "Day one is amazing", "x": 220, "dur": 5.0, "ease": "linear"}]}],
     "actors": [hero(-40, 640, 0.7, pose="reach_up", face="happy", rot=80,
                     keys=[{"at": "You skip the bus", "x": 600, "dur": 1.6, "ease": "in", "sfx": "swish"}])]},
    # 3. Close-up: bugs splat on your face.
    {"start": "with a face full of bugs", "bg": "sky", "camera": "closeup", "focus": "hero", "zoom": 2.2, "focus_y": 470, "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "left", "n": 12, "speed": 1.8}, {"type": "clouds", "speed": 2.5, "opacity": 0.5}],
     "actors": [hero(200, 640, 1.3, pose="idle", face="determined",
                     keys=[{"at": "face full of bugs+0.2", "face": "shocked", "dur": 0.1}])],
     "objects": bugs("b3", 3, "with a face full", 255, 410)},
    # 4. Night one: you hover a hand's width above your bed.
    {"start": "Night one", "bg": "warm_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 14, "speed": 0.5}, {"type": "pulse", "x": 300, "y": 690, "r": 40, "period": 1.2, "color": "#9BF6FF"}],
     "objects": [{"id": "bed4", "x": 300, "y": 808, "svg": BED},
                 {"id": "gap4", "x": 300, "y": 712, "svg": GAP, "front": True, "opacity": 0,
                  "keys": [{"at": "and hover", "opacity": 1, "dur": 0.3}], "anim": {"pulse": 0.15, "period": 0.6}}],
     "actors": [hero(430, 655, 1.1, pose="idle", face="neutral", rot=-90,
                     keys=[{"at": "Night one+0.3", "y": 640, "dur": 0.6},
                           {"at": "and hover", "y": 650, "face": "bored", "dur": 0.6, "ease": "inout"}])]},
    # 5. Going up: tiny you rising, clouds falling past (wide).
    {"start": "So you go up instead", "bg": "sky", "camera": "tilt_up", "from_y": 640, "to_y": 380, "zoom": 1.25, "transition": "zoom",
     "fx": [{"type": "dust", "n": 20, "speed": 1.4, "color": "#F4F1FF"}],
     "objects": clouds("c5", 3, 140, y0=260, sc=0.7),
     "actors": [hero(260, 820, 0.6, pose="reach_up", face="determined",
                     keys=[{"at": "So you go up instead", "y": 520, "dur": 3.5, "ease": "linear", "sfx": "whoosh"}])]},
    # 6. Thermometer: the red column drops (no hero).
    {"start": "Every kilometer", "bg": "void", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 640, "transition": "cut",
     "fx": [{"type": "snow", "n": 40, "speed": 0.8}],
     "objects": [{"id": "th6", "x": 230, "y": 660, "svg": THERMO},
                 {"id": "mc6", "x": 230, "y": 810, "svg": MERCURY, "front": True,
                  "keys": [{"at": "Every kilometer+0.3", "scale": 0.35, "dur": 2.5, "ease": "out"}],
                  "anim": {"flicker": 0.08, "period": 0.5}}]},
    # 7. Everest: peak in a blizzard, tiny you shivering, oxygen bar drains to a third (wide).
    {"start": "By the height", "bg": "snow", "camera": "reveal", "cx": 240, "cy": 430, "zoom": 1.9, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "snow", "n": 70, "speed": 2.2}, {"type": "speedlines", "dir": "left", "n": 5, "speed": 0.8}],
     "objects": [{"id": "mt7", "x": 270, "y": 830, "svg": MOUNTAIN},
                 {"id": "fl7", "x": 230, "y": 412, "svg": FLAG, "anim": {"sway": 8, "period": 0.3}},
                 {"id": "ob7", "x": 270, "y": 700, "svg": O2BAR, "front": True},
                 {"id": "of7", "x": 128, "y": 700, "svg": O2FILL, "front": True,
                  "keys": [{"at": "only a third", "scale": 0.34, "dur": 1.0, "ease": "out", "sfx": "buzz"}],
                  "anim": {"flicker": 0.15, "period": 0.4}}],
     "actors": [hero(170, 470, 0.45, pose="tired", face="worried", rot=6,
                     keys=[{"at": "every breath", "rot": -6, "dur": 0.3}])]},
    # 8. Eleven kilometers: a jet roars past, then a vulture (no hero).
    {"start": "At eleven kilometers", "bg": "earth_orbit", "camera": "drift", "transition": "zoom",
     "fx": ["stars", {"type": "speedlines", "dir": "left", "n": 6, "speed": 1.2}],
     "objects": [{"id": "jet8", "x": 700, "y": 430, "svg": JET,
                  "keys": [{"at": "a jet roars past", "x": -260, "dur": 2.2, "ease": "linear", "sfx": "whoosh"}]},
                 {"id": "vu8", "x": 680, "y": 560, "svg": VULTURE, "scale": 1.1, "anim": {"bob": 10, "period": 0.8},
                  "keys": [{"at": "and so does a vulture", "x": 300, "dur": 1.6, "ease": "out"},
                           {"at": "hit a plane", "rot": -25, "x": 260, "dur": 0.2, "ease": "back"}]}]},
    # 9. Blackout: you tumble down through the dark.
    {"start": "Then everything goes dark", "bg": "void", "camera": "tilt_down", "from_y": 360, "to_y": 640, "zoom": 1.2, "transition": "flash",
     "props": DARK,
     "fx": ["glitch", {"type": "speedlines", "dir": "right", "n": 8, "speed": 1.6}],
     "objects": clouds("c9", 2, -200, y0=600, sc=0.6),
     "actors": [hero(250, 380, 1.0, pose="fall", face="sad", rot=0,
                     keys=[{"at": "Then everything goes dark", "rot": 360, "y": 760, "dur": 3.2, "ease": "linear"},
                           {"at": "drift all the way down", "rot": 720, "dur": 2.0, "ease": "out"}])]},
    # 10. The lawn: you wake up floating just above the grass.
    {"start": "and wake up floating", "bg": "day_park", "camera": "push", "transition": "cut",
     "props": GRASS,
     "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.5, "y0": 140},
            {"type": "pulse", "x": 270, "y": 790, "r": 30, "period": 1.0, "color": "#FFD27A"}],
     "objects": [{"id": "hs10", "x": 450, "y": 790, "svg": HOUSE, "scale": 0.6},
                 {"id": "gp10", "x": 230, "y": 770, "svg": GAP, "front": True, "scale": 0.7, "opacity": 0,
                  "keys": [{"at": "above the grass", "opacity": 1, "dur": 0.25}], "anim": {"pulse": 0.2, "period": 0.5}}],
     "actors": [hero(360, 735, 1.15, pose="idle", face="neutral", rot=-90,
                     keys=[{"at": "and wake up floating+0.4", "face": "shocked", "dur": 0.15},
                           {"at": "above the grass", "y": 742, "dur": 0.8, "ease": "inout"}])]},
    # 11. The common swift loops across the dusk sky (no hero).
    {"start": "Your new life coach", "bg": "dusk", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "rays", "x": 270, "y": 640, "spin": 6, "opacity": 0.12}, {"type": "dust", "n": 16, "color": "#FFE9A8"}],
     "objects": [{"id": "sw11", "x": 600, "y": 560, "svg": SWIFT, "scale": 1.4, "anim": {"sway": 14, "period": 0.5},
                  "keys": [{"at": "Your new life coach", "x": 260, "y": 480, "dur": 2.0, "ease": "out", "arc": 60}]},
                 {"id": "sw11b", "x": -80, "y": 650, "svg": SWIFT, "scale": 0.7, "anim": {"sway": 14, "period": 0.45, "drift": [60, -10]}}]},
    # 12. Night: the swift snaps up bugs and naps on the wing past the Moon (no hero).
    {"start": "It eats bugs in flight", "bg": "night_city", "camera": "push", "transition": "cut",
     "fx": ["stars", {"type": "embers", "n": 18, "speed": 0.5, "color": "#C8FF4D"}],
     "objects": [{"id": "mn12", "x": 380, "y": 330, "svg": MOON, "anim": {"pulse": 0.03, "period": 3}},
                 {"id": "sw12", "x": 120, "y": 500, "svg": SWIFT, "scale": 1.3, "anim": {"sway": 8, "period": 0.6, "drift": [40, 0]}},
                 {"id": "zz12", "x": 170, "y": 420, "svg": ZZZ, "opacity": 0, "front": True,
                  "keys": [{"at": "sleeps up there", "opacity": 1, "dur": 0.4}], "anim": {"bob": 8, "drift": [40, -10], "period": 1.0}}]},
    # 13. Loop: the opening sky shot, mouth open, a bug flies in.
    {"start": "So breakfast is easy", "bg": "sky", "camera": "drift", "transition": "zoom",
     "fx": [{"type": "speedlines", "dir": "left", "n": 10, "speed": 1.4}],
     "objects": clouds("c13", 3, 0, y0=480) + bugs("b13", 1, "keep your mouth open", 300, 460),
     "actors": [hero(150, 600, 1.2, pose="reach_up", face="happy", rot=78,
                     keys=[{"at": "keep your mouth open", "face": "shocked", "dur": 0.15},
                           {"at": "end:mouth open", "face": "smug", "dur": 0.2}])]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Day one is amazing", "small": "WHAT IF YOU COULD FLY...", "text": "BUT NEVER LAND?",
     "color": "#9BF6FF", "size": 70, "top": 150},
    mtitle("eighty kilometers", "Night one", "80 KM/H", small="RACING PIGEON SPEED", color="#C8FF4D", size=96),
    mtitle("only a third", "At eleven kilometers", "1/3 THE OXYGEN", small="TOP OF EVEREST", color="#9BF6FF", size=78),
    mtitle("At eleven kilometers", "Then everything goes dark", "11 KM UP", small="JET ALTITUDE", color="#FFD27A", size=96),
    mtitle("ten months", "It eats bugs in flight", "10 MONTHS", small="IN THE AIR WITHOUT LANDING", color="#FFD27A", size=100),
]

ep.update({
    "ep": 55,
    "voiceover": "voiceover.wav",
    "accent": "#9BF6FF",
    "show_ep": False,
    "thumbnail": "above the grass+0.6",
    "highlights": {"never land": "amber", "eighty kilometers an hour": "green", "colder than your freezer": "amber",
                   "a third of the oxygen": "amber", "ten months": "green", "keep your mouth open": "green"},
    "music": [{"track": "music/from-here.mp3", "at": 0},
              {"track": "music/unknown.mp3", "at": "By the height"},
              {"track": "music/lost-islands.mp3", "at": "Your new life coach"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "hit a plane", "amp": 14, "dur": 0.5},
               {"at": "above the grass", "amp": 10, "dur": 0.4, "sfx": "thud"}],
    "flashes": [{"at": "hit a plane", "dur": 0.12, "color": "#fff"}],
    "sfx": [{"name": "glitch", "at": "Then everything goes dark", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
