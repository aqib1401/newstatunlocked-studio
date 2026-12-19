import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

# Dec 19 daily Short. Numbers (Monid free, Dec 19): the shark lifespan Short (question ending) reached 1,277 views,
# 20 likes and 2 comments in ~11.5 h, ahead of crocodile (1,080 at 12 h, 0 comments) and the falcon (0 comments).
# The question ending is the first ranking to draw comments, so keep it. Niche check: sea-creature size
# comparisons are the biggest topic found yet (53M, 18M, 16M). Today: ocean giants by length vs you, same
# 22-25 s ranking shape, question ending.
SCRIPT = ("A blue whale is as long as seventeen of you. "
          "Number five: you, about one point seven meters. "
          "Number four: a great white shark, up to six meters. "
          "Number three: an orca, about nine. "
          "Number two: a whale shark, the biggest fish, up to eighteen. "
          "And number one... the blue whale. Up to thirty meters. "
          "The biggest animal that has ever lived. "
          "Which one would you swim next to?")

def fishbody(fill, fin):
    return (f"<path d='M-230 0 Q-200 -60 -40 -62 Q120 -64 200 -20 L280 -70 L262 0 L284 64 L200 22 Q120 62 -40 60 Q-200 58 -230 0 Z' "
            f"fill='{fill}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M-20 -60 L30 -120 L60 -62 Z' fill='{fin}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-40 40 L0 96 L30 46 Z' fill='{fin}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")

EYE = f"<circle cx='-178' cy='-16' r='9' fill='#E8F4FF' stroke='{INK}' stroke-width='3'/><circle cx='-178' cy='-16' r='4' fill='{INK}'/>"
GILLS = "".join(f"<path d='M{x} -20 Q{x+6} 0 {x} 20' stroke='{INK}' stroke-width='4' fill='none'/>" for x in (-120, -104, -88))
WHITE_SHARK = (fishbody("#7D8A96", "#66727D")
               + f"<path d='M-226 6 Q-100 50 120 30 Q160 24 200 20 Q120 62 -40 60 Q-200 58 -226 6 Z' fill='#F2F2F2'/>"
               + f"<path d='M-200 18 L-188 28 L-176 18 L-164 28 L-152 18' stroke='{INK}' stroke-width='4' fill='#FFFFFF'/>"
               + GILLS + EYE)
WHALE_SHARK = (fishbody("#3F5D7A", "#33506B")
               + "".join(f"<circle cx='{x}' cy='{y}' r='7' fill='#EAF3FF'/>"
                         for x in range(-160, 200, 40) for y in (-34, -6, 22) if not (x < -150 and y > 0))
               + f"<path d='M-228 4 Q-200 12 -170 6' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>"
               + GILLS + EYE)

def whale(fill, belly):
    return (f"<path d='M-200 0 Q-200 -70 -80 -70 L120 -50 Q170 -40 180 -10 L240 -50 L230 10 L250 50 L180 20 Q160 50 100 50 "
            f"L-120 50 Q-200 50 -200 0 Z' fill='{fill}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M-196 12 Q-120 52 40 46 L-120 50 Q-196 48 -196 12 Z' fill='{belly}'/>")

