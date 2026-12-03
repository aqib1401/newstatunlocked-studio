import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
GLOW = lambda r, c, o=0.18: "".join(f"<circle r='{r*k:.0f}' fill='{c}' opacity='{o}'/>" for k in (1.0, 0.75, 0.5))

# ---------- props ----------
def clock_face(r=170):
    ticks = "".join(
        f"<rect x='-4' y='{-r+14}' width='8' height='{26 if i % 3 == 0 else 14}' rx='3' fill='{INK}' transform='rotate({i*30})'/>"
        for i in range(12))
    return (GLOW(r + 60, "#FFD27A", 0.08)
            + f"<circle r='{r}' fill='#F4F1FF' stroke='{INK}' stroke-width='10'/>"
            + f"<circle r='{r-10}' fill='none' stroke='#FFD27A' stroke-width='6'/>" + ticks
            + f"<rect x='-7' y='-{int(r*0.5)}' width='14' height='{int(r*0.5)}' rx='6' fill='{INK}' transform='rotate(-60)'/>"
            + f"<rect x='-5' y='-{int(r*0.72)}' width='10' height='{int(r*0.72)}' rx='5' fill='{INK}' transform='rotate(40)'/>")

def second_hand(r=170):
    return (f"<rect x='-3' y='-{int(r*0.85)}' width='6' height='{int(r*0.85)+24}' rx='3' fill='#FF4D4D'/>"
            f"<circle r='14' fill='#FF4D4D' stroke='{INK}' stroke-width='4'/>")

TOASTER = (f"<rect x='-95' y='-70' width='190' height='130' rx='34' fill='#C9D3E0' stroke='{INK}' stroke-width='7'/>"
           f"<rect x='-62' y='-78' width='44' height='14' rx='6' fill='{INK}'/><rect x='18' y='-78' width='44' height='14' rx='6' fill='{INK}'/>"
           f"<rect x='-80' y='-40' width='160' height='12' rx='6' fill='#FFFFFF' opacity='.5'/>"
           f"<rect x='95' y='-20' width='18' height='34' rx='6' fill='{INK}'/>"
           f"<rect x='-70' y='60' width='30' height='14' rx='4' fill='{INK}'/><rect x='40' y='60' width='30' height='14' rx='4' fill='{INK}'/>")
TOAST = (f"<path d='M-36 40 L-36 -30 Q-44 -60 -14 -66 Q0 -76 14 -66 Q44 -60 36 -30 L36 40 Z' fill='#E8A85C' stroke='{INK}' stroke-width='6'/>"
         f"<path d='M-26 34 L-26 -26 Q-32 -52 -8 -56 Q0 -62 8 -56 Q32 -52 26 -26 L26 34 Z' fill='#F7D69A'/>")
COUNTER = (f"<rect x='-20' y='640' width='580' height='30' fill='#8B5E3C' stroke='{INK}' stroke-width='6'/>"
           f"<rect x='-20' y='670' width='580' height='320' fill='#6B4A3A'/>")
COBWEB = (f"<g stroke='#E6E2F0' stroke-width='3' fill='none' opacity='.75'>"
          + "".join(f"<path d='M0 0 L{x} {y}'/>" for x, y in [(110, 0), (100, 50), (70, 90), (20, 115), (0, 120)])
          + "".join(f"<path d='M{r} 0 Q{r*0.75:.0f} {r*0.35:.0f} {r*0.65:.0f} {r*0.62:.0f} Q{r*0.35:.0f} {r*0.75:.0f} 0 {r}'/>" for r in (35, 65, 95))
          + "</g>")
CAL = lambda n: (f"<rect x='-34' y='-40' width='68' height='80' rx='6' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
                 f"<rect x='-34' y='-40' width='68' height='20' rx='6' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/>"
                 f"<text y='26' font-size='34' font-weight='900' text-anchor='middle' font-family='Arial' fill='{INK}'>{n}</text>")
