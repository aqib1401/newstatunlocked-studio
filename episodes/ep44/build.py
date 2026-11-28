import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FLOAT = {"shadow": False}


def moon(r, glow=True):
    g = f"<circle r='{r*1.25:.0f}' fill='#F4F1FF' opacity='.12'/><circle r='{r*1.1:.0f}' fill='#F4F1FF' opacity='.12'/>" if glow else ""
    craters = "".join(f"<circle cx='{r*cx:.0f}' cy='{r*cy:.0f}' r='{r*cr:.0f}' fill='#C9C4D8' stroke='{INK}' stroke-width='{max(2, r*0.025):.0f}'/>"
                      for cx, cy, cr in [(-0.35, -0.3, 0.18), (0.3, 0.1, 0.24), (-0.1, 0.45, 0.12), (0.4, -0.45, 0.1), (-0.5, 0.2, 0.09)])
    return g + f"<circle r='{r}' fill='#E9E6F2' stroke='{INK}' stroke-width='{max(3, r*0.04):.0f}'/>" + craters


def earth(r):
    k = r / 150
    return (f"<circle r='{r}' fill='#2F6FD6' stroke='{INK}' stroke-width='{max(3, 7*k):.0f}'/>"
            f"<g transform='scale({k:.3f})'>"
            f"<path d='M-100 -80 q50 -40 90 -10 q20 50 -20 80 q-40 30 -70 -10 z' fill='#6BCB77' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M30 20 q60 -20 80 30 q-10 70 -60 90 q-40 -50 -20 -120 z' fill='#6BCB77' stroke='{INK}' stroke-width='5'/></g>")


SUN = ("".join(f"<rect x='-8' y='-150' width='16' height='40' rx='8' fill='#FFD27A' transform='rotate({i*30})'/>" for i in range(12))
       + f"<circle r='95' fill='#FFD27A' stroke='{INK}' stroke-width='6'/><circle r='70' fill='#FFE7A8'/>")
BOOK = (f"<rect x='-46' y='-34' width='92' height='64' rx='5' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
        f"<path d='M0 -34 L0 30' stroke='{INK}' stroke-width='3'/>"
        + "".join(f"<path d='M{-38 + (k//4)*44} {-22 + (k%4)*13} l30 0' stroke='#9AA3C4' stroke-width='3'/>" for k in range(8)))
BEACH = (f"<rect x='-20' y='560' width='580' height='240' fill='#2F6FD6'/>"
         f"<path d='M-20 790 Q270 760 560 790 L560 980 L-20 980 Z' fill='#F2D9A2' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='360' y='700' width='12' height='90' fill='#6B4A3A' stroke='{INK}' stroke-width='3'/>"
         f"<path d='M300 712 Q366 650 432 712 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/>"
         f"<rect x='70' y='760' width='90' height='16' rx='6' fill='#5BE7FF' stroke='{INK}' stroke-width='3'/>")
SEA_RISE = (f"<path d='M-300 0 Q-225 -30 -150 0 T0 0 T150 0 T300 0 L300 500 L-300 500 Z' fill='#3E86F0' stroke='{INK}' stroke-width='5' opacity='.95'/>"
            f"<path d='M-300 0 Q-225 -30 -150 0 T0 0 T150 0 T300 0' fill='none' stroke='#F4F1FF' stroke-width='8'/>")
WAVE = (f"<path d='M-420 300 L-420 -40 Q-200 -120 -40 -260 Q60 -330 140 -250 Q90 -230 80 -180 Q160 -160 200 -90 Q260 40 420 120 L420 300 Z' "
        f"fill='#2F6FD6' stroke='{INK}' stroke-width='7'/>"
        f"<path d='M-40 -260 Q60 -330 140 -250 Q90 -230 80 -180' fill='none' stroke='#F4F1FF' stroke-width='12' stroke-linecap='round'/>"
        + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#F4F1FF'/>" for x, y, r in [(150, -270, 10), (175, -240, 7), (120, -300, 8)]))
BULGE = f"<ellipse rx='230' ry='150' fill='#5BA8FF' opacity='.55' stroke='#BFE3FF' stroke-width='4' stroke-dasharray='12 8'/>"
GROUND = (f"<rect x='-300' y='0' width='600' height='200' fill='#6BCB77' stroke='{INK}' stroke-width='6'/>"
          f"<rect x='-300' y='30' width='600' height='170' fill='#8B6A4A'/>"
          + "".join(f"<path d='M{x} 60 l40 30 l-30 40' stroke='#6B4A3A' stroke-width='5' fill='none'/>" for x in (-220, -60, 120)))
VOLCANO = (f"<path d='M-150 0 L-40 -180 L40 -180 L150 0 Z' fill='#7A5A4A' stroke='{INK}' stroke-width='6'/>"
           f"<path d='M-40 -180 Q0 -150 40 -180 L28 -140 Q0 -120 -18 -150 Z' fill='#FF6B3D' stroke='{INK}' stroke-width='4'/>"
           f"<path d='M-20 -150 Q-30 -90 -60 -40 M15 -140 Q25 -80 55 -30' stroke='#FF8A3D' stroke-width='9' fill='none' stroke-linecap='round'/>")
LAVA = f"<circle r='16' fill='#FF8A3D' stroke='{INK}' stroke-width='4'/><circle r='7' fill='#FFD27A'/>"
IO = (f"<circle r='120' fill='#F2D35B' stroke='{INK}' stroke-width='6'/>"
      + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' stroke='{INK}' stroke-width='3'/>"
                for x, y, r, c in [(-50, -40, 22, '#E0743A'), (40, 20, 18, '#C9462E'), (-10, 60, 14, '#F7F0C0'), (60, -60, 12, '#E0743A'), (-70, 30, 10, '#C9462E')]))
