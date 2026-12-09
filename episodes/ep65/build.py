import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
GLOW = "#FFD27A"
CYAN = "#9BF6FF"
LIME = "#C8FF4D"
RED = "#FF6B6B"
SEA = "#3F8FD2"
SEA_D = "#2A6AA8"
SAND = "#E8C98A"
LAND = "#6CC46A"
MOONC = "#F4F1FF"

# --- props -----------------------------------------------------------------
MOON = (f"<g stroke='{INK}' stroke-width='6'><circle r='70' fill='{MOONC}'/>"
        f"<circle cx='-22' cy='-18' r='14' fill='#D6D2E8' stroke-width='3'/><circle cx='24' cy='10' r='18' fill='#D6D2E8' stroke-width='3'/>"
        f"<circle cx='-8' cy='34' r='9' fill='#D6D2E8' stroke-width='3'/></g>")
MOON_GLOW = f"<circle r='120' fill='{MOONC}' opacity='0.18'/><circle r='92' fill='{MOONC}' opacity='0.2'/>"
HOLE = f"<circle r='70' fill='#0B0A14' stroke='{CYAN}' stroke-width='5' stroke-dasharray='14 10'/>"

CONT = ("M-90 -70 Q-60 -110 -20 -95 Q10 -80 -10 -45 Q-30 -20 -60 -30 Q-100 -35 -90 -70 Z "
        "M30 -40 Q70 -60 100 -30 Q120 10 90 40 Q60 70 40 40 Q20 10 30 -40 Z "
        "M-80 30 Q-50 20 -40 50 Q-35 90 -70 100 Q-100 80 -80 30 Z")


def globe(extra=""):
    return (f"<g stroke='{INK}' stroke-linejoin='round'><circle r='150' fill='{SEA}' stroke-width='8'/>"
            f"<path d='{CONT}' fill='{LAND}' stroke-width='5'/>{extra}"
            f"<path d='M-110 -60 Q-120 -10 -100 30' stroke='#fff' stroke-width='10' fill='none' opacity='0.35' stroke-linecap='round'/></g>")


GLOBE = globe()
TILTED = (f"<g transform='rotate(23)'><path d='M0 -215 L0 215' stroke='{GLOW}' stroke-width='8' stroke-linecap='round'/>{GLOBE}"
          f"<path d='M0 -215 L0 -150 M0 150 L0 215' stroke='{GLOW}' stroke-width='8' stroke-linecap='round'/>"
          f"<path d='M-150 0 Q0 40 150 0' fill='none' stroke='#fff' stroke-width='4' stroke-dasharray='10 8' opacity='0.6'/></g>")
BULGE = f"<ellipse rx='215' ry='158' fill='{CYAN}' opacity='0.45' stroke='{CYAN}' stroke-width='4'/>"

BEACH = (f"<path d='M-20 600 L560 600 L560 1000 L-20 1000 Z' fill='{SEA_D}'/>"
         f"<path d='M-20 770 Q160 735 300 760 Q420 785 560 745 L560 1000 L-20 1000 Z' fill='{SAND}' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M330 640 Q360 630 390 640 M180 690 Q210 680 240 690 M420 700 Q450 690 480 700' stroke='#fff' stroke-width='4' fill='none' opacity='0.6'/>")
WAVE = f"<path d='M-300 0 Q-250 -18 -200 0 T-100 0 T0 0 T100 0 T200 0 T300 0' fill='none' stroke='#fff' stroke-width='6' opacity='0.7'/>"

HARBOR = (f"<path d='M-20 790 L560 790 L560 1000 L-20 1000 Z' fill='{SEA}' stroke='{INK}' stroke-width='5'/>"
          f"<path d='M-20 690 L560 690' stroke='{CYAN}' stroke-width='5' stroke-dasharray='16 10'/>"
          f"<text x='40' y='676' font-size='26' font-weight='900' fill='{CYAN}' font-family='Inter'>OLD HIGH TIDE</text>"
          f"<g stroke='{INK}' stroke-width='6'><rect x='360' y='640' width='200' height='26' fill='#8A6A4A'/>"
          + "".join(f"<rect x='{x}' y='666' width='16' height='200' fill='#6B4F36'/>" for x in (380, 450, 520)) + "</g>")