WINDOW = (f"<rect x='70' y='170' width='400' height='420' rx='14' fill='none' stroke='#6B4A3A' stroke-width='22'/>"
          f"<rect x='262' y='170' width='16' height='420' fill='#6B4A3A'/><rect x='70' y='372' width='400' height='16' fill='#6B4A3A'/>"
          f"<rect x='50' y='590' width='440' height='24' rx='6' fill='#8B5E3C' stroke='{INK}' stroke-width='5'/>")
SUN_BIG = GLOW(150, "#FFB547", 0.16) + f"<circle r='95' fill='#FFD27A' stroke='{INK}' stroke-width='7'/>"
EARTH = (f"<circle r='26' fill='#4FA3FF' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M-14 -10 Q-4 -18 6 -10 Q4 0 -6 2 Q-16 2 -14 -10 Z M6 8 Q16 6 16 16 Q8 20 4 14 Z' fill='#6BCB77'/>")
BEAM = (f"<rect x='0' y='-10' width='70' height='20' rx='10' fill='#FFF3A8'/>"
        f"<rect x='-30' y='-5' width='40' height='10' rx='5' fill='#FFF3A8' opacity='.5'/><circle cx='70' r='16' fill='#FFF3A8'/>"
        + GLOW(24, "#FFF3A8", 0.25).replace("<circle", "<circle cx='70'"))
BOLT = (f"<path d='M30 -330 L-40 -120 L20 -120 L-60 120 L-10 120 L-70 330 L90 40 L20 40 L100 -170 L40 -170 L80 -330 Z' "
        f"fill='#FFF3A8' stroke='#FFD27A' stroke-width='8' stroke-linejoin='round'/>")
STORM = ("".join(f"<g fill='#3B3550' stroke='{INK}' stroke-width='5'><circle cx='{x}' cy='{y}' r='{r}'/><circle cx='{x+r}' cy='{y-14}' r='{r*0.9:.0f}'/>"
                 f"<circle cx='{x+r*1.9:.0f}' cy='{y}' r='{r*0.8:.0f}'/></g>" for x, y, r in [(-30, 150, 70), (200, 120, 80), (380, 160, 65)]))
HEART = (GLOW(200, "#FF6B9A", 0.10)
         + f"<path d='M0 150 L-140 10 Q-200 -110 -90 -140 Q-30 -150 0 -80 Q30 -150 90 -140 Q200 -110 140 10 Z' fill='#FF6B9A' stroke='{INK}' stroke-width='9'/>"
         + f"<path d='M-110 -60 Q-100 -110 -60 -112' stroke='#FFFFFF' stroke-width='12' fill='none' stroke-linecap='round' opacity='.6'/>")
ECG = (f"<path d='M-20 0 L120 0 L150 -10 L170 0 L200 0 L220 -90 L245 70 L265 0 L300 0 L330 -20 L360 0 L560 0' "
       f"stroke='#6BCB77' stroke-width='6' fill='none' stroke-linejoin='round'/>")
SPEECH = lambda t, w: (f"<rect x='{-w//2}' y='-46' width='{w}' height='92' rx='40' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
                       f"<path d='M-60 44 L-90 86 L-24 44 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/><rect x='-66' y='34' width='48' height='14' fill='#F4F1FF'/>"
                       f"<text y='20' font-size='56' font-weight='900' text-anchor='middle' font-family='Arial' fill='{INK}'>{t}</text>")
THINK = (f"<circle cx='-60' cy='70' r='12' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/><circle cx='-36' cy='40' r='18' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
         f"<ellipse rx='110' ry='60' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
         f"<text y='-8' font-size='28' font-weight='900' text-anchor='middle' font-family='Arial' fill='{INK}'>hi? hey? hello?</text>"
         f"<text y='28' font-size='26' font-weight='900' text-anchor='middle' font-family='Arial' fill='#7A6F8E'>yo? ...hi?</text>")
PLANET = (f"<circle r='70' fill='#4FA3FF' stroke='{INK}' stroke-width='7'/>"
          f"<path d='M-40 -30 Q-10 -55 20 -30 Q15 0 -15 5 Q-45 5 -40 -30 Z M20 20 Q50 15 50 40 Q30 55 15 40 Z' fill='#6BCB77'/>")