CLOUD = f"<g fill='#FFD7A8' opacity='.9'><circle cx='-40' r='34'/><circle cx='0' cy='-14' r='42'/><circle cx='44' r='32'/></g>"
CITY_SIL = "".join(f"<rect x='{x}' y='{y}' width='{w}' height='{900-y}' fill='#2A2440' stroke='{INK}' stroke-width='3'/>"
                   for x, y, w in [(10, 640, 70), (90, 600, 60), (160, 660, 80), (250, 580, 50), (310, 630, 90), (410, 600, 70), (480, 650, 70)])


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


scenes = [
    # 1. Opening: a giant Moon rising over the night city.
    {"bg": "night_city", "transition": "none",
     "fx": [{"type": "stars", "n": 90}, {"type": "rays", "x": 270, "y": 560, "spin": 5, "opacity": 0.10, "color": "#F4F1FF"}],
     "cam_start": {"zoom": 1.3, "cx": 270, "cy": 620},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 3.0, "ease": "out"}],
     "objects": [{"id": "m1", "x": 270, "y": 760, "svg": moon(210), "anim": {"spin": 3},
                  "keys": [{"at": 0, "y": 560, "dur": 3.2, "ease": "out"}]}],
     "front_props": CITY_SIL},
    # 2. You step outside: tiny you on the hill, the Moon fills the sky.
    {"start": "You step outside", "bg": "forest", "camera": "reveal", "focus": "hero", "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "stars", "n": 50}, {"type": "dust", "n": 20, "color": "#F4F1FF"}],
     "objects": [{"id": "m2", "x": 270, "y": 500, "svg": moon(230), "anim": {"pulse": 0.02, "period": 2.0}}],
     "actors": [hero(150, 820, 0.75, pose="idle", face="neutral", look=0.6,
                     keys=[{"at": "it fills the sky", "pose": "point", "face": "shocked", "dur": 0.15}])]},
    # 3. Bright enough to read a book at midnight.
    {"start": "bright enough to read", "bg": "snow", "camera": "closeup", "focus": "hero", "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "snow", "n": 30}, {"type": "rays", "x": 420, "y": 300, "spin": 4, "opacity": 0.16, "color": "#F4F1FF"}],
     "objects": [{"id": "bk", "x": 0, "y": 0, "svg": BOOK, "front": True, "keys": [{"at": 0, "attach": "hero.hand", "dx": 0, "dy": -20}]}],
     "actors": [hero(230, 810, 1.3, pose="hold", face="happy", look=0.3)]},
    # 4. Until you check the beach: the sea creeps up the sand.
    {"start": "Beautiful", "bg": "void", "camera": "drift", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "bubbles", "n": 12}],
     "props": BEACH,
     "objects": [{"id": "m4", "x": 390, "y": 430, "svg": moon(110), "anim": {"pulse": 0.03, "period": 1.5}},
                 {"id": "sea", "x": 270, "y": 820, "front": True, "svg": SEA_RISE, "anim": {"bob": 6, "period": 1.2},
                  "keys": [{"at": "until you check the beach", "y": 690, "dur": 2.0, "ease": "inout"}]}]},
    # 5. Ten times closer, a thousand times stronger: the ocean bulge.
    {"start": "The pull that makes tides", "bg": "space", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 600, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 200, "y": 650, "r": 60, "period": 1.0, "color": "#5BA8FF"}],
     "objects": [{"id": "bul", "x": 220, "y": 650, "svg": BULGE, "anim": {"pulse": 0.06, "period": 0.9}},
                 {"id": "ea", "x": 200, "y": 650, "svg": earth(130), "anim": {"spin": 12}},
                 {"id": "m5", "x": 440, "y": 460, "scale": 0.5, "svg": moon(90),
                  "keys": [{"at": "so ten times closer", "x": 390, "y": 500, "scale": 1.0, "dur": 1.0, "ease": "inout"}]}]},
    # 6. Bulges hundreds of meters tall roll over the city.
    {"start": "The oceans pile up", "bg": "city_day", "camera": "static", "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "right", "speed": 1.2}, {"type": "rain", "n": 30, "color": "#BFE3FF"}],
     "objects": [{"id": "wv", "x": -260, "y": 720, "front": True, "svg": WAVE, "anim": {"bob": 10, "period": 0.8},
                  "keys": [{"at": "pile up into bulges", "x": 320, "dur": 3.4, "ease": "inout", "sfx": "whoosh"}]}]},
    # 7. Even today the ground under your feet rises and falls.
    {"start": "And it's not just water", "bg": "day_park", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": ["clouds"],
     "objects": [{"id": "gr", "x": 270, "y": 812, "front": False, "svg": GROUND, "anim": {"bob": 14, "period": 1.6}}],
     "actors": [hero(250, 812, 1.25, pose="idle", face="neutral", look=0.2, **FLOAT,
                     keys=[{"at": "rises and falls", "lift": 14, "pose": "shrug", "face": "shocked", "dur": 0.8, "ease": "inout"},
                           {"at": "every day", "lift": 0, "dur": 0.8, "ease": "inout"}])]},
    # 8. Ten times closer: the rock stretches and volcanoes wake.
    {"start": "Ten times closer, the rock", "bg": "desert", "camera": "drift", "transition": "flash",
     "fx": [{"type": "embers", "n": 50, "speed": 1.4}, {"type": "alarm", "period": 1.2}],
     "objects": [{"id": "v1", "x": 150, "y": 830, "svg": VOLCANO},
                 {"id": "v2", "x": 410, "y": 840, "scale": 0.75, "svg": VOLCANO}]
     + [{"id": f"lv{i}", "x": 150 if i < 3 else 410, "y": 650 if i < 3 else 700, "front": True, "scale": 0.0, "svg": LAVA,
         "keys": [{"at": f"waking up volcanoes+{0.12*i:.2f}", "scale": 1.0, "x": (150 if i < 3 else 410) + (-60 + 60 * (i % 3)),
                   "y": (650 if i < 3 else 700) - 200, "dur": 0.7, "ease": "out", "arc": 60}]} for i in range(6)]},
    # 9. Io, Jupiter's volcano moon.
    {"start": "It's the same reason", "bg": "space", "camera": "pull", "transition": "zoom",
     "fx": ["stars", {"type": "embers", "n": 25, "color": "#FFB547"}],
     "props": "<circle cx='560' cy='300' r='260' fill='#D9A066' stroke='#141218' stroke-width='8'/>"
              "<path d='M310 220 Q560 200 800 240 M300 320 Q560 300 800 340 M320 420 Q560 400 800 440' stroke='#B5763A' stroke-width='22' fill='none'/>",
     "objects": [{"id": "io", "x": 230, "y": 620, "svg": IO, "anim": {"spin": 10, "pulse": 0.03, "period": 1.0}}]},
    # 10. Now the strangest part: 4.5 billion years ago, a huge young Moon.
    {"start": "Now the strangest part", "bg": "earth_orbit", "camera": "reveal", "cx": 270, "cy": 470, "zoom": 2.0, "transition": "flash",
     "fx": [{"type": "glitch"}, "stars"],
     "objects": [{"id": "m10", "x": 270, "y": 440, "svg": moon(200), "anim": {"spin": 4, "bob": 6, "period": 2.0}}]},
    # 11. A whole day lasted only a few hours: the Sun zips across the sky.
    {"start": "and a whole day", "bg": "dusk", "camera": "static", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 4}],
     "objects": [{"id": "sun", "x": 40, "y": 700, "scale": 0.5, "svg": SUN, "anim": {"spin": 90},
                  "keys": [{"at": "a whole day", "x": 270, "y": 420, "dur": 0.9, "ease": "out"},
                           {"at": "only a few hours", "x": 520, "y": 720, "dur": 0.9, "ease": "in"}]}]},
    # 12. Drifting away ever since: the Moon shrinks into the stars.
    {"start": "It's been drifting away", "bg": "space", "camera": "static", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "stars", "n": 120, "speed": 1.2}],
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560}, {"at": "ever since", "zoom": 1.1, "dur": 3.0}],
     "objects": [{"id": "ea12", "x": 120, "y": 760, "svg": earth(110), "anim": {"spin": 15}},
                 {"id": "m12", "x": 250, "y": 560, "scale": 1.0, "svg": moon(80),
                  "keys": [{"at": "ever since", "x": 400, "y": 440, "scale": 0.55, "dur": 3.0, "ease": "inout"}]}]},
    # 13. As fast as your fingernails grow.
    {"start": "as fast as your fingernails", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 2.1, "transition": "cut",
     "fx": [{"type": "dust", "n": 20}],
     "actors": [hero(230, 810, 1.3, pose="reach_up", face="shocked", look=0.4,
                     keys=[{"at": "fingernails grow", "pose": "think", "face": "happy", "dur": 0.3}])]},
    # 14. Six hundred million years: a tiny Moon can't cover the Sun.
    {"start": "And in about six hundred", "bg": "sky", "camera": "zoom_in", "zoom": 1.3, "cx": 270, "cy": 520, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 520, "spin": 8, "opacity": 0.2, "color": "#FFD27A"}, {"type": "clouds", "speed": 1.5}],
     "objects": [{"id": "sun14", "x": 270, "y": 520, "scale": 1.0, "svg": SUN, "anim": {"spin": 6}},
                 {"id": "m14", "x": 120, "y": 540, "svg": f"<circle r='60' fill='{INK}' opacity='.92'/>",
                  "keys": [{"at": "And in about six hundred", "x": 270, "y": 520, "dur": 2.4, "ease": "out"}]}]},
    # 15. Loop: back to the night city, a small Moon rising.
    {"start": "so total eclipses", "bg": "night_city", "transition": "flash",
     "fx": [{"type": "stars", "n": 90}, {"type": "rays", "x": 270, "y": 560, "spin": 5, "opacity": 0.10, "color": "#F4F1FF"}],
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 540},
     "cam": [{"at": "so total eclipses", "zoom": 1.3, "cx": 270, "cy": 620, "dur": 3.0, "ease": "inout"}],
     "objects": [{"id": "m15", "x": 270, "y": 600, "scale": 0.25, "svg": moon(210), "anim": {"spin": 3},
                  "keys": [{"at": "end forever", "scale": 1.0, "y": 760, "dur": 1.4, "ease": "in"}]}],
     "front_props": CITY_SIL},
]