def boat(col):
    return (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><path d='M-80 0 L80 0 L60 36 L-60 36 Z' fill='{col}'/>"
            f"<path d='M-10 0 L-10 -90' stroke-width='6'/><path d='M-6 -86 L50 -10 L-6 -10 Z' fill='#F4F1FF' stroke-width='5'/></g>")


REEF = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
        f"<path d='M40 830 q-10 -110 20 -160 q20 50 -4 160 z' fill='#E46F5E'/>"
        f"<path d='M120 830 q-30 -70 -10 -120 q30 30 20 70 q20 -60 50 -70 q10 60 -30 120 z' fill='#B48CFF'/>"
        f"<path d='M300 830 q-14 -130 14 -190 q30 60 6 190 z' fill='#FFB547'/>"
        f"<path d='M380 830 q-30 -80 0 -110 q20 40 10 60 q30 -50 60 -40 q-10 60 -40 90 z' fill='#FF9EC4'/>"
        f"<ellipse cx='220' cy='820' rx='50' ry='34' fill='#6CC46A'/></g>")
MOON_ICON = (f"<g><circle r='46' fill='{MOONC}' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='12' cy='8' r='10' fill='#D6D2E8'/></g>")
CROSS = f"<path d='M-60 -60 L60 60 M60 -60 L-60 60' stroke='{RED}' stroke-width='16' stroke-linecap='round'/>"
EGGS = "".join(f"<circle cx='{x}' cy='{y}' r='6' fill='#FF9EC4' stroke='{INK}' stroke-width='2'/>" for x, y in [(-30, 0), (0, -20), (25, 5), (-10, 25), (15, -40)])

RULER = (f"<g stroke='{INK}' stroke-width='5'><rect x='40' y='560' width='460' height='90' rx='8' fill='{GLOW}'/>"
         + "".join(f"<path d='M{40 + i * 46} 560 L{40 + i * 46} {600 if i % 5 == 0 else 585}' stroke-width='4'/>" for i in range(1, 10))
         + "</g>"
         f"<text x='270' y='630' text-anchor='middle' font-size='30' font-weight='900' fill='{INK}' font-family='Inter'>CENTIMETERS</text>")
FINGER = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<path d='M-260 -40 L60 -40 Q110 -40 110 0 Q110 40 60 40 L-260 40 Z' fill='#F2C29B'/>"
          f"<path d='M20 -34 L70 -34 Q100 -30 100 0 Q100 30 70 34 L20 34 Q30 0 20 -34 Z' fill='#FFE3E8'/></g>")

DINO = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round' fill='#4E7A5A'>"
        f"<path d='M-110 0 Q-60 -70 30 -60 Q70 -60 90 -130 Q100 -190 140 -190 Q160 -180 150 -170 Q120 -170 118 -120 Q110 -40 70 0 Z'/>"
        f"<path d='M-110 0 Q-170 -10 -230 20 Q-170 -30 -110 -30 Z'/>"
        f"<rect x='-70' y='-10' width='26' height='70' rx='8'/><rect x='-20' y='-10' width='26' height='70' rx='8'/>"
        f"<rect x='30' y='-10' width='26' height='70' rx='8'/><circle cx='138' cy='-180' r='4' fill='{INK}'/></g>")
BIG_MOON = MOON

SUN = (f"<g stroke='{INK}' stroke-width='7'><circle r='110' fill='#FFB547'/></g>")
DARK_MOON = f"<circle r='62' fill='#2A2840' stroke='{INK}' stroke-width='6'/>"

