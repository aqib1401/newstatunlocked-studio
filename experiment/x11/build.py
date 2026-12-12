import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("Would you rather shrink to the size of an ant, or grow ten times taller? "
          "Ant-sized, you could fall off a skyscraper and walk away, because the air slows you down so much. "
          "But you'd lose heat so fast you'd have to eat all day just to stay warm. "
          "Ten times taller, you'd weigh a thousand times more, but your bones would only be a hundred times stronger. "
          "Your very first step would break your legs. So... ant or giant?")

BONE = (f"<rect x='-90' y='-16' width='180' height='32' rx='14' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
        + "".join(f"<circle cx='{x}' cy='{y}' r='22' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>" for x in (-92, 92) for y in (-16, 16)))
CRACK = "<path d='M-6 -30 L8 -8 L-6 6 L10 30' stroke='#FF4D4D' stroke-width='8' fill='none' stroke-linecap='round'/>"
FOOD = (f"<path d='M-60 0 Q0 -60 60 0 Z' fill='#FFB547' stroke='{INK}' stroke-width='5'/><rect x='-64' y='0' width='128' height='16' rx='6' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>"
        f"<rect x='-60' y='16' width='120' height='22' rx='8' fill='#E8A85C' stroke='{INK}' stroke-width='5'/>")
VS = text("OR", 60, "#F4F1FF", 0)

def choice_scene(start=None):
    s = {"bg": "void", "transition": "none" if not start else "zoom",
         "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 6, "opacity": 0.14}],
         "objects": [{"id": "a" + ("2" if start else ""), "x": 150, "y": 600, "svg": ant(1.4), "anim": {"bob": 4, "period": 0.5}},
                     {"id": "o" + ("2" if start else ""), "x": 270, "y": 600, "svg": VS, "anim": {"pulse": 0.06, "period": 0.8}}],
         "actors": [{"id": "g" + ("2" if start else ""), "char": "hero", "x": 400, "y": 840, "scale": 2.0, "pose": "stand", "face": "smug"}]}
    if start:
        s["start"] = start
    else:
        s["cam_start"] = {"zoom": 1.3, "cx": 270, "cy": 600}
        s["cam"] = [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}]
    return s

scenes = [
    choice_scene(),
    {"start": "Ant-sized, you could fall", "bg": "sky", "camera": "static", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 2, "opacity": 0.7}, {"type": "speedlines", "dir": "up", "n": 18, "speed": 1.0}],
     "objects": [{"id": "fa", "x": 270, "y": 420, "svg": ant(1.6), "anim": {"sway": 14, "bob": 10, "period": 1.2},
                  "keys": [{"at": "walk away", "y": 620, "dur": 1.2, "ease": "out"}]}]},
    {"start": "But you'd lose heat", "bg": "snow", "camera": "push", "transition": "cut",
     "fx": [{"type": "snow", "n": 60, "speed": 0.8}],
     "objects": [{"id": "ca", "x": 200, "y": 700, "svg": ant(1.6), "anim": {"sway": 2, "period": 0.15}},
                 {"id": "fd", "x": 370, "y": 700, "svg": FOOD, "opacity": 0,
                  "keys": [{"at": "eat all day", "opacity": 1, "dur": 0.2, "sfx": "swish"}]}]},
    {"start": "Ten times taller#2", "bg": "city_day", "camera": "zoom_out", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.5}],
     "actors": [{"id": "giant", "char": "hero", "x": 260, "y": 900, "scale": 3.4, "pose": "stand", "face": "happy",
                 "keys": [{"at": "a thousand times more", "face": "worried", "dur": 0.2}]}]},
    {"start": "but your bones", "bg": "void", "camera": "push", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 120, "period": 0.8, "color": "#FF6B6B"}],
     "objects": [{"id": "bone", "x": 270, "y": 560, "svg": BONE, "scale": 1.3, "anim": {"sway": 2, "period": 0.4}},
                 {"id": "cr", "x": 270, "y": 560, "svg": CRACK, "scale": 1.6, "front": True, "opacity": 0,
                  "keys": [{"at": "hundred times stronger", "opacity": 1, "dur": 0.15}]}]},
    {"start": "Your very first step", "bg": "city_day", "camera": "closeup", "focus": "giant2", "zoom": 1.4, "transition": "cut",
     "actors": [{"id": "giant2", "char": "hero", "x": 260, "y": 900, "scale": 3.4, "pose": "walk_a", "face": "worried",
                 "keys": [{"at": "break your legs", "pose": "fall", "face": "shocked", "dur": 0.3, "sfx": "thud"}]}]},
    choice_scene(start="ant or giant"),
]

hud = [
    {"type": "title", "at": 0.05, "until": "Ant-sized, you could", "small": "PICK ONE", "text": "ANT OR GIANT?", "color": "#C8FF4D", "size": 72, "top": 150},
    {"type": "title", "at": "walk away", "until": "But you'd lose heat", "text": "SURVIVE ANY FALL", "color": "#6BCB77", "size": 60, "captions": True},
    {"type": "title", "at": "a thousand times more", "until": "but your bones", "small": "YOUR WEIGHT", "text": "×1,000", "color": "#FF6B6B", "size": 90, "captions": True},
    {"type": "title", "at": "hundred times stronger", "until": "Your very first step", "small": "YOUR BONES", "text": "×100", "color": "#FFB547", "size": 90, "captions": True},
    {"type": "endcard", "at": "ant or giant", "text": "Ant or giant?", "a": "ANT", "b": "GIANT"},
]

save(E, {"ep": "x11", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#C8FF4D", "show_ep": False,
         "highlights": {"walk away": "green", "eat all day": "amber", "a thousand times more": "amber", "break your legs": "amber"},
         "music": [{"track": "music/syntheticity.mp3", "at": 0}, {"track": "music/crossroads.mp3", "at": "Ten times taller"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "break your legs", "amp": 16, "dur": 0.45}]})