hud = [
    {"type": "title", "at": 0.05, "until": "You step outside", "small": "WHAT IF THE MOON WAS", "text": "10x CLOSER?", "color": "#F4F1FF", "size": 84, "top": 150},
    mtitle("a hundred times brighter", "Beautiful", "100x BRIGHTER", color="#FFF3A8", size=72),
    mtitle("a thousand times stronger", "The oceans pile up", "1,000x", small="TIDES", color="#5BE7FF", size=110, sfx="boom"),
    {"type": "marker", "at": "about thirty centimeters", "until": "Ten times closer, the rock", "label": "THE GROUND MOVES", "text": "30 CM", "sub": "EVERY DAY · RIGHT NOW"},
    mtitle("Jupiter's moon Io", "Now the strangest part", "IO", small="MOST VOLCANIC PLACE KNOWN", color="#F2D35B", size=110),
    mtitle("Four and a half billion", "and a whole day", "4.5 BILLION YEARS AGO", color="#FFD27A", size=60),
    mtitle("about four centimeters a year", "And in about six hundred", "4 CM / YEAR", small="THE MOON IS LEAVING", color="#C8FF4D", size=80),
    mtitle("end forever", None, "LAST ECLIPSE", small="IN ~600 MILLION YEARS", color="#FF6B6B", size=80),
]

ep.update({
    "ep": 44,
    "voiceover": "voiceover.wav",
    "accent": "#F4F1FF",
    "show_ep": False,
    "thumbnail": "it fills the sky+0.5",
    "highlights": {"ten times closer": "amber", "a hundred times brighter": "amber", "a thousand times stronger": "amber",
                   "thirty centimeters": "green", "Io": "green", "a few hours": "amber", "fingernails": "green", "end forever": "amber"},
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "until you check the beach"},
              {"track": "music/destiny.mp3", "at": "Now the strangest part"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "and roll right over", "amp": 16, "dur": 0.6},
               {"at": "waking up volcanoes", "amp": 12, "dur": 0.5, "sfx": ""}],
    "flashes": [{"at": "Now the strangest part", "dur": 0.15, "color": "#fff"}],
    "sfx": [{"name": "riser", "at": "Now the strangest part", "gain": 0.5}],
    "scenes": scenes,
})
for h in ep["hud"]:
    if h.get("until") is None:
        h.pop("until", None)
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