CITY_COVER = "<circle cx='430' cy='140' r='36' fill='#120F2A'/>"
FOREST_COVER = "<circle cx='400' cy='300' r='42' fill='#303A60'/>"

QMARK = (f"<text x='0' y='60' text-anchor='middle' font-size='200' font-weight='900' fill='{RED}' stroke='{INK}' "
         f"stroke-width='10' paint-order='stroke' font-family='Inter'>?</text>")


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def moon_obj(oid, x, y, s, **kw):
    o = {"id": oid, "x": x, "y": y, "scale": s, "svg": MOON_GLOW + MOON}
    o.update(kw)
    return o


scenes = [
    # 1. Full Moon over the city (no hero). Title card.
    {"bg": "night_city", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 520, "props": CITY_COVER,
     "fx": [{"type": "stars", "n": 40, "speed": 0.4}, {"type": "rays", "x": 270, "y": 520, "spin": 5, "opacity": 0.12, "color": MOONC}],
     "objects": [moon_obj("m1", 270, 520, 1.4, anim={"bob": 6, "period": 2.4, "pulse": 0.03})]},
    # 2. One blink: the Moon is gone, a hole in the sky. Tiny you in the forest looking up.
    {"start": "One blink", "bg": "forest", "props": FOREST_COVER, "camera": "tilt_down", "from_y": 470, "to_y": 620, "zoom": 1.3, "transition": "flash",
     "fx": [{"type": "pulse", "x": 300, "y": 470, "r": 70, "period": 1.2, "color": CYAN}, {"type": "stars", "n": 30}],
     "objects": [{"id": "hole", "x": 300, "y": 470, "svg": HOLE, "anim": {"flicker": 0.3, "period": 0.9}}],
     "actors": [hero(200, 820, 0.7, pose="idle", face="shocked", look=0.6)]},
    # 3. Beach at dusk: it's the ocean.
    {"start": "The first thing", "bg": "dusk", "camera": "pan_right", "transition": "cut",
     "props": BEACH, "fx": [{"type": "dust", "n": 10}],
     "objects": [{"id": "w3", "x": 270, "y": 700, "svg": WAVE, "anim": {"drift": [18, 0], "bob": 5, "period": 1.6}}],
     "actors": [hero(140, 800, 1.1, pose="idle", face="neutral", look=0.6,
                     keys=[{"at": "It's the ocean", "pose": "point", "face": "shocked", "dur": 0.12}])]},
    # 4. Diagram: Moon pulls a water bulge; Moon goes, bulge shrinks (no hero).
    {"start": "The Moon does most", "bg": "void", "camera": "push", "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 160, "period": 1.6, "color": CYAN}],
     "objects": [{"id": "bulge", "x": 270, "y": 560, "scale": 1.0, "svg": BULGE, "anim": {"pulse": 0.03, "period": 1.2},
                  "keys": [{"at": "they shrink", "scale": 0.78, "dur": 1.0, "ease": "inout"}]},
                 {"id": "g4", "x": 270, "y": 560, "scale": 1.0, "svg": GLOBE, "anim": {"spin": 8}},
                 {"id": "m4", "x": 270, "y": 880, "scale": 0.55, "svg": MOON, "anim": {"bob": 6, "period": 1.4},
                  "keys": [{"at": "so overnight", "opacity": 0, "scale": 0.1, "dur": 0.5, "ease": "in", "sfx": "pop"}]}]},
    # 5. Harbor: water far below the old high-tide line (no hero).
    {"start": "Harbors that used", "bg": "city_day", "camera": "pan_left", "transition": "cut",
     "props": HARBOR, "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}],
     "objects": [{"id": "b1", "x": 150, "y": 780, "scale": 1.0, "svg": boat("#E46F5E"), "anim": {"bob": 4, "sway": 2, "period": 2.2}},
                 {"id": "b2", "x": 300, "y": 786, "scale": 0.7, "svg": boat(GLOW), "anim": {"bob": 3, "sway": 2, "period": 1.8}}]},
    # 6. Reef: corals wait for moonlight; the Moon icon gets crossed out (no hero).
    {"start": "On the reefs", "bg": "underwater", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 640, "transition": "whip", "whip_dir": "left",
     "props": REEF, "fx": [{"type": "bubbles", "n": 24}],
     "objects": [{"id": "eggs", "x": 300, "y": 600, "svg": EGGS, "anim": {"drift": [0, -10], "bob": 6, "period": 1.4}},
                 {"id": "mi", "x": 270, "y": 470, "svg": MOON_ICON, "anim": {"pulse": 0.06, "period": 1.0}},
                 {"id": "x6", "x": 270, "y": 470, "svg": CROSS, "opacity": 0,
                  "keys": [{"at": "that clock is broken", "opacity": 1, "dur": 0.15, "sfx": "buzz"}]}]},
    # 7. Close-up: the scary part is slower.
    {"start": "But the scary part", "bg": "dusk", "camera": "closeup", "focus": "hero", "zoom": 2.4, "transition": "cut",
     "fx": [{"type": "dust", "n": 14}, "glitch"],
     "actors": [hero(250, 815, 1.2, pose="think", face="worried", look=0.3)]},
    # 8. The spinning top: tilted Earth held steady by the Moon (no hero).
    {"start": "The Moon works like", "bg": "space", "camera": "pull", "transition": "cut",
     "fx": [{"type": "stars", "n": 50, "speed": 0.5}],
     "objects": [{"id": "g8", "x": 230, "y": 560, "scale": 0.95, "svg": TILTED, "anim": {"sway": 1.5, "period": 2.0}},
                 {"id": "m8", "x": 430, "y": 470, "scale": 0.5, "svg": MOON_GLOW + MOON, "anim": {"bob": 10, "period": 1.6}}]},
    # 9. Without it: Earth wobbles wildly (no hero).
    {"start": "Without it, over", "bg": "void", "camera": "drift", "transition": "cut",
     "fx": [{"type": "alarm", "period": 1.2}, {"type": "pulse", "x": 270, "y": 560, "r": 180, "period": 1.4, "color": RED}],
     "objects": [{"id": "g9", "x": 270, "y": 560, "scale": 0.95, "svg": TILTED, "anim": {"sway": 22, "period": 1.3}}]},
    # 10. Brutal seasons: a whiteout.
    {"start": "turning gentle seasons", "bg": "snow", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "snow", "n": 140, "speed": 2.2}, {"type": "speedlines", "dir": "left", "n": 8, "speed": 1.4}],
     "actors": [hero(230, 808, 1.1, pose="crouch", face="worried", look=0.2)]},
    # 11. The twist: the Moon drifting away from Earth (no hero).
    {"start": "And here's the twist", "bg": "earth_orbit", "camera": "static", "transition": "flash",
     "fx": [{"type": "stars", "n": 50, "speed": 0.5}],
     "objects": [moon_obj("m11", 250, 560, 0.9, anim={"pulse": 0.03, "period": 1.6},
                          keys=[{"at": "already leaving", "x": 330, "y": 470, "scale": 0.6, "dur": 2.2, "ease": "inout"}])]},
    # 12. Ruler and fingernail: 3.8 cm a year (no hero).
    {"start": "Three point eight", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 620, "transition": "cut",
     "props": RULER, "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "mm", "x": 80, "y": 520, "scale": 0.35, "svg": MOON, "anim": {"drift": [22, 0], "spin": 20}},
                 {"id": "fing", "x": 180, "y": 760, "svg": FINGER, "scale": 1.0, "anim": {"bob": 3, "period": 1.8},
                  "keys": [{"at": "your fingernails", "x": 200, "dur": 1.2}]}]},
    # 13. Dinosaurs under a closer Moon (no hero).
    {"start": "When dinosaurs", "bg": "desert", "camera": "pan_right", "transition": "zoom",
     "fx": [{"type": "dust", "n": 18, "color": "#E8A070"}],
     "objects": [moon_obj("m13", 380, 470, 1.25, anim={"pulse": 0.04, "period": 2.0}),
                 {"id": "dino", "x": 140, "y": 770, "scale": 0.9, "svg": DINO, "anim": {"bob": 3, "period": 0.6},
                  "keys": [{"at": "When dinosaurs", "x": 300, "dur": 5.5, "ease": "linear"}]}]},
    # 14. The Moon too small to cover the Sun (no hero).
    {"start": "In roughly six hundred", "bg": "space", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 540, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 540, "spin": 8, "opacity": 0.2, "color": "#FFB547"}, {"type": "stars", "n": 30}],
     "objects": [{"id": "sun", "x": 270, "y": 540, "svg": SUN, "anim": {"pulse": 0.05, "period": 1.0}},
                 {"id": "dm", "x": 110, "y": 540, "scale": 0.7, "svg": DARK_MOON,
                  "keys": [{"at": "cover the Sun", "x": 270, "dur": 1.6, "ease": "out"}]}]},
    # 15. Forest: you look up, the Moon is back.
    {"start": "So the Moon won't", "bg": "forest", "props": FOREST_COVER, "camera": "reveal", "focus": "hero", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "stars", "n": 30}, {"type": "dust", "n": 8}],
     "objects": [moon_obj("m15", 360, 470, 0.9, anim={"bob": 5, "period": 2.0})],
     "actors": [hero(180, 820, 1.0, pose="idle", face="happy", look=0.7)]},
    # 16. Loop: the city Moon from the opening, sneaking slowly away (no hero).
    {"start": "It's sneaking away", "bg": "night_city", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 520, "transition": "cut", "props": CITY_COVER,
     "fx": [{"type": "stars", "n": 40, "speed": 0.4}, {"type": "rays", "x": 270, "y": 520, "spin": 5, "opacity": 0.12, "color": MOONC}],
     "objects": [moon_obj("m16", 270, 520, 1.4, anim={"bob": 6, "period": 2.4, "pulse": 0.03},
                          keys=[{"at": "one fingernail", "y": 505, "scale": 1.3, "dur": 2.0, "ease": "inout"}])]},
]


