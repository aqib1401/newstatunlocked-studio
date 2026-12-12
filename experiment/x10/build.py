import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("There's a mountain two and a half times taller than Mount Everest. "
          "Number five: the Statue of Liberty, ninety-three meters. "
          "Number four: the Eiffel Tower, three hundred thirty meters. "
          "Number three: the Burj Khalifa, eight hundred twenty-eight meters. "
          "Number two: Mount Everest, almost nine kilometers. "
          "And number one... Olympus Mons, on Mars. Twenty-two kilometers high. "
          "It's so wide that if you stood on top, the edge would be hidden past the horizon.")

OLY = (f"<path d='M-300 0 Q-180 -150 -60 -190 L60 -190 Q180 -150 300 0 Z' fill='#C4553A' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
       f"<ellipse cy='-190' rx='60' ry='12' fill='#8A3424' stroke='{INK}' stroke-width='5'/>")

def rank(start, bg, objs, cam="push", tr="whip", fx=None):
    return {"start": start, "bg": bg, "camera": cam, "transition": tr, "whip_dir": "left", "fx": fx or [{"type": "clouds", "speed": 1, "opacity": 0.5}], "objects": objs}

scenes = [
    {"bg": "mars", "transition": "none", "fx": [{"type": "dust", "n": 40, "color": "#FFB547"}],
     "cam_start": {"zoom": 1.4, "cx": 270, "cy": 640}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.6, "ease": "out"}],
     "objects": [{"id": "oly0", "x": 270, "y": 830, "svg": OLY, "scale": 1.0},
                 {"id": "ev0", "x": 420, "y": 830, "svg": mountain(110, 80), "front": True}]},
    rank("Number five", "city_day", [{"id": "lib", "x": 260, "y": 818, "svg": statue(200), "anim": {"sway": 1, "period": 2}}]),
    rank("Number four", "dusk", [{"id": "eif", "x": 260, "y": 825, "svg": tower(420)}], cam="pan_right"),
    rank("Number three", "night_city", [{"id": "burj", "x": 260, "y": 815, "svg": needle(560)}], cam="zoom_out", fx=[{"type": "dust", "n": 20}]),
    rank("Number two", "snow", [{"id": "ev", "x": 270, "y": 815, "svg": mountain(440, 460)}], cam="push", fx=[{"type": "snow", "n": 50, "speed": 0.6}]),
    {"start": "And number one", "bg": "mars", "camera": "reveal", "cx": 270, "cy": 720, "zoom": 2.2, "transition": "zoom",
     "fx": [{"type": "dust", "n": 40, "color": "#FFB547"}],
     "objects": [{"id": "oly", "x": 270, "y": 830, "svg": OLY, "scale": 1.0},
                 {"id": "ev2", "x": 420, "y": 830, "svg": mountain(110, 80), "front": True, "opacity": 0,
                  "keys": [{"at": "Twenty-two kilometers", "opacity": 1, "dur": 0.3, "sfx": "thud"}]}]},
    {"start": "It's so wide", "bg": "mars", "camera": "closeup", "focus": "hero", "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "dust", "n": 30, "color": "#FFB547"}],
     "actors": [{"id": "hero", "char": "hero", "x": 200, "y": 822, "scale": 1.3, "pose": "point", "face": "focused",
                 "keys": [{"at": "hidden past the horizon", "pose": "shrug", "face": "shocked", "dur": 0.2}]}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Number five", "small": "TALLER THAN EVEREST", "text": "2.5×", "color": "#FF8A3D", "size": 110, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 STATUE OF LIBERTY", "text": "93 M", "color": "#6FB7A0"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 EIFFEL TOWER", "text": "330 M", "color": "#FFB547"},
    {"type": "marker", "at": "Number three", "until": "Number two", "label": "#3 BURJ KHALIFA", "text": "828 M", "color": "#7FE0FF"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 MOUNT EVEREST", "text": "8.8 KM", "color": "#F4F1FF"},
    {"type": "marker", "at": "Twenty-two kilometers", "until": "It's so wide", "label": "#1 OLYMPUS MONS, MARS", "text": "22 KM", "color": "#FF8A3D"},
]

save(E, {"ep": "x10", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "Twenty-two kilometers+0.6", "accent": "#FF8A3D", "show_ep": False,
         "highlights": {"two and a half times taller": "green", "Olympus Mons": "amber", "Twenty-two kilometers high": "green", "past the horizon": "green"},
         "music": [{"track": "music/the-forest-awakes.mp3", "at": 0}, {"track": "music/fate.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "Twenty-two kilometers", "amp": 12, "dur": 0.4}]})