# ---------- scenes ----------
def clock_scene(start=None, toast=False):
    s = {"bg": "void", "transition": "none" if start is None else "zoom",
         "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 6, "opacity": 0.14, "color": "#FFD27A"}, {"type": "dust", "n": 24, "color": "#FFD27A"}],
         "cam_start": {"zoom": 1.25, "cx": 270, "cy": 560},
         "cam": [{"at": 0 if start is None else start, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.6, "ease": "out"}],
         "objects": [
             {"id": "clk" + ("2" if toast else ""), "x": 270, "y": 580, "svg": clock_face(), "anim": {"sway": 2, "period": 3}},
             {"id": "sec" + ("2" if toast else ""), "x": 270, "y": 580, "svg": second_hand(), "anim": {"spin": 30}, "front": True}]}
    if start:
        s["start"] = start
    if toast:
        s["objects"].append({"id": "endtoast", "x": 270, "y": 840, "svg": TOAST, "front": True, "opacity": 0,
                             "keys": [{"at": "one piece of toast", "opacity": 1, "y": 560, "rot": 14, "dur": 0.45, "ease": "back", "sfx": "boing"}]})
    return s

scenes = [
    clock_scene(),
    # world normal, mind fast: city with cars whizzing, hero's head glowing
    {"start": "The world keeps", "bg": "city_day", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.6}, {"type": "pulse", "x": 175, "y": 545, "r": 60, "period": 0.5, "color": "#C8FF4D"}],
     "actors": [{"id": "hero", "char": "hero", "x": 175, "y": 815, "scale": 1.3, "pose": "idle", "face": "focused",
                 "keys": [{"at": "every tick", "face": "shocked", "dur": 0.12}]}],
     "objects": [{"id": "car1", "x": -80, "y": 790, "svg": "<g transform='scale(2.2)'>" + "<rect x='-26' y='-4' width='52' height='18' rx='6' fill='#FF6B6B' stroke='#141218' stroke-width='3'/><path d='M-16 -4 L-10 -16 L12 -16 L18 -4' fill='#BFE3FF' stroke='#141218' stroke-width='3'/><circle cx='-14' cy='16' r='6' fill='#141218'/><circle cx='14' cy='16' r='6' fill='#141218'/></g>",
                  "front": True, "keys": [{"at": "The world keeps", "x": 640, "dur": 1.6, "ease": "linear"}]}]},
    # body stuck: frozen hero closeup with a slow clock
    {"start": "And your body", "bg": "cool_interior", "camera": "closeup", "focus": "hero", "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "dust", "n": 30, "speed": 0.15}],
     "actors": [{"id": "hero", "char": "hero", "x": 230, "y": 812, "scale": 1.3, "pose": "reach_up", "face": "worried", "look": 0.6}]},
    # toast: kitchen
    {"start": "So you make toast", "bg": "warm_interior", "camera": "push", "transition": "cut",
     "props": COUNTER, "fx": [{"type": "dust", "n": 20}],
     "actors": [{"id": "hero", "char": "hero", "x": 140, "y": 812, "scale": 1.3, "pose": "point", "face": "happy"}],
     "objects": [{"id": "toaster", "x": 350, "y": 580, "svg": TOASTER, "anim": {"bob": 2, "period": 0.3}},
                 {"id": "steam", "x": 350, "y": 480, "svg": "<path d='M-20 0 Q-30 -30 -15 -60 M15 0 Q25 -30 10 -60' stroke='#F4F1FF' stroke-width='6' fill='none' opacity='.6' stroke-linecap='round'/>",
                  "anim": {"bob": 10, "sway": 8, "period": 1.6}}]},
    # 120 years staring: cobwebs, flying calendar pages
    {"start": "which means you stare", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 1.7, "focus_y": 560, "transition": "zoom",
     "props": COUNTER + f"<g transform='translate(-10 240)'>{COBWEB}</g>",
     "fx": [{"type": "dust", "n": 40, "speed": 0.3}],
     "actors": [{"id": "hero", "char": "hero", "x": 160, "y": 812, "scale": 1.3, "pose": "tired", "face": "bored", "look": 0.8}],
     "objects": [{"id": "toaster2", "x": 360, "y": 580, "svg": TOASTER}]
                + [{"id": f"cal{i}", "x": 90 + i * 95, "y": 430 + (i % 2) * 80, "svg": CAL(n), "front": True,
                    "anim": {"drift": [30 - i * 12, 40], "spin": 40 * (1 if i % 2 else -1), "bob": 6, "period": 1.2}}
                   for i, n in enumerate([1912, 1950, 2001, 2032])]},
    # sunrise through the window
    {"start": "You look out the window", "bg": "dusk", "camera": "tilt_up", "from_y": 640, "to_y": 480, "transition": "cut",
     "front_props": WINDOW, "fx": [{"type": "clouds", "speed": 0.5, "opacity": 0.5}, {"type": "rays", "x": 270, "y": 520, "spin": 3, "opacity": 0.12, "color": "#FFD27A"}],
     "objects": [{"id": "rise", "x": 270, "y": 600, "svg": SUN_BIG.replace("r='95'", "r='70'"), "keys": [{"at": "You look out", "y": 480, "dur": 3.2, "ease": "out"}]}]},
    # sunlight 500-year trip
    {"start": "That sunlight left", "bg": "space", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "stars", "n": 90, "speed": 0.4}],
     "objects": [{"id": "sun", "x": 40, "y": 600, "svg": SUN_BIG, "anim": {"pulse": 0.04, "period": 2, "spin": 4}},
                 {"id": "earth", "x": 450, "y": 600, "svg": EARTH, "anim": {"bob": 4, "period": 3}},
                 {"id": "beam", "x": 130, "y": 600, "svg": BEAM, "keys": [{"at": "so for you", "x": 300, "dur": 3.5, "ease": "linear"}]}]},
    # storm: frozen lightning
    {"start": "Then a storm", "bg": "night_city", "camera": "drift", "transition": "cut",
     "props": STORM, "fx": [{"type": "rain", "n": 90, "speed": 1.4}, {"type": "clouds", "speed": 1.5, "opacity": 0.5}]},
    {"start": "A lightning flash", "bg": "night_city", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 480, "transition": "flash",
     "props": STORM, "fx": [{"type": "rain", "n": 40, "speed": 0.08}, {"type": "pulse", "x": 270, "y": 480, "r": 120, "period": 2.4, "color": "#FFF3A8"}],
     "objects": [{"id": "bolt", "x": 270, "y": 470, "svg": BOLT, "anim": {"flicker": 0.25, "sway": 1.5, "period": 2.4},
                  "keys": [{"at": "crawl across the sky", "x": 300, "y": 520, "scale": 1.08, "dur": 2.5, "ease": "linear"}]}]},
    # heart
    {"start": "Your heart beats", "bg": "void", "camera": "static", "transition": "cut",
     "props": f"<g transform='translate(0 800)'>{ECG}</g>",
     "fx": [{"type": "pulse", "x": 270, "y": 520, "r": 200, "period": 2.5, "color": "#FF6B9A"}],
     "cam": [{"at": "Your heart beats", "zoom": 1.05, "cx": 270, "cy": 540, "dur": 4, "ease": "inout"}],
     "objects": [{"id": "heart", "x": 270, "y": 520, "svg": HEART, "anim": {"sway": 2, "period": 3},
                  "keys": [{"at": "thump", "scale": 1.18, "dur": 0.12, "ease": "out"}, {"at": "thump+0.15", "scale": 1.0, "dur": 0.5},
                           {"at": "and silence", "opacity": 0.45, "dur": 0.8}]}]},
    # Mia says hi
    {"start": "Then your best friend", "bg": "day_park", "camera": "pan_left", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.6}, {"type": "dust", "n": 15}],
     "actors": [{"id": "mia", "char": "mia", "x": 360, "y": 815, "scale": 1.3, "flip": True, "pose": "wave", "face": "happy"},
                {"id": "hero", "char": "hero", "x": 130, "y": 815, "scale": 1.3, "pose": "idle", "face": "neutral"}],
     "objects": [{"id": "hi", "x": 330, "y": 470, "svg": SPEECH("HI", 170), "front": True, "scale": 0.6, "opacity": 0,
                  "keys": [{"at": "says hi", "opacity": 1, "scale": 0.8, "dur": 0.2, "sfx": "pop"},
                           {"at": "Just that one word", "scale": 1.0, "dur": 0.4},
                           {"at": "takes her six months", "opacity": 0, "dur": 0.15}]},
                 {"id": "hi2", "x": 270, "y": 470, "svg": SPEECH("HIIIIIIIII", 420), "front": True, "scale": 0.6, "opacity": 0,
                  "anim": {"pulse": 0.03, "period": 0.8},
                  "keys": [{"at": "takes her six months", "opacity": 1, "scale": 0.95, "dur": 0.35, "ease": "back"}]}]},
    # deciding for a year
    {"start": "You spend a whole year", "bg": "day_park", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "clouds", "speed": 3.5, "opacity": 0.6}],
     "actors": [{"id": "hero", "char": "hero", "x": 160, "y": 815, "scale": 1.3, "pose": "think", "face": "focused"},
                {"id": "mia", "char": "mia", "x": 400, "y": 815, "scale": 1.3, "flip": True, "pose": "idle", "face": "happy",
                 "keys": [{"at": "she just thinks", "pose": "shrug", "face": "smug", "dur": 0.3}]}],
     "objects": [{"id": "think", "x": 240, "y": 430, "svg": THINK, "front": True, "anim": {"bob": 5, "period": 2}}],
     "cam": [{"at": "and she just thinks", "zoom": 1.2, "cx": 280, "cy": 600, "dur": 0.8, "ease": "inout"}]},
    # lifetime: 2.5 billion years
    {"start": "Live to eighty", "bg": "earth_orbit", "camera": "reveal", "cx": 270, "cy": 500, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "warp", "x": 270, "y": 480, "n": 70, "speed": 1.2}, "stars"],
     "objects": [{"id": "planet", "x": 270, "y": 480, "svg": PLANET, "anim": {"spin": 20, "pulse": 0.03, "period": 2}}]},
    clock_scene(start="and a hundred and twenty of them", toast=True),
]