def ttl(at, until, text, small=None, color=GLOW, size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


hud = [
    {"type": "title", "at": 0.05, "until": "One blink", "small": "WHAT IF THE MOON", "text": "DISAPPEARED?", "color": MOONC, "size": 70, "top": 150},
    ttl("less than half", "Harbors that used", "TIDES -50%+", small="WITHOUT THE MOON", color=CYAN, size=90),
    ttl("Earth could start to wobble", "And here's the twist", "WOBBLE", small="EARTH'S TILT", color=RED, size=110),
    ttl("Three point eight", "When dinosaurs", "3.8 CM / YEAR", small="THE MOON IS LEAVING", color=LIME, size=84),
    ttl("twenty three and a half", "In roughly", "23.5-HOUR DAYS", small="IN THE AGE OF DINOSAURS", color=GLOW, size=80),
    ttl("six hundred million", "So the Moon won't", "600 MILLION YEARS", small="LAST TOTAL ECLIPSE", color="#FFB547", size=72),
]

ep.update({
    "ep": 65,
    "voiceover": "voiceover.wav",
    "accent": CYAN,
    "show_ep": False,
    "thumbnail": "there's a hole in the sky+0.4",
    "highlights": {"hole in the sky": "green", "less than half": "amber", "clock is broken": "amber",
                   "wobble": "amber", "already leaving": "green", "fingernails": "green",
                   "twenty three and a half hours": "amber", "six hundred million years": "amber"},
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/unknown.mp3", "at": "But the scary part"},
              {"track": "music/a-memory-away.mp3", "at": "And here's the twist"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "One blink", "amp": 14, "dur": 0.45},
               {"at": "brutal ones", "amp": 16, "dur": 0.5}],
    "flashes": [{"at": "One blink", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
