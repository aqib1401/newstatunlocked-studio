import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("One million dollars right now... or one penny that doubles every day for a month. Most people grab the million. "
          "And after three weeks, the penny is only at ten thousand dollars, so you feel pretty smart. Then it explodes. "
          "Day twenty-eight: one point three million. Day twenty-nine: two point seven. Day thirty: five point four million dollars. "
          "Even in February, the penny still wins. So which one did you pick?")

VS = text("VS", 64, "#FF6B6B", 0)
STACK = lambda n: f"<g>{bills(n, 170)}</g>"
CHEST = (f"<rect x='-90' y='-40' width='180' height='90' rx='10' fill='#8B5E3C' stroke='{INK}' stroke-width='7'/>"
         f"<path d='M-90 -40 Q0 -110 90 -40 Z' fill='#A0703F' stroke='{INK}' stroke-width='7'/>"
         f"<rect x='-14' y='-30' width='28' height='34' rx='4' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>")
FEB = (f"<rect x='-90' y='-100' width='180' height='200' rx='12' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
       f"<rect x='-90' y='-100' width='180' height='50' rx='12' fill='#FF6B9A' stroke='{INK}' stroke-width='7'/>"
       + text("FEB", 34, "#FFFFFF", -75, stroke=False) + text("28", 90, INK, 20, stroke=False))

def coins(n, spread=200, y0=0):
    import random
    rnd = random.Random(n)
    return "".join(f"<g transform='translate({rnd.uniform(-spread, spread):.0f} {y0 - rnd.uniform(0, spread*0.8):.0f}) scale(.5)'>{coin(60, '1¢')}</g>" for _ in range(n))

scenes = [
    {"bg": "void", "transition": "none",
     "fx": [{"type": "rays", "x": 270, "y": 580, "spin": 8, "opacity": 0.14, "color": "#6BCB77"}, {"type": "dust", "n": 24, "color": "#FFD27A"}],
     "cam_start": {"zoom": 1.3, "cx": 270, "cy": 580}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.2, "ease": "out"}],
     "objects": [{"id": "stack", "x": 140, "y": 680, "svg": STACK(9), "anim": {"bob": 6, "period": 1.2}},
                 {"id": "vs", "x": 270, "y": 600, "svg": VS, "anim": {"pulse": 0.08, "period": 0.6}},
                 {"id": "penny", "x": 400, "y": 600, "svg": coin(56), "anim": {"spin": 0, "bob": 8, "sway": 8, "period": 1.0}}]},
    {"start": "Most people grab", "bg": "cool_interior", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "confetti", "n": 20}],
     "actors": [{"id": "hero", "char": "hero", "x": 180, "y": 810, "scale": 1.3, "pose": "cheer", "face": "happy"}],
     "objects": [{"id": "stk", "x": 360, "y": 760, "svg": STACK(12), "anim": {"bob": 3, "period": 0.8}}]},
    {"start": "And after three weeks", "bg": "cool_interior", "camera": "closeup", "focus": "hero", "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "dust", "n": 20}],
     "actors": [{"id": "hero", "char": "hero", "x": 180, "y": 810, "scale": 1.3, "pose": "shrug", "face": "smug"}],
     "objects": [{"id": "small", "x": 360, "y": 600, "svg": f"<g transform='scale(.6)'>{coins(6, 120)}</g>", "anim": {"bob": 4, "period": 1.4}}]},
    {"start": "Then it explodes", "bg": "void", "camera": "pull", "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 20, "opacity": 0.2, "color": "#FFD27A"}, {"type": "confetti", "n": 40}],
     "objects": [{"id": "pile", "x": 270, "y": 760, "svg": coins(40, 240), "scale": 0.4,
                  "keys": [{"at": "Then it explodes", "scale": 1.0, "dur": 0.6, "ease": "back", "sfx": "boom"}]}]},
    {"start": "Day twenty-eight", "bg": "night_city", "camera": "tilt_up", "from_y": 700, "to_y": 520, "transition": "cut",
     "fx": [{"type": "confetti", "n": 30}, {"type": "pulse", "x": 270, "y": 600, "r": 160, "period": 0.8, "color": "#C8FF4D"}],
     "objects": [{"id": "chest", "x": 270, "y": 700, "svg": CHEST, "scale": 1.3, "anim": {"bob": 6, "period": 0.6}},
                 {"id": "rain", "x": 270, "y": 560, "svg": coins(14, 200), "scale": 0.7, "anim": {"drift": [0, 60], "sway": 4, "period": 1}}]},
    {"start": "Day thirty", "bg": "sky", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.2, "transition": "zoom",
     "fx": [{"type": "speedlines", "dir": "left", "n": 20, "speed": 1.2}, {"type": "confetti", "n": 40}],
     "objects": [{"id": "giant", "x": 270, "y": 600, "svg": coin(150, "1¢"), "anim": {"spin": 0, "bob": 12, "sway": 6, "period": 1.4}}]},
    {"start": "Even in February", "bg": "warm_interior", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 20}],
     "actors": [{"id": "hero3", "char": "hero", "x": 160, "y": 810, "scale": 1.3, "pose": "facepalm", "face": "shocked"}],
     "objects": [{"id": "feb", "x": 360, "y": 560, "svg": FEB, "anim": {"sway": 4, "period": 1.2}}]},
    {"start": "So which one", "bg": "void", "camera": "static", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 580, "spin": 8, "opacity": 0.14, "color": "#6BCB77"}],
     "objects": [{"id": "stack2", "x": 140, "y": 680, "svg": STACK(9), "anim": {"bob": 6, "period": 1.2}},
                 {"id": "vs2", "x": 270, "y": 600, "svg": VS, "anim": {"pulse": 0.08, "period": 0.6}},
                 {"id": "penny2", "x": 400, "y": 600, "svg": coin(56), "anim": {"bob": 8, "sway": 8, "period": 1.0}}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Most people grab", "small": "WHICH WOULD YOU TAKE?", "text": "$1,000,000 OR 1¢", "sub": "THAT DOUBLES DAILY FOR A MONTH", "color": "#6BCB77", "size": 48, "top": 150},
    {"type": "marker", "at": "ten thousand dollars", "until": "Then it explodes", "label": "DAY 21", "text": "$10,486", "color": "#FFB547"},
    {"type": "marker", "at": "Day twenty-eight", "until": "Day twenty-nine", "label": "DAY 28", "text": "$1.3 MILLION", "color": "#C8FF4D", "size": 64},
    {"type": "marker", "at": "Day twenty-nine", "until": "Day thirty", "label": "DAY 29", "text": "$2.7 MILLION", "color": "#C8FF4D", "size": 64},
    {"type": "marker", "at": "Day thirty", "until": "Even in February", "label": "DAY 30", "text": "$5.4 MILLION", "color": "#FFD27A", "size": 70},
    {"type": "endcard", "at": "So which one", "text": "Which did you pick?", "a": "$1M NOW", "b": "THE PENNY"},
]

save(E, {"ep": "x05", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#6BCB77", "show_ep": False,
         "highlights": {"ten thousand dollars": "amber", "five point four million dollars": "green", "still wins": "green"},
         "music": [{"track": "music/daybreak.mp3", "at": 0}, {"track": "music/crossroads.mp3", "at": "Then it explodes"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "Then it explodes", "amp": 14, "dur": 0.45}]})
