import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

# Dec 18 daily Short. Numbers (Monid free, Dec 18): three animal rankings each reach ~1.1-1.4K views in the
# first half day, then flatten; none got a comment except the first. Niche check: animal lifespan comparisons
# are the biggest topic found so far (6.6M, 4.0M, 2.7M on 2025-26 uploads). Today: lifespan top 5, same
# 22-25 s ranking shape, and it ends on a direct question to test whether comments move.
SCRIPT = ("This shark can live four hundred years. "
          "Number five: a dog, about twelve years. "
          "Number four: you, about seventy-three. "
          "Number three: a giant tortoise, about one hundred ninety. "
          "Number two: a bowhead whale, over two hundred. "
          "And number one... the Greenland shark. Around four hundred years. "
          "Some swimming today are older than the United States. "
          "Which one would you live as?")

SHARK = (f"<path d='M-230 0 Q-200 -60 -40 -62 Q120 -64 200 -20 L280 -70 L262 0 L284 64 L200 22 Q120 62 -40 60 Q-200 58 -230 0 Z' "
         f"fill='#5C6670' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
         f"<path d='M-20 -60 L30 -120 L60 -62 Z' fill='#4A535C' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
         f"<path d='M-40 40 L0 96 L30 46 Z' fill='#4A535C' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
         f"<path d='M-200 16 Q-170 30 -140 18' stroke='{INK}' stroke-width='5' fill='none' stroke-linecap='round'/>"
         + "".join(f"<path d='M{x} -20 Q{x+6} 0 {x} 20' stroke='{INK}' stroke-width='4' fill='none'/>" for x in (-120, -104, -88))
         + f"<circle cx='-178' cy='-16' r='9' fill='#E8F4FF' stroke='{INK}' stroke-width='3'/><circle cx='-178' cy='-16' r='4' fill='{INK}'/>")
WHALE = (f"<path d='M-200 0 Q-200 -70 -80 -70 L120 -50 Q170 -40 180 -10 L240 -50 L230 10 L250 50 L180 20 Q160 50 100 50 "
         f"L-120 50 Q-200 50 -200 0 Z' fill='#3E4458' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
         f"<path d='M-196 10 Q-150 40 -90 30' stroke='#F4F1FF' stroke-width='10' fill='none' stroke-linecap='round'/>"
         f"<circle cx='-150' cy='-20' r='7' fill='{INK}'/>")
TORTOISE = ("".join(f"<path d='M{x} 30 L{x} 70' stroke='#9C8A5A' stroke-width='28' stroke-linecap='round'/>" for x in (-90, -40, 40, 90))
            + f"<path d='M-150 40 Q-150 -110 0 -110 Q150 -110 150 40 Z' fill='#8A6A3A' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{x-30} {y} L{x} {y-22} L{x+30} {y} L{x} {y+22} Z' fill='#A88450' stroke='{INK}' stroke-width='4'/>"
                      for x, y in ((-70, -10), (0, -50), (70, -10), (0, 20)))
            + f"<rect x='-160' y='30' width='320' height='22' rx='10' fill='#C9A86A' stroke='{INK}' stroke-width='6'/>"
            + f"<path d='M140 10 Q200 -20 230 -10' stroke='#9C8A5A' stroke-width='34' fill='none' stroke-linecap='round'/>"
            + f"<ellipse cx='240' cy='-12' rx='36' ry='26' fill='#9C8A5A' stroke='{INK}' stroke-width='6'/>"
            + f"<circle cx='250' cy='-20' r='5' fill='{INK}'/>")

