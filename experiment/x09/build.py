import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("The deepest place humans have ever reached could swallow Mount Everest. "
          "Number five: the deepest free dive, two hundred fourteen meters, on one breath. "
          "Number four: the deepest scuba dive, three hundred thirty-two meters. "
          "Number three: the Titanic, three thousand eight hundred meters down. "
          "Number two: the world's deepest mine, about four kilometers underground. "
          "And number one... the Challenger Deep. Almost eleven kilometers down. "
          "Drop Everest in, and its peak would still be two kilometers underwater.")

SHIP = (f"<path d='M-200 0 L180 0 L150 50 L-170 50 Z' fill='#2B2B33' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<rect x='-150' y='-34' width='280' height='34' fill='#E8E4F4' stroke='{INK}' stroke-width='6'/>"
        + "".join(f"<rect x='{x}' y='-90' width='34' height='58' fill='#FFB547' stroke='{INK}' stroke-width='5'/><rect x='{x}' y='-90' width='34' height='14' fill='{INK}'/>" for x in (-110, -50, 10, 70)))
DIVER = (f"<ellipse rx='70' ry='20' fill='#2B2B33' stroke='{INK}' stroke-width='5'/><circle cx='80' cy='-4' r='22' fill='#E8D2B0' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='70' y='-18' width='26' height='16' rx='6' fill='#7FE0FF' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M-70 0 L-120 -18 L-118 20 Z' fill='#FFB547' stroke='{INK}' stroke-width='4'/>")
TANK = f"<rect x='-40' y='-50' width='34' height='70' rx='14' fill='#FFB547' stroke='{INK}' stroke-width='4'/>"
DRILL = (f"<rect x='-120' y='-120' width='240' height='240' fill='#5E4030' stroke='{INK}' stroke-width='7'/>"
         f"<rect x='-30' y='-120' width='60' height='240' fill='#2B2017' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='-26' y='20' width='52' height='40' fill='#FFD27A' stroke='{INK}' stroke-width='4'/><path d='M-26 20 L26 20 L0 -110' stroke='#C9A24A' stroke-width='4' fill='none'/>")
TRENCH = (f"<path d='M-280 -200 L-90 -200 L-40 200 L40 200 L90 -200 L280 -200 L280 240 L-280 240 Z' fill='#0E2A3A' stroke='{INK}' stroke-width='7'/>")

def rank(start, bg, objs, cam="push", tr="whip", fx=None):
    return {"start": start, "bg": bg, "camera": cam, "transition": tr, "whip_dir": "left", "fx": fx or [{"type": "bubbles", "n": 24}], "objects": objs}

scenes = [
    {"bg": "underwater", "transition": "none", "fx": [{"type": "bubbles", "n": 30}, {"type": "dust", "n": 30, "speed": 0.2, "color": "#7FE0FF"}],
     "cam_start": {"zoom": 1.4, "cx": 270, "cy": 520}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.6, "ease": "out"}],
     "objects": [{"id": "ev0", "x": 270, "y": 830, "svg": mountain(360, 330, color="#3E5A6A"), "anim": {"bob": 3, "period": 3}}]},
    rank("Number five", "underwater", [{"id": "fd", "x": 260, "y": 560, "svg": DIVER, "anim": {"bob": 8, "drift": [0, 40], "period": 2}}]),
    rank("Number four", "underwater", [{"id": "sd", "x": 260, "y": 560, "svg": DIVER, "anim": {"bob": 8, "drift": [0, 50], "period": 2}},
                                        {"id": "tk", "x": 260, "y": 545, "svg": TANK, "anim": {"bob": 8, "drift": [0, 50], "period": 2}}],
         cam="zoom_in", fx=[{"type": "bubbles", "n": 40, "speed": 1.2}]),
    rank("Number three", "underwater", [{"id": "ship", "x": 260, "y": 760, "svg": SHIP, "anim": {"sway": 2, "period": 3}}],
         cam="pan_left", fx=[{"type": "dust", "n": 40, "speed": 0.15, "color": "#7FE0FF"}, {"type": "bubbles", "n": 10, "speed": 0.5}]),
    rank("Number two", "void", [{"id": "drill", "x": 270, "y": 560, "svg": DRILL, "anim": {"pulse": 0.02, "period": 1}}],
         cam="zoom_in", fx=[{"type": "dust", "n": 40, "color": "#C9A24A"}]),
    {"start": "And number one", "bg": "underwater", "camera": "reveal", "cx": 270, "cy": 700, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "dust", "n": 40, "speed": 0.1, "color": "#7FE0FF"}],
     "objects": [{"id": "tr", "x": 270, "y": 640, "svg": TRENCH}]},
    {"start": "Drop Everest in", "bg": "underwater", "camera": "static", "transition": "cut",
     "fx": [{"type": "bubbles", "n": 20}],
     "objects": [{"id": "tr2", "x": 270, "y": 640, "svg": TRENCH},
                 {"id": "ev", "x": 270, "y": 200, "svg": mountain(150, 300), "front": True,
                  "keys": [{"at": "Drop Everest in", "y": 840, "dur": 1.0, "ease": "in", "sfx": "thud"}]},
                 {"id": "arr", "x": 400, "y": 470, "svg": text("2 KM", 52, "#C8FF4D", 0), "front": True, "opacity": 0,
                  "keys": [{"at": "still be two kilometers", "opacity": 1, "dur": 0.25}]}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Number five", "small": "THE DEEPEST HUMANS HAVE GONE", "text": "DEEPER THAN EVEREST", "color": "#7FE0FF", "size": 54, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 FREE DIVE", "text": "214 M", "color": "#C49A6C"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 SCUBA DIVE", "text": "332 M", "color": "#FFB547"},
    {"type": "marker", "at": "Number three", "until": "Number two", "label": "#3 THE TITANIC", "text": "3,800 M", "color": "#F4F1FF"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 DEEPEST MINE", "text": "4 KM", "color": "#C8FF4D"},
    {"type": "marker", "at": "Almost eleven", "until": "Drop Everest in", "label": "#1 CHALLENGER DEEP", "text": "10.9 KM", "color": "#7FE0FF"},
]

save(E, {"ep": "x09", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "Almost eleven+0.6", "accent": "#7FE0FF", "show_ep": False,
         "highlights": {"swallow Mount Everest": "green", "Almost eleven kilometers": "green", "two kilometers underwater": "green"},
         "music": [{"track": "music/lost-islands.mp3", "at": 0}, {"track": "music/deeper.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "peak would still", "amp": 12, "dur": 0.4}]})
