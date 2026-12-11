import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("If Earth's whole history were one day, humans show up six seconds before midnight. "
          "Life starts at about four in the morning. Then it's just tiny cells... for seventeen hours. "
          "Animals finally show up around nine at night. Dinosaurs arrive at ten forty-seven... and they're gone by eleven thirty-nine. "
          "And every king, every war, every invention you've ever heard of? All of it fits in the last tenth of a second.")

PLANET = (GLOW(150, "#4FA3FF", 0.10) + f"<circle r='110' fill='#4FA3FF' stroke='{INK}' stroke-width='8'/>"
          f"<path d='M-70 -40 Q-30 -80 20 -50 Q30 -10 -20 0 Q-70 5 -70 -40 Z M30 30 Q80 20 75 60 Q40 85 20 55 Z' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>")
CELL = lambda c: (f"<circle r='22' fill='{c}' opacity='.85' stroke='{INK}' stroke-width='3'/><circle r='8' cx='5' cy='-4' fill='{INK}' opacity='.5'/>")
FISH = (f"<path d='M-40 0 Q-10 -26 30 0 Q-10 26 -40 0 Z' fill='#FFB547' stroke='{INK}' stroke-width='4'/>"
        f"<path d='M28 0 L52 -16 L52 16 Z' fill='#FFB547' stroke='{INK}' stroke-width='4'/><circle cx='-22' cy='-4' r='4' fill='{INK}'/>")
TRILO = (f"<ellipse rx='34' ry='22' fill='#B9A38A' stroke='{INK}' stroke-width='4'/>"
         + "".join(f"<path d='M{x} -20 L{x} 20' stroke='{INK}' stroke-width='3'/>" for x in (-16, -4, 8, 20)))
DINO = (f"<path d='M-150 40 Q-60 -30 40 -10 L70 -120 Q80 -160 120 -150 Q150 -140 140 -120 L100 -110 L90 0 Q110 40 70 70 "
        f"L60 120 L40 120 L40 75 L-40 75 L-40 120 L-60 120 L-60 70 Q-110 60 -150 40 Z' fill='#6BCB77' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
        f"<circle cx='122' cy='-134' r='6' fill='{INK}'/>")
ROCK = (GLOW(70, "#FF8A3D", 0.25) + f"<circle r='48' fill='#7A6F8E' stroke='{INK}' stroke-width='7'/>"
        f"<circle cx='-14' cy='-10' r='10' fill='#5E5470'/><circle cx='16' cy='14' r='7' fill='#5E5470'/>"
        f"<path d='M30 -30 L140 -140 M10 -40 L100 -170 M40 -10 L170 -110' stroke='#FF8A3D' stroke-width='14' stroke-linecap='round' opacity='.7'/>")