hud = [
    {"type": "title", "at": 0.05, "until": "The world keeps", "small": "WHAT IF ONE SECOND", "text": "LASTED A YEAR?", "color": "#FFD27A", "top": 150},
    {"type": "title", "at": "every tick", "until": "And your body", "small": "IN YOUR HEAD", "text": "1 SECOND = 1 YEAR", "color": "#C8FF4D", "size": 54, "captions": True},
    {"type": "title", "at": "a hundred and twenty years", "until": "You look out", "small": "WAITING FOR TOAST", "text": "120 YEARS", "color": "#FFB547", "size": 76, "captions": True},
    {"type": "title", "at": "five hundred years", "until": "Then a storm", "small": "SUNLIGHT'S TRIP", "text": "500 YEARS", "color": "#FFF3A8", "size": 76, "captions": True},
    {"type": "title", "at": "over two months", "until": "Your heart beats", "small": "ONE LIGHTNING FLASH", "text": "2 MONTHS", "color": "#7FE0FF", "size": 76, "captions": True},
    {"type": "title", "at": "two and a half billion", "until": "and a hundred and twenty of them", "small": "ONE HUMAN LIFE", "text": "2.5 BILLION YEARS", "color": "#C8FF4D", "size": 54, "captions": True},
]

ep.update({
    "scenes": scenes, "hud": hud,
    "thumbnail": "takes her six months+0.6",
    "accent": "#FFD27A",
    "highlights": {"twelve months": "green", "a hundred and twenty years": "amber", "five hundred years": "amber",
                   "two months": "green", "six months": "amber", "two and a half billion years": "green"},
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "Then a storm"},
              {"track": "music/crossroads.mp3", "at": "Live to eighty"}],
    "music_db_below_voice": 20,
    "shakes": [{"at": "thump", "amp": 12, "dur": 0.4}, {"at": "one piece of toast", "amp": 8, "dur": 0.3, "sfx": ""}],
    "flashes": [{"at": "A lightning flash", "dur": 0.18, "color": "#FFF3A8"}],
    "show_ep": False,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
