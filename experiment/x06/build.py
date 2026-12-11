import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("You get one power: freeze time, or rewind ten seconds. Freezing sounds way better... until you try it. "
          "If time stops, light stops, so the whole world goes black. The air freezes too. "
          "Walking feels like pushing through concrete, and you can't even breathe. "
          "Rewinding ten seconds? You never trip, never miss a catch, never send the wrong text. So... still want to freeze time?")

PAUSE = (GLOW(140, "#7FE0FF", 0.14) + f"<circle r='105' fill='#7FE0FF' stroke='{INK}' stroke-width='9'/>"
         f"<rect x='-42' y='-50' width='28' height='100' rx='8' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
         f"<rect x='14' y='-50' width='28' height='100' rx='8' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>")
REW = (GLOW(140, "#FFB547", 0.14) + f"<circle r='105' fill='#FFB547' stroke='{INK}' stroke-width='9'/>"
       f"<path d='M-8 -48 L-62 0 L-8 48 Z M50 -48 L-4 0 L50 48 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
PHONE = (f"<rect x='-40' y='-70' width='80' height='140' rx='14' fill='#2A2540' stroke='{INK}' stroke-width='6'/>"
         f"<rect x='-30' y='-56' width='60' height='100' rx='6' fill='#7FE0FF'/>"
         f"<rect x='-24' y='-40' width='44' height='16' rx='8' fill='#F4F1FF'/><rect x='-14' y='-14' width='34' height='16' rx='8' fill='#C8FF4D'/>")
BALL = f"<circle r='22' fill='#FF6B6B' stroke='{INK}' stroke-width='5'/><path d='M-16 -14 Q0 0 -16 14 M16 -14 Q0 0 16 14' stroke='#FFFFFF' stroke-width='3' fill='none'/>"
BRICKS = "".join(f"<rect x='{x}' y='{y}' width='80' height='40' rx='3' fill='#9AA3B5' stroke='{INK}' stroke-width='4' opacity='.55'/>"
                 for y in range(-200, 200, 40) for x in range(-((y // 40) % 2) * 40 - 40, 300, 80))

def choice_scene(start=None):
    k = "2" if start else ""
    s = {"bg": "void", "transition": "none" if not start else "zoom",
         "fx": [{"type": "rays", "x": 270, "y": 580, "spin": 6, "opacity": 0.12, "color": "#7FE0FF"}, {"type": "dust", "n": 20}],
         "cam_start": {"zoom": 1.3, "cx": 270, "cy": 580}, "cam": [{"at": start or 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.2, "ease": "out"}],
         "objects": [{"id": "pz" + k, "x": 125, "y": 600, "svg": PAUSE, "scale": 0.8, "anim": {"bob": 8, "period": 1.4}},
                     {"id": "vs" + k, "x": 270, "y": 600, "svg": text("OR", 50, "#F4F1FF", 0), "anim": {"pulse": 0.08, "period": 0.6}},
                     {"id": "rw" + k, "x": 415, "y": 600, "svg": REW, "scale": 0.8, "anim": {"bob": 8, "period": 1.6}}]}
    if start:
        s["start"] = start
    return s

scenes = [
    choice_scene(),
    {"start": "Freezing sounds way better", "bg": "day_park", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.6}],
     "actors": [{"id": "hero", "char": "hero", "x": 180, "y": 815, "scale": 1.3, "pose": "cheer", "face": "happy",
                 "keys": [{"at": "until you try it", "pose": "point", "face": "focused", "dur": 0.2}]},
                {"id": "mia", "char": "mia", "x": 380, "y": 815, "scale": 1.3, "flip": True, "pose": "walk_a", "face": "neutral",
                 "keys": [{"at": "until you try it", "pose": "walk_b", "dur": 0.1}]}],
     "objects": [{"id": "ball", "x": 300, "y": 520, "svg": BALL, "front": True, "anim": {"spin": 90}, "keys": [{"at": "until you try it", "stop_anim": True}]}]},
    {"start": "If time stops", "bg": "void", "camera": "drift", "transition": "cut",
     "fx": ["glitch"],
     "actors": [{"id": "hero2", "char": "hero", "x": 230, "y": 815, "scale": 1.3, "pose": "reach_up", "face": "worried", "opacity": 0.35,
                 "keys": [{"at": "goes black", "opacity": 0.08, "dur": 0.4}]}],
     "objects": [{"id": "q", "x": 280, "y": 480, "svg": text("?", 120, "#7A6F8E", 0), "anim": {"bob": 6, "period": 1.2}}]},
    {"start": "The air freezes", "bg": "snow", "camera": "closeup", "focus": "hero3", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "snow", "n": 70, "speed": 0.02}],
     "actors": [{"id": "hero3", "char": "hero", "x": 200, "y": 810, "scale": 1.3, "pose": "tired", "face": "shocked"}]},
    {"start": "Walking feels like", "bg": "city_day", "camera": "pan_right", "transition": "cut",
     "front_props": f"<g transform='translate(300 640)'>{BRICKS}</g>",
     "fx": [{"type": "dust", "n": 40, "speed": 0.01}],
     "actors": [{"id": "hero4", "char": "hero", "x": 160, "y": 815, "scale": 1.3, "pose": "walk_a", "face": "determined",
                 "keys": [{"at": "pushing through concrete", "x": 185, "dur": 2.0, "ease": "linear"},
                          {"at": "can't even breathe", "face": "worried", "pose": "slump", "dur": 0.3}]}]},
    {"start": "Rewinding ten seconds", "bg": "day_park", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "left", "n": 20, "speed": 1.6}],
     "actors": [{"id": "hero5", "char": "hero", "x": 180, "y": 815, "scale": 1.3, "pose": "catch", "face": "happy",
                 "keys": [{"at": "never send the wrong text", "pose": "hold", "face": "smug", "dur": 0.2}]}],
     "objects": [{"id": "rw3", "x": 400, "y": 480, "svg": REW, "scale": 0.6, "anim": {"bob": 8, "pulse": 0.06, "period": 0.8}},
                 {"id": "ph", "x": "hero5.hand", "y": 0, "svg": PHONE, "front": True, "scale": 0.5, "opacity": 0,
                  "keys": [{"at": "never send the wrong text", "opacity": 1, "attach": "hero5.hand", "dx": 0, "dy": -20, "dur": 0.1}]}]},
    choice_scene(start="So#2"),
]
# phone placeholder x must be a number
scenes[5]["objects"][1]["x"] = 230

hud = [
    {"type": "title", "at": 0.05, "until": "Freezing sounds", "small": "PICK ONE POWER", "text": "FREEZE OR REWIND?", "color": "#7FE0FF", "size": 60, "top": 150},
    {"type": "title", "at": "goes black", "until": "The air freezes", "text": "NO LIGHT", "color": "#7A6F8E", "size": 84, "captions": True},
    {"type": "title", "at": "can't even breathe", "until": "Rewinding ten seconds", "text": "NO AIR", "color": "#FF6B6B", "size": 84, "captions": True},
    {"type": "endcard", "at": "still want to freeze time", "text": "Freeze or rewind?", "a": "FREEZE", "b": "REWIND"},
]

save(E, {"ep": "x06", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#7FE0FF", "show_ep": False,
         "highlights": {"goes black": "amber", "concrete": "amber", "can't even breathe": "amber", "never trip": "green"},
         "music": [{"track": "music/syntheticity.mp3", "at": 0}, {"track": "music/unknown.mp3", "at": "If time stops"}, {"track": "music/from-here.mp3", "at": "Rewinding ten seconds"}],
         "music_db_below_voice": 20,
         "flashes": [{"at": "If time stops", "dur": 0.12, "color": "#7FE0FF"}]})
