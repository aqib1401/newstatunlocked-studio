import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("Would you rather live on the Moon, or under the sea? "
          "On the Moon, you'd weigh six times less and jump six times higher. "
          "But one day there lasts about a month. Two weeks of sunlight, then two weeks of freezing dark. "
          "Under the sea, every ten meters down adds as much pressure as the whole sky above you. "
          "But people already live in a lab off Florida, nineteen meters underwater. So... Moon, or sea?")

DOME = (f"<path d='M-150 0 Q-150 -170 0 -170 Q150 -170 150 0 Z' fill='#7FE0FF' opacity='0.35' stroke='#C9F4FF' stroke-width='6'/>"
        f"<rect x='-170' y='0' width='340' height='30' fill='#5A6380' stroke='{INK}' stroke-width='6'/>"
        f"<rect x='-60' y='-60' width='50' height='60' fill='#FFD27A' stroke='{INK}' stroke-width='4'/><rect x='20' y='-90' width='60' height='90' fill='#9AA3B5' stroke='{INK}' stroke-width='4'/>")
LAB = (f"<rect x='-170' y='-70' width='340' height='120' rx='40' fill='#C9C3D8' stroke='{INK}' stroke-width='7'/>"
       + "".join(f"<circle cx='{x}' cy='-10' r='22' fill='#FFD27A' stroke='{INK}' stroke-width='5'/>" for x in (-100, -30, 40, 110))
       + f"<path d='M-150 50 L-170 110 M150 50 L170 110' stroke='{INK}' stroke-width='10'/>")
FISH = lambda c: (f"<ellipse rx='34' ry='18' fill='{c}' stroke='{INK}' stroke-width='4'/><path d='M30 0 L56 -16 L56 16 Z' fill='{c}' stroke='{INK}' stroke-width='4'/>"
                  f"<circle cx='-18' cy='-4' r='4' fill='{INK}'/>")
PRESS = "".join(f"<path d='M{x} -160 L{x} -40' stroke='#7FE0FF' stroke-width='10' stroke-linecap='round'/><path d='M{x-14} -60 L{x} -36 L{x+14} -60' stroke='#7FE0FF' stroke-width='10' fill='none' stroke-linecap='round'/>" for x in (-120, -40, 40, 120))
VS = text("OR", 60, "#F4F1FF", 0)
EARTHBALL = planet(80, "#3E8EDE", "#6BCB77")

def choice_scene(start=None):
    k = "2" if start else ""
    s = {"bg": "void", "transition": "none" if not start else "zoom", "fx": ["stars"],
         "objects": [{"id": "m" + k, "x": 125, "y": 620, "svg": moon(80), "anim": {"bob": 5, "period": 2}},
                     {"id": "o" + k, "x": 270, "y": 620, "svg": VS, "anim": {"pulse": 0.06, "period": 0.8}},
                     {"id": "s" + k, "x": 410, "y": 620, "svg": GLOW(110, "#4FA3FF", 0.12) + f"<circle r='80' fill='#1E5A8A' stroke='{INK}' stroke-width='7'/>", "anim": {"bob": 5, "period": 2.3}},
                     {"id": "f" + k, "x": 410, "y": 620, "svg": FISH("#FFB547"), "anim": {"drift": [20, 0], "period": 1.5}}]}
    if start:
        s["start"] = start
    else:
        s["cam_start"] = {"zoom": 1.3, "cx": 270, "cy": 600}
        s["cam"] = [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}]
    return s

