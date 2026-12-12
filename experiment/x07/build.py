import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("Fold a piece of paper forty-two times and it would reach the Moon. Every fold doubles it. "
          "Seven folds: as thick as a notebook. Twenty-seven folds: higher than Mount Everest. "
          "Thirty folds: past the edge of space. Forty-two folds: all the way to the Moon. "
          "And at one hundred and three folds, it would be wider than the whole observable universe. "
          "The catch? The world record is twelve folds.")

SHEET = f"<rect x='-120' y='-80' width='240' height='160' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/><path d='M0 -80 L0 80' stroke='#C9C3D8' stroke-width='5' stroke-dasharray='12 10'/>"
BOOK = (f"<rect x='-110' y='-34' width='220' height='68' rx='8' fill='#FF6B6B' stroke='{INK}' stroke-width='7'/>"
        f"<rect x='-100' y='-22' width='200' height='44' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
        + "".join(f"<path d='M-100 {y} L100 {y}' stroke='#C9C3D8' stroke-width='3'/>" for y in (-10, 2, 14)))
GALAXY = (GLOW(200, "#B48CFF", 0.10) + "".join(f"<ellipse rx='{r}' ry='{r*0.38:.0f}' fill='none' stroke='{c}' stroke-width='7' opacity='0.7' transform='rotate({a})'/>"
                                               for r, c, a in ((190, "#B48CFF", -20), (140, "#7FE0FF", -10), (90, "#FFD27A", 0)))
          + "<circle r='34' fill='#FFF3D6'/>")

scenes = [
    {"bg": "space", "transition": "none", "fx": ["stars", {"type": "dust", "n": 20, "color": "#7FE0FF"}],
     "cam_start": {"zoom": 1.35, "cx": 270, "cy": 700}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.6, "ease": "out"}],
     "objects": [{"id": "moon0", "x": 300, "y": 440, "svg": moon(90), "anim": {"bob": 4, "period": 3}},
                 {"id": "st0", "x": 270, "y": 980, "svg": strip(560), "anim": {"sway": 1, "period": 2}}]},
    {"start": "Every fold doubles", "bg": "void", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 6, "opacity": 0.12}],
     "objects": [{"id": "sh", "x": 270, "y": 560, "svg": SHEET, "scale": 1.2,
                  "keys": [{"at": "doubles it", "scale": 0.8, "dur": 0.3, "ease": "back", "sfx": "swish"}]},
                 {"id": "x2", "x": 270, "y": 720, "svg": text("×2", 90, "#C8FF4D", 0), "opacity": 0,
                  "keys": [{"at": "doubles it", "opacity": 1, "dur": 0.2}]}]},
    {"start": "Seven folds", "bg": "warm_interior", "camera": "push", "transition": "cut", "fx": [{"type": "dust", "n": 20}],
     "actors": [{"id": "hero", "char": "hero", "x": 160, "y": 810, "scale": 1.3, "pose": "hold", "face": "focused"}],
     "objects": [{"id": "book", "x": 350, "y": 600, "svg": BOOK, "anim": {"bob": 5, "period": 1.2}}]},
    {"start": "Twenty-seven folds", "bg": "snow", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "snow", "n": 40, "speed": 0.5}],
     "objects": [{"id": "mt", "x": 200, "y": 820, "svg": mountain(340, 300)},
                 {"id": "st1", "x": 390, "y": 820, "svg": strip(460, 40), "anim": {"sway": 1, "period": 2}}]},
    {"start": "Thirty folds", "bg": "earth_orbit", "camera": "zoom_out", "transition": "cut", "fx": ["stars"],
     "objects": [{"id": "st2", "x": 270, "y": 1000, "svg": strip(560, 40), "anim": {"drift": [0, -30]}}]},
    {"start": "Forty-two folds", "bg": "space", "camera": "reveal", "cx": 270, "cy": 760, "zoom": 2.0, "transition": "zoom",
     "fx": ["stars", {"type": "rays", "x": 300, "y": 440, "spin": 4, "opacity": 0.12, "color": "#E8E4F4"}],
     "objects": [{"id": "moon1", "x": 300, "y": 440, "svg": moon(100), "anim": {"bob": 4, "period": 3}},
                 {"id": "st3", "x": 290, "y": 1000, "svg": strip(470), "front": False}]},
    {"start": "And at one hundred", "bg": "space", "camera": "static", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "warp", "x": 270, "y": 560, "n": 90, "speed": 1.5}, "stars"],
     "objects": [{"id": "gal", "x": 270, "y": 560, "svg": GALAXY, "scale": 0.5, "anim": {"spin": 12},
                  "keys": [{"at": "wider than the whole", "scale": 1.3, "dur": 1.6, "ease": "out"}]}]},
    {"start": "The catch", "bg": "cool_interior", "camera": "closeup", "focus": "hero2", "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "dust", "n": 20}],
     "actors": [{"id": "hero2", "char": "hero", "x": 180, "y": 810, "scale": 1.3, "pose": "shrug", "face": "smug",
                 "keys": [{"at": "twelve folds", "pose": "facepalm", "face": "worried", "dur": 0.2}]}],
     "objects": [{"id": "sh2", "x": 370, "y": 560, "svg": SHEET, "scale": 0.5, "anim": {"sway": 6, "period": 0.8}}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Every fold doubles", "small": "FOLD PAPER 42 TIMES", "text": "IT REACHES THE MOON", "color": "#C8FF4D", "size": 54, "top": 150},
    {"type": "marker", "at": "Seven folds", "until": "Twenty-seven folds", "label": "7 FOLDS", "text": "1.3 CM", "color": "#FFB547"},
    {"type": "marker", "at": "Twenty-seven folds", "until": "Thirty folds", "label": "27 FOLDS", "text": "13 KM", "color": "#7FE0FF"},
    {"type": "marker", "at": "Thirty folds", "until": "Forty-two folds", "label": "30 FOLDS", "text": "107 KM", "color": "#B48CFF"},
    {"type": "marker", "at": "Forty-two folds", "until": "And at one hundred", "label": "42 FOLDS", "text": "THE MOON", "color": "#C8FF4D"},
    {"type": "marker", "at": "one hundred and three folds", "until": "The catch", "label": "103 FOLDS", "text": "THE UNIVERSE", "color": "#FFD27A", "size": 66},
    {"type": "title", "at": "world record", "until": "end:twelve folds", "small": "WORLD RECORD", "text": "12 FOLDS", "color": "#FF6B6B", "size": 80, "captions": True},
]

save(E, {"ep": "x07", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#C8FF4D", "show_ep": False,
         "highlights": {"reach the Moon": "green", "all the way to the Moon": "green", "observable universe": "green", "twelve folds": "amber"},
         "music": [{"track": "music/syntheticity.mp3", "at": 0}, {"track": "music/destiny.mp3", "at": "Forty-two folds"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "wider than the whole", "amp": 10, "dur": 0.4}]})