def quad(c, w=170, h=54, neck=40, legs=70, ears=False, tail=True):
    lg = "".join(f"<path d='M{x} {h//3} L{x+dx} {h//3+legs}' stroke='{c}' stroke-width='22' stroke-linecap='round'/>"
                 for x, dx in ((-w//2+24, -6), (-w//2+56, 6), (w//2-56, -6), (w//2-24, 6)))
    hx, hy = w//2 + neck//2 + 10, -h//2 - neck//3
    tl = f"<path d='M{-w//2} {-h//4} Q{-w//2-40} {-h} {-w//2-30} {-h-20}' stroke='{c}' stroke-width='14' fill='none' stroke-linecap='round'/>" if tail else ""
    er = f"<path d='M{hx-30} {hy-20} L{hx-44} {hy+26} L{hx-14} {hy+4} Z' fill='#7A4E2A' stroke='{INK}' stroke-width='5'/>" if ears else ""
    return (tl + lg + f"<ellipse rx='{w//2}' ry='{h//2}' fill='{c}' stroke='{INK}' stroke-width='7'/>"
            + f"<ellipse cx='{hx}' cy='{hy}' rx='40' ry='34' fill='{c}' stroke='{INK}' stroke-width='6'/>" + er
            + f"<ellipse cx='{hx+30}' cy='{hy+10}' rx='20' ry='14' fill='{c}' stroke='{INK}' stroke-width='5'/>"
            + f"<circle cx='{hx+4}' cy='{hy-8}' r='6' fill='{INK}'/><circle cx='{hx+48}' cy='{hy+6}' r='6' fill='{INK}'/>")

DOG = quad("#D9A066", 170, 60, 36, 64, ears=True)

def rank(start, bg, objs, actors=None, cam="push", tr="whip", fx=None, d="left"):
    s = {"start": start, "bg": bg, "camera": cam, "transition": tr, "whip_dir": d,
         "fx": fx or [{"type": "dust", "n": 30, "speed": 1.0}], "objects": objs}
    if actors:
        s["actors"] = actors
    return s

POP = lambda at: [{"at": at, "scale": 1.12, "dur": 0.12, "sfx": "swish"}]
ICE = [{"type": "bubbles", "n": 20, "speed": 0.5}, {"type": "dust", "n": 40, "speed": 0.2, "color": "#E8F4FF"}]

scenes = [
    {"bg": "underwater", "transition": "none", "fx": ICE + [{"type": "rays", "x": 270, "y": 200, "spin": 2, "opacity": 0.12}],
     "cam_start": {"zoom": 1.35, "cx": 250, "cy": 620}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
     "objects": [{"id": "s0", "x": 290, "y": 640, "svg": SHARK, "scale": 0.85, "anim": {"bob": 8, "sway": 2, "period": 3, "drift": [-10, 0]}}]},
    rank("Number five", "day_park", [{"id": "dog", "x": 230, "y": 700, "svg": DOG, "anim": {"bob": 6, "period": 0.6}, "keys": POP("twelve years")}],
         fx=[{"type": "clouds", "speed": 1, "opacity": 0.6}]),
    rank("Number four", "dusk", [], actors=[{"id": "hero", "char": "hero", "x": 270, "y": 815, "scale": 1.3, "pose": "hold", "face": "determined",
                                            "keys": [{"at": "seventy-three", "face": "worried", "dur": 0.2}]}],
         fx=[{"type": "dust", "n": 30, "speed": 0.6, "color": "#FFB547"}], d="right"),
    rank("Number three", "desert", [{"id": "tort", "x": 230, "y": 700, "svg": TORTOISE, "anim": {"bob": 3, "period": 2.0}, "keys": POP("one hundred ninety")}],
         cam="pan_left", fx=[{"type": "dust", "n": 40, "speed": 0.8, "color": "#E8B84A"}]),
    rank("Number two", "snow", [{"id": "whale", "x": 290, "y": 640, "svg": WHALE, "anim": {"bob": 10, "period": 3, "drift": [-12, 0]}, "keys": POP("over two hundred")}],
         fx=[{"type": "snow", "n": 50, "speed": 0.6}], d="right"),
    {"start": "And number one", "bg": "void", "camera": "static", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.18, "color": "#7FE0FF"}],
     "objects": [{"id": "s1", "x": 290, "y": 600, "svg": SHARK, "scale": 0.9, "anim": {"bob": 6, "period": 1.6}}]},
    {"start": "Around four hundred", "bg": "underwater", "camera": "reveal", "cx": 180, "cy": 600, "zoom": 1.8, "transition": "cut",
     "fx": ICE + [{"type": "pulse", "x": 160, "y": 620, "r": 90, "period": 0.6, "color": "#7FE0FF"}],
     "objects": [{"id": "s2", "x": 290, "y": 640, "svg": SHARK, "anim": {"bob": 8, "period": 3, "drift": [-12, 0]},
                  "keys": [{"at": "four hundred years", "scale": 1.08, "dur": 0.15, "sfx": "whoosh"}]}]},
    {"start": "Some swimming today", "bg": "underwater", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": ICE, "objects": [{"id": "s3", "x": 290, "y": 640, "svg": SHARK, "scale": 0.85, "anim": {"bob": 8, "sway": 2, "period": 3, "drift": [-10, 0]}}]},
    {"start": "Which one", "bg": "day_park", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.6}],
     "actors": [{"id": "h4", "char": "hero", "x": 270, "y": 815, "scale": 1.3, "pose": "hold", "face": "focused"}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Number five", "small": "THIS SHARK CAN LIVE", "text": "400 YEARS", "color": "#7FE0FF", "size": 72, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 DOG", "text": "12 YEARS", "color": "#D9A066"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 YOU", "text": "73 YEARS", "color": "#FFD27A"},
    {"type": "marker", "at": "Number three", "until": "Number two", "label": "#3 GIANT TORTOISE", "text": "190 YEARS", "color": "#C9A86A"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 BOWHEAD WHALE", "text": "200+ YEARS", "color": "#B8B0D8"},
    {"type": "marker", "at": "Around four hundred", "until": "Which one", "label": "#1 GREENLAND SHARK", "text": "~400 YEARS", "color": "#7FE0FF", "size": 76},
    {"type": "title", "at": "Which one", "until": 99, "small": "COMMENT BELOW", "text": "WHICH ONE?", "color": "#C8FF4D", "size": 72, "top": 150},
]

save(E, {"ep": "x20", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "Around four hundred+0.6", "accent": "#7FE0FF", "show_ep": False,
         "highlights": {"four hundred years": "green", "Greenland shark": "green", "older than the United States": "amber"},
         "music": [{"track": "music/lost-islands.mp3", "at": 0}, {"track": "music/fate.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "four hundred years", "amp": 10, "dur": 0.4}]})