scenes = [
    choice_scene(),
    {"start": "On the Moon#2", "bg": "space", "camera": "push", "transition": "whip", "whip_dir": "left", "fx": ["stars"],
     "actors": [{"id": "hero", "char": "hero", "x": 220, "y": 822, "scale": 1.3, "pose": "crouch", "face": "determined",
                 "keys": [{"at": "jump six times", "pose": "jump", "face": "happy", "lift": 240, "dur": 0.7, "ease": "out", "sfx": "boing"},
                          {"at": "jump six times+1.2", "pose": "stand", "lift": 0, "dur": 0.9, "ease": "inout"}]}],
     "objects": [{"id": "e1", "x": 420, "y": 520, "svg": EARTHBALL, "scale": 0.5, "anim": {"spin": 10}}]},
    {"start": "But one day there", "bg": "desert", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 6, "opacity": 0.16, "color": "#FFD27A"}],
     "objects": [{"id": "cal", "x": 270, "y": 620, "svg": cal(30, "#FFD27A"), "scale": 1.6, "anim": {"bob": 4, "period": 1}}]},
    {"start": "then two weeks of freezing", "bg": "snow", "camera": "push", "transition": "flash",
     "fx": [{"type": "snow", "n": 60, "speed": 0.6}],
     "actors": [{"id": "hero2", "char": "hero", "x": 270, "y": 822, "scale": 1.3, "pose": "tired", "face": "worried"}]},
    {"start": "Under the sea#2", "bg": "underwater", "camera": "tilt_up", "from_y": 700, "to_y": 560, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "bubbles", "n": 30}],
     "actors": [{"id": "hero3", "char": "hero", "x": 270, "y": 822, "scale": 1.3, "pose": "slump", "face": "shocked"}],
     "objects": [{"id": "pr", "x": 270, "y": 560, "svg": PRESS, "anim": {"bob": 10, "period": 0.6}, "opacity": 0,
                  "keys": [{"at": "as much pressure", "opacity": 1, "dur": 0.3, "sfx": "thud"}]}]},
    {"start": "But people already", "bg": "underwater", "camera": "zoom_in", "transition": "cut",
     "fx": [{"type": "bubbles", "n": 24}, {"type": "dust", "n": 20, "speed": 0.2, "color": "#7FE0FF"}],
     "objects": [{"id": "lab", "x": 270, "y": 680, "svg": LAB, "anim": {"bob": 3, "period": 3}},
                 {"id": "fa", "x": 120, "y": 520, "svg": FISH("#FFB547"), "anim": {"drift": [60, 0], "period": 3}},
                 {"id": "fb", "x": 420, "y": 560, "svg": FISH("#FF6B6B"), "flip": True, "anim": {"drift": [-50, 0], "period": 3.4}}]},
    choice_scene(start="So... Moon, or"),
]

hud = [
    {"type": "title", "at": 0.05, "until": "On the Moon#2", "small": "PICK ONE", "text": "MOON OR SEA?", "sub": "YOU HAVE TO LIVE THERE", "color": "#7FE0FF", "size": 66, "top": 150},
    {"type": "title", "at": "jump six times", "until": "But one day there", "small": "ON THE MOON", "text": "6× HIGHER JUMPS", "color": "#C8FF4D", "size": 58, "captions": True},
    {"type": "title", "at": "about a month", "until": "Under the sea#2", "small": "ONE MOON DAY", "text": "≈ 1 MONTH", "color": "#FFD27A", "size": 80, "captions": True},
    {"type": "title", "at": "every ten meters", "until": "But people already", "small": "EVERY 10 M DOWN", "text": "+1 SKY OF PRESSURE", "color": "#7FE0FF", "size": 50, "captions": True},
    {"type": "title", "at": "nineteen meters", "until": "So... Moon, or", "small": "PEOPLE LIVE IN A LAB", "text": "19 M UNDERWATER", "color": "#C8FF4D", "size": 56, "captions": True},
    {"type": "endcard", "at": "So... Moon, or", "text": "Moon or sea?", "a": "MOON", "b": "SEA"},
]

save(E, {"ep": "x18", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#7FE0FF", "show_ep": False,
         "highlights": {"six times higher": "green", "about a month": "amber", "freezing dark": "amber", "nineteen meters underwater": "green"},
         "music": [{"track": "music/lost-islands.mp3", "at": 0}, {"track": "music/home.mp3", "at": "Under the sea#2"}],
         "music_db_below_voice": 20})