ORCA = (whale("#1C1F26", "#F4F4F4")
        + f"<ellipse cx='-120' cy='-30' rx='30' ry='14' fill='#F4F4F4' stroke='{INK}' stroke-width='3'/>"
        + f"<path d='M-10 -66 L10 -150 L50 -60 Z' fill='#1C1F26' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        + f"<circle cx='-150' cy='-14' r='6' fill='{INK}'/>")
BLUE = (whale("#4F78A8", "#8FB3D9")
        + "".join(f"<path d='M{x} 28 L{x+60} 34' stroke='{INK}' stroke-width='3' opacity='0.5'/>" for x in (-180, -160, -140))
        + f"<path d='M60 -52 L76 -70 L96 -50 Z' fill='#4F78A8' stroke='{INK}' stroke-width='5'/>"
        + f"<circle cx='-150' cy='-20' r='7' fill='{INK}'/>")

def rank(start, bg, objs, actors=None, cam="push", tr="whip", fx=None, d="left"):
    s = {"start": start, "bg": bg, "camera": cam, "transition": tr, "whip_dir": d,
         "fx": fx or [{"type": "dust", "n": 30, "speed": 1.0}], "objects": objs}
    if actors:
        s["actors"] = actors
    return s

POP = lambda at: [{"at": at, "scale": 1.12, "dur": 0.12, "sfx": "swish"}]
SEA = [{"type": "bubbles", "n": 24, "speed": 0.6}, {"type": "rays", "x": 270, "y": 120, "spin": 2, "opacity": 0.12}]

scenes = [
    {"bg": "underwater", "transition": "none", "fx": SEA,
     "cam_start": {"zoom": 1.35, "cx": 250, "cy": 620}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
     "objects": [{"id": "b0", "x": 290, "y": 640, "svg": BLUE, "scale": 0.95, "anim": {"bob": 8, "sway": 2, "period": 3, "drift": [-10, 0]}}]},
    rank("Number five", "dusk", [], actors=[{"id": "hero", "char": "hero", "x": 270, "y": 815, "scale": 1.3, "pose": "hold", "face": "determined",
                                             "keys": [{"at": "one point seven", "face": "worried", "dur": 0.2}]}],
         fx=[{"type": "dust", "n": 30, "speed": 0.6, "color": "#FFB547"}]),
    rank("Number four", "underwater", [{"id": "gw", "x": 290, "y": 640, "svg": WHITE_SHARK, "scale": 0.85, "anim": {"bob": 8, "period": 2.4, "drift": [-12, 0]},
                                        "keys": POP("six meters")}], fx=SEA, d="right"),
    rank("Number three", "snow", [{"id": "orca", "x": 290, "y": 640, "svg": ORCA, "anim": {"bob": 10, "period": 2.6, "drift": [-12, 0]}, "keys": POP("about nine")}],
         cam="pan_left", fx=[{"type": "snow", "n": 40, "speed": 0.6}]),
    rank("Number two", "underwater", [{"id": "ws", "x": 290, "y": 640, "svg": WHALE_SHARK, "anim": {"bob": 8, "period": 3, "drift": [-12, 0]}, "keys": POP("up to eighteen")}],
         fx=SEA, d="right"),
    {"start": "And number one", "bg": "void", "camera": "static", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.18, "color": "#7FB8FF"}],
     "objects": [{"id": "b1", "x": 290, "y": 600, "svg": BLUE, "scale": 0.9, "anim": {"bob": 6, "period": 1.6}}]},
    {"start": "Up to thirty", "bg": "underwater", "camera": "reveal", "cx": 180, "cy": 600, "zoom": 1.8, "transition": "cut",
     "fx": SEA + [{"type": "pulse", "x": 160, "y": 620, "r": 90, "period": 0.6, "color": "#7FB8FF"}],
     "objects": [{"id": "b2", "x": 290, "y": 640, "svg": BLUE, "scale": 1.1, "anim": {"bob": 8, "period": 3, "drift": [-12, 0]},
                  "keys": [{"at": "thirty meters", "scale": 1.18, "dur": 0.15, "sfx": "whoosh"}]}]},
    {"start": "The biggest animal", "bg": "underwater", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": SEA, "objects": [{"id": "b3", "x": 290, "y": 640, "svg": BLUE, "scale": 1.0, "anim": {"bob": 8, "sway": 2, "period": 3, "drift": [-10, 0]}}]},
    {"start": "Which one", "bg": "day_park", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.6}],
     "actors": [{"id": "h4", "char": "hero", "x": 270, "y": 815, "scale": 1.3, "pose": "hold", "face": "focused"}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Number five", "small": "A BLUE WHALE IS AS LONG AS", "text": "17 OF YOU", "color": "#7FB8FF", "size": 72, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 YOU", "text": "1.7 M", "color": "#FFD27A"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 GREAT WHITE SHARK", "text": "UP TO 6 M", "color": "#C9D3DC"},
    {"type": "marker", "at": "Number three", "until": "Number two", "label": "#3 ORCA", "text": "~9 M", "color": "#F4F4F4"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 WHALE SHARK", "text": "UP TO 18 M", "color": "#9FC4E8"},
    {"type": "marker", "at": "Up to thirty", "until": "Which one", "label": "#1 BLUE WHALE", "text": "UP TO 30 M", "color": "#7FB8FF", "size": 76},
    {"type": "title", "at": "Which one", "until": 99, "small": "COMMENT BELOW", "text": "WHICH ONE?", "color": "#C8FF4D", "size": 72, "top": 150},
]

save(E, {"ep": "x21", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "Up to thirty+0.6", "accent": "#7FB8FF", "show_ep": False,
         "highlights": {"seventeen of you": "green", "blue whale": "green", "ever lived": "amber"},
         "music": [{"track": "music/lost-islands.mp3", "at": 0}, {"track": "music/fate.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "thirty meters", "amp": 10, "dur": 0.4}]})
