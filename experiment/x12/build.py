import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("Would you rather spend one day on Venus, or one year on Mars? Sounds easy. "
          "But one day on Venus lasts two hundred forty-three Earth days. That's longer than its whole year. "
          "And it's hot enough to melt lead, about four hundred sixty-five degrees. "
          "One year on Mars is six hundred eighty-seven Earth days, almost two of ours, "
          "at about minus sixty degrees, with air you can't breathe. So... Venus day, or Mars year?")

VENUS = planet(110, "#E8B84A", "#C98A2E")
MARS = planet(100, "#C4553A", "#8A3424")
THERMO = lambda c, lvl: (f"<rect x='-22' y='-150' width='44' height='220' rx='22' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
                         f"<circle cy='90' r='40' fill='{c}' stroke='{INK}' stroke-width='7'/><rect x='-11' y='{70 - lvl}' width='22' height='{lvl}' fill='{c}'/>")
VS = text("OR", 60, "#F4F1FF", 0)

def choice_scene(start=None):
    s = {"bg": "space", "transition": "none" if not start else "zoom", "fx": ["stars"],
         "objects": [{"id": "v" + ("2" if start else ""), "x": 125, "y": 620, "svg": VENUS, "scale": 0.7, "anim": {"bob": 5, "period": 2}},
                     {"id": "o" + ("2" if start else ""), "x": 265, "y": 620, "svg": VS, "anim": {"pulse": 0.06, "period": 0.8}},
                     {"id": "m" + ("2" if start else ""), "x": 405, "y": 620, "svg": MARS, "scale": 0.75, "anim": {"bob": 5, "period": 2.3}}]}
    if start:
        s["start"] = start
    else:
        s["cam_start"] = {"zoom": 1.3, "cx": 270, "cy": 600}
        s["cam"] = [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}]
    return s

scenes = [
    choice_scene(),
    {"start": "But one day on Venus", "bg": "space", "camera": "push", "transition": "whip", "whip_dir": "left", "fx": ["stars"],
     "objects": [{"id": "vb", "x": 270, "y": 640, "svg": VENUS, "scale": 1.4, "anim": {"spin": 4}},
                 {"id": "cal", "x": 270, "y": 640, "svg": cal(243, "#E8B84A"), "scale": 1.8, "front": True, "opacity": 0,
                  "keys": [{"at": "two hundred forty-three", "opacity": 1, "dur": 0.25, "ease": "back", "sfx": "thud"}]}]},
    {"start": "That's longer", "bg": "void", "camera": "static", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.14, "color": "#E8B84A"}],
     "objects": [{"id": "d", "x": 270, "y": 500, "svg": text("1 DAY = 243", 64, "#FFD27A", 0)},
                 {"id": "y", "x": 270, "y": 620, "svg": text("1 YEAR = 225", 64, "#F4F1FF", 0)}]},
    {"start": "And it's hot", "bg": "desert", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "embers", "n": 40}, {"type": "pulse", "x": 270, "y": 560, "r": 120, "period": 0.8, "color": "#FF6B6B"}],
     "objects": [{"id": "th", "x": 270, "y": 560, "svg": THERMO("#FF4D4D", 30), "keys": [{"at": "melt lead", "svg": THERMO("#FF4D4D", 210), "dur": 0.4}]}]},
    {"start": "One year on Mars#2", "bg": "mars", "camera": "pan_left", "transition": "zoom",
     "fx": [{"type": "dust", "n": 40, "color": "#FFB547"}],
     "actors": [{"id": "hero", "char": "hero", "x": 200, "y": 822, "scale": 1.3, "pose": "think", "face": "worried"}],
     "objects": [{"id": "cal2", "x": 380, "y": 590, "svg": cal(687, "#C4553A"), "scale": 1.6, "anim": {"bob": 5, "period": 1}}]},
    {"start": "at about minus sixty", "bg": "mars", "camera": "closeup", "focus": "hero2", "zoom": 1.9, "transition": "cut",
     "fx": [{"type": "snow", "n": 40, "speed": 0.4}],
     "actors": [{"id": "hero2", "char": "hero", "x": 200, "y": 822, "scale": 1.3, "pose": "tired", "face": "shocked",
                 "keys": [{"at": "can't breathe", "pose": "slump", "dur": 0.3}]}]},
    choice_scene(start="Venus day, or"),
]

hud = [
    {"type": "title", "at": 0.05, "until": "Sounds easy", "small": "PICK ONE", "text": "VENUS OR MARS?", "sub": "1 DAY THERE OR 1 YEAR THERE", "color": "#FFD27A", "size": 62, "top": 150},
    {"type": "title", "at": "two hundred forty-three", "until": "That's longer", "small": "ONE VENUS DAY", "text": "243 EARTH DAYS", "color": "#FFD27A", "size": 52, "captions": True},
    {"type": "title", "at": "melt lead", "until": "One year on Mars#2", "text": "465°C", "color": "#FF6B6B", "size": 96, "captions": True},
    {"type": "title", "at": "six hundred eighty-seven", "until": "at about minus sixty", "small": "ONE MARS YEAR", "text": "687 EARTH DAYS", "color": "#FF8A3D", "size": 52, "captions": True},
    {"type": "title", "at": "minus sixty", "until": "So", "text": "−60°C", "color": "#7FE0FF", "size": 96, "captions": True},
    {"type": "endcard", "at": "Venus day, or", "text": "Venus or Mars?", "a": "VENUS DAY", "b": "MARS YEAR"},
]

save(E, {"ep": "x12", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#FFD27A", "show_ep": False,
         "highlights": {"two hundred forty-three Earth days": "amber", "longer than its whole year": "green", "melt lead": "amber", "can't breathe": "amber"},
         "music": [{"track": "music/surreptitious.mp3", "at": 0}, {"track": "music/find-you.mp3", "at": "One year on Mars"}],
         "music_db_below_voice": 20,
         "flashes": [{"at": "melt lead", "dur": 0.12, "color": "#FF6B6B"}]})