CROWN = (f"<path d='M-60 30 L-60 -30 L-30 0 L0 -50 L30 0 L60 -30 L60 30 Z' fill='#FFD27A' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
BULB = (f"<circle cy='-20' r='44' fill='#FFF3A8' stroke='{INK}' stroke-width='6'/><rect x='-22' y='20' width='44' height='30' rx='6' fill='#9AA3B5' stroke='{INK}' stroke-width='5'/>")
ROCKET = (f"<path d='M0 -80 Q30 -40 26 40 L-26 40 Q-30 -40 0 -80 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
          f"<circle cy='-20' r='12' fill='#4FA3FF' stroke='{INK}' stroke-width='4'/><path d='M-26 20 L-46 50 L-26 44 Z M26 20 L46 50 L26 44 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/>")

def clock_scene(start=None, h=-1, m=-2):
    k = "2" if start else ""
    s = {"bg": "void", "transition": "none" if not start else "zoom",
         "fx": [{"type": "rays", "x": 270, "y": 580, "spin": 6, "opacity": 0.14, "color": "#FF6B9A"}, {"type": "pulse", "x": 270, "y": 580, "r": 180, "period": 1.0, "color": "#FF6B9A"}],
         "cam_start": {"zoom": 1.3, "cx": 270, "cy": 580}, "cam": [{"at": start or 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.2, "ease": "out"}],
         "objects": [{"id": "clk" + k, "x": 270, "y": 580, "svg": clock(170, h, m)},
                     {"id": "sec" + k, "x": 270, "y": 580, "svg": hand(170), "rot": -40, "anim": {"spin": 6}, "front": True},
                     {"id": "tiny" + k, "x": 270, "y": 430, "svg": text("YOU ARE HERE", 22, "#FF6B9A", 0), "front": True, "anim": {"bob": 4, "period": 0.8}}]}
    if start:
        s["start"] = start
    return s

scenes = [
    clock_scene(),
    {"start": "Life starts", "bg": "underwater", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "bubbles", "n": 30}],
     "objects": [{"id": f"cell{i}", "x": 110 + (i % 4) * 100, "y": 470 + (i // 4) * 120, "svg": CELL(c), "scale": 1.2,
                  "anim": {"bob": 10, "sway": 8, "period": 1.5 + i * 0.2}}
                 for i, c in enumerate(["#6BCB77", "#7FE0FF", "#C8FF4D", "#6BCB77", "#7FE0FF", "#C8FF4D", "#6BCB77", "#7FE0FF"])]},
    {"start": "Then it's just tiny cells", "bg": "void", "camera": "static", "transition": "cut",
     "fx": [{"type": "dust", "n": 30, "color": "#6BCB77"}],
     "objects": [{"id": "fast", "x": 270, "y": 580, "svg": clock(150, 0, 0), "anim": {"sway": 1, "period": 2}},
                 {"id": "fasth", "x": 270, "y": 580, "svg": hand(150, INK), "anim": {"spin": 720}, "front": True},
                 {"id": "c1", "x": 120, "y": 760, "svg": CELL("#6BCB77"), "anim": {"bob": 6, "period": 2}},
                 {"id": "c2", "x": 420, "y": 760, "svg": CELL("#7FE0FF"), "anim": {"bob": 6, "period": 2.4}}]},
    {"start": "Animals finally", "bg": "underwater", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "bubbles", "n": 20}],
     "objects": [{"id": "f1", "x": -60, "y": 520, "svg": FISH, "scale": 1.4, "keys": [{"at": "Animals finally", "x": 380, "dur": 3.0, "ease": "linear"}]},
                 {"id": "f2", "x": 600, "y": 620, "svg": FISH, "scale": -1.1, "keys": [{"at": "Animals finally", "x": 160, "dur": 3.0, "ease": "linear"}]},
                 {"id": "tr", "x": 300, "y": 790, "svg": TRILO, "scale": 1.3, "anim": {"drift": [-12, 0], "bob": 2, "period": 0.6}}]},
    {"start": "Dinosaurs arrive", "bg": "desert", "camera": "reveal", "cx": 300, "cy": 640, "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "dust", "n": 25, "color": "#FFD27A"}],
     "objects": [{"id": "dino", "x": 260, "y": 700, "svg": DINO, "anim": {"bob": 4, "sway": 2, "period": 1.2}}]},
    {"start": "and they're gone", "bg": "desert", "camera": "drift", "transition": "cut",
     "fx": [{"type": "embers", "n": 50}, {"type": "alarm", "period": 0.6}],
     "objects": [{"id": "dino2", "x": 260, "y": 700, "svg": DINO, "keys": [{"at": "eleven thirty-nine", "rot": 90, "y": 760, "opacity": 0.2, "dur": 0.4, "ease": "in"}]},
                 {"id": "rock", "x": 520, "y": 120, "svg": ROCK, "front": True, "keys": [{"at": "and they're gone", "x": 300, "y": 640, "dur": 1.0, "ease": "in"}]}]},
    {"start": "And every king", "bg": "night_city", "camera": "push", "transition": "flash",
     "fx": [{"type": "confetti", "n": 30}],
     "objects": [{"id": "crown", "x": 140, "y": 520, "svg": CROWN, "anim": {"bob": 8, "spin": 10, "period": 1}},
                 {"id": "bulb", "x": 270, "y": 640, "svg": BULB, "anim": {"bob": 8, "period": 1.2, "flicker": 0.2}},
                 {"id": "rocket", "x": 400, "y": 520, "svg": ROCKET, "anim": {"bob": 10, "period": 0.9}}]},
    clock_scene(start="All of it fits", h=-1, m=-1),
]

hud = [
    {"type": "title", "at": 0.05, "until": "Life starts", "small": "IF EARTH'S HISTORY WAS 1 DAY", "text": "HUMANS: 11:59:54 PM", "color": "#FF6B9A", "size": 56, "top": 150},
    {"type": "title", "at": "about four in the morning", "until": "Then it's just", "text": "4:00 AM", "small": "FIRST LIFE", "color": "#6BCB77", "size": 80, "captions": True},
    {"type": "title", "at": "for seventeen hours", "until": "Animals finally", "text": "17 HOURS OF CELLS", "color": "#C8FF4D", "size": 54, "captions": True},
    {"type": "title", "at": "ten forty-seven", "until": "and they're gone", "small": "DINOSAURS", "text": "10:47 PM", "color": "#FFB547", "size": 80, "captions": True},
    {"type": "title", "at": "the last tenth", "until": 99, "small": "ALL OF HISTORY", "text": "0.1 SECONDS", "color": "#FF6B9A", "size": 80, "captions": True},
]

save(E, {"ep": "x02", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#FF6B9A", "show_ep": False,
         "highlights": {"six seconds": "amber", "seventeen hours": "green", "ten forty-seven": "amber", "eleven thirty-nine": "amber", "last tenth of a second": "green"},
         "music": [{"track": "music/the-forest-awakes.mp3", "at": 0}, {"track": "music/fate.mp3", "at": "Dinosaurs arrive"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "eleven thirty-nine", "amp": 16, "dur": 0.5}],
         "flashes": [{"at": "eleven thirty-nine", "dur": 0.15, "color": "#FFB547"}]})
