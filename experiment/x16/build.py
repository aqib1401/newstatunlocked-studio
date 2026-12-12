import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("The coldest place in the universe isn't out in space. It's here on Earth. "
          "Number five: your freezer, minus eighteen degrees. "
          "Number four: Vostok Station in Antarctica, minus eighty-nine. The coldest air ever measured. "
          "Number three: empty space, minus two hundred seventy. "
          "Number two: the Boomerang Nebula, minus two hundred seventy-two. The coldest place found in nature. "
          "And number one... a lab on Earth. Scientists cooled atoms to less than a billionth of a degree above absolute zero.")

FRIDGE = (f"<rect x='-110' y='-170' width='220' height='340' rx='18' fill='#E8E4F4' stroke='{INK}' stroke-width='8'/>"
          f"<path d='M-110 -50 L110 -50' stroke='{INK}' stroke-width='6'/><rect x='70' y='-140' width='14' height='60' rx='6' fill='{INK}'/>"
          f"<rect x='70' y='-20' width='14' height='90' rx='6' fill='{INK}'/>")
HUT = (f"<rect x='-150' y='-80' width='300' height='80' fill='#C4553A' stroke='{INK}' stroke-width='7'/>"
       f"<path d='M-170 -80 L0 -150 L170 -80 Z' fill='#E8E4F4' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
       f"<rect x='-30' y='-60' width='60' height='60' fill='#5A6380' stroke='{INK}' stroke-width='5'/>"
       f"<path d='M110 -150 L110 -240 M110 -240 L150 -228 L110 -216' stroke='{INK}' stroke-width='6' fill='#7FE0FF'/>")
NEBULA = (GLOW(210, "#7FE0FF", 0.08) + f"<path d='M0 0 Q-120 -150 -200 -40 Q-120 60 0 0 Z' fill='#7FB4FF' opacity='0.6' stroke='#C9E8FF' stroke-width='4'/>"
          f"<path d='M0 0 Q120 150 200 40 Q120 -60 0 0 Z' fill='#7FB4FF' opacity='0.6' stroke='#C9E8FF' stroke-width='4'/>"
          + GLOW(40, "#FFF3D6", 0.3) + "<circle r='16' fill='#FFF3D6'/>")
TRAP = (f"<rect x='-150' y='-110' width='300' height='220' rx='20' fill='#2B2B33' stroke='{INK}' stroke-width='8'/>"
        f"<rect x='-110' y='-80' width='220' height='160' rx='14' fill='#0E2A3A' stroke='#7FE0FF' stroke-width='4'/>"
        + "".join(f"<path d='M{-150 + k*60} -110 L{-150 + k*60} -170' stroke='#9AA3B5' stroke-width='10'/>" for k in range(1, 5))
        + GLOW(36, "#7FE0FF", 0.35) + "<circle r='12' fill='#C9F4FF'/>")
THERMO = lambda lvl: (f"<rect x='-22' y='-150' width='44' height='220' rx='22' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
                      f"<circle cy='90' r='40' fill='#4FA3FF' stroke='{INK}' stroke-width='7'/><rect x='-11' y='{70 - lvl}' width='22' height='{lvl}' fill='#4FA3FF'/>")

def rank(start, bg, objs, cam="push", tr="whip", fx=None, d="left"):
    return {"start": start, "bg": bg, "camera": cam, "transition": tr, "whip_dir": d,
            "fx": fx or [{"type": "snow", "n": 40, "speed": 0.4}], "objects": objs}

scenes = [
    {"bg": "lab", "transition": "none", "fx": [{"type": "snow", "n": 30, "speed": 0.3}, {"type": "pulse", "x": 270, "y": 620, "r": 120, "period": 1.0, "color": "#7FE0FF"}],
     "cam_start": {"zoom": 1.35, "cx": 270, "cy": 640}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
     "objects": [{"id": "trap0", "x": 270, "y": 660, "svg": TRAP, "anim": {"pulse": 0.02, "period": 1}}]},
    rank("Number five", "warm_interior", [{"id": "fr", "x": 340, "y": 640, "svg": FRIDGE}],
         fx=[{"type": "dust", "n": 20}]),
    rank("Number four", "snow", [{"id": "hut", "x": 270, "y": 780, "svg": HUT}], cam="pan_right", d="right",
         fx=[{"type": "snow", "n": 80, "speed": 1.6}]),
    rank("Number three", "space", [{"id": "th", "x": 270, "y": 620, "svg": THERMO(200),
                                    "keys": [{"at": "minus two hundred seventy", "svg": THERMO(8), "dur": 0.6}]}], fx=["stars"], cam="zoom_out"),
    rank("Number two", "space", [{"id": "neb", "x": 270, "y": 620, "svg": NEBULA, "anim": {"spin": 4, "pulse": 0.03, "period": 2}}],
         fx=["stars", {"type": "dust", "n": 30, "speed": 0.2, "color": "#7FB4FF"}], d="right", cam="zoom_in"),
    {"start": "And number one", "bg": "lab", "camera": "reveal", "cx": 270, "cy": 660, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 660, "r": 140, "period": 1.2, "color": "#7FE0FF"}, {"type": "snow", "n": 30, "speed": 0.2}],
     "objects": [{"id": "trap", "x": 270, "y": 660, "svg": TRAP}]},
    {"start": "Scientists cooled", "bg": "lab", "camera": "push", "transition": "cut",
     "fx": [{"type": "snow", "n": 40, "speed": 0.2}],
     "actors": [{"id": "hero", "char": "hero", "x": 150, "y": 822, "scale": 1.3, "pose": "point", "face": "shocked"}],
     "objects": [{"id": "trap2", "x": 370, "y": 640, "svg": TRAP, "scale": 0.7}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Number five", "small": "THE COLDEST PLACE IN THE UNIVERSE", "text": "IS ON EARTH", "color": "#7FE0FF", "size": 72, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 YOUR FREEZER", "text": "−18 °C", "color": "#F4F1FF"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 VOSTOK, ANTARCTICA", "text": "−89 °C", "color": "#C9E8FF"},
    {"type": "marker", "at": "Number three", "until": "Number two", "label": "#3 EMPTY SPACE", "text": "−270 °C", "color": "#B48CFF"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 BOOMERANG NEBULA", "text": "−272 °C", "color": "#7FB4FF"},
    {"type": "title", "at": "a lab on Earth", "until": "end:absolute zero", "small": "#1 A LAB ON EARTH", "text": "ABSOLUTE ZERO", "sub": "WITHIN A BILLIONTH OF A DEGREE", "color": "#7FE0FF", "size": 60, "captions": True},
]

save(E, {"ep": "x16", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "a lab on Earth+0.6", "accent": "#7FE0FF", "show_ep": False,
         "highlights": {"here on Earth": "green", "coldest air ever measured": "amber", "coldest place found in nature": "amber", "absolute zero": "green"},
         "music": [{"track": "music/unknown.mp3", "at": 0}, {"track": "music/crossroads.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "a lab on Earth", "amp": 10, "dur": 0.35}]})
