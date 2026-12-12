import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("The fastest animal on Earth is faster than a Formula One car. "
          "Number five: Usain Bolt, forty-four kilometers an hour. "
          "Number four: a greyhound, seventy-two. "
          "Number three: a racing quarter horse, eighty-eight. "
          "Number two: the cheetah, about one hundred ten. "
          "And number one... the peregrine falcon. Diving, it hits three hundred eighty-nine kilometers an hour. "
          "No car in a Formula One race has ever gone that fast.")

def quad(c, w=170, h=54, neck=40, legs=70, spots=False, mane=False):
    sp = "".join(f"<circle cx='{x}' cy='{y}' r='6' fill='{INK}'/>" for x, y in ((-50, -6), (-20, 8), (10, -10), (40, 6), (-36, 14), (24, 14))) if spots else ""
    mn = f"<path d='M{w//2-10} {-h//2-30} Q{w//2-30} {-h//2-6} {w//2-40} {-h//2+6}' stroke='#5A3A22' stroke-width='12' fill='none' stroke-linecap='round'/>" if mane else ""
    lg = "".join(f"<path d='M{x} {h//3} L{x+dx} {h//3+legs}' stroke='{c}' stroke-width='14' stroke-linecap='round'/><path d='M{x} {h//3} L{x+dx} {h//3+legs}' stroke='{INK}' stroke-width='3' fill='none' opacity='0.4'/>"
                 for x, dx in ((-w//2+20, -40), (-w//2+44, 20), (w//2-44, -24), (w//2-20, 40)))
    return (lg + f"<ellipse rx='{w//2}' ry='{h//2}' fill='{c}' stroke='{INK}' stroke-width='6'/>" + sp
            + f"<path d='M{w//2-20} {-h//4} L{w//2+neck//2} {-h//2-neck}' stroke='{c}' stroke-width='30' stroke-linecap='round'/>"
            + f"<ellipse cx='{w//2+neck//2+16}' cy='{-h//2-neck+4}' rx='30' ry='18' fill='{c}' stroke='{INK}' stroke-width='5'/>"
            + f"<circle cx='{w//2+neck//2+20}' cy='{-h//2-neck}' r='5' fill='{INK}'/>" + mn
            + f"<path d='M{-w//2} {-h//6} Q{-w//2-50} {-h//2-10} {-w//2-70} {-h//6}' stroke='{c}' stroke-width='10' fill='none' stroke-linecap='round'/>")

FALCON = (f"<path d='M0 -110 Q28 -40 18 60 L0 110 L-18 60 Q-28 -40 0 -110 Z' fill='#6E6A86' stroke='{INK}' stroke-width='6'/>"
          f"<path d='M10 -20 L120 40 L18 30 Z' fill='#55516A' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
          f"<path d='M-10 -20 L-120 40 L-18 30 Z' fill='#55516A' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
          f"<path d='M0 110 L-8 128 L8 128 Z' fill='#FFB547' stroke='{INK}' stroke-width='4'/>"
          f"<circle cx='-7' cy='80' r='5' fill='{INK}'/><circle cx='7' cy='80' r='5' fill='{INK}'/>"
          f"<path d='M-14 -100 L-14 -150 M0 -112 L0 -170 M14 -100 L14 -150' stroke='#F4F1FF' stroke-width='5' opacity='0.5'/>")
CAR = (f"<path d='M-170 10 L-150 -24 L-40 -30 L-10 -60 L40 -60 L60 -30 L170 -20 L180 10 Z' fill='#FF4D4D' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
       f"<rect x='-190' y='-40' width='20' height='50' fill='{INK}'/><rect x='170' y='-6' width='40' height='16' fill='{INK}'/>"
       f"<circle cx='-110' cy='14' r='30' fill='{INK}'/><circle cx='-110' cy='14' r='12' fill='#9AA3B5'/>"
       f"<circle cx='120' cy='14' r='30' fill='{INK}'/><circle cx='120' cy='14' r='12' fill='#9AA3B5'/>")

def rank(start, bg, objs, actors=None, cam="push", tr="whip", fx=None, d="left"):
    s = {"start": start, "bg": bg, "camera": cam, "transition": tr, "whip_dir": d,
         "fx": fx or [{"type": "dust", "n": 30, "speed": 1.4}], "objects": objs}
    if actors:
        s["actors"] = actors
    return s

scenes = [
    {"bg": "sky", "transition": "none", "fx": [{"type": "clouds", "speed": 3, "opacity": 0.7}, {"type": "warp", "x": 270, "y": 420, "n": 50, "speed": 1.4}],
     "cam_start": {"zoom": 1.35, "cx": 270, "cy": 620}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
     "objects": [{"id": "f0", "x": 200, "y": 620, "svg": FALCON, "rot": -20, "anim": {"bob": 6, "period": 0.6}},
                 {"id": "c0", "x": 380, "y": 840, "svg": CAR, "scale": 0.6, "anim": {"sway": 1, "period": 0.3}}]},
    rank("Number five", "stadium", [], actors=[{"id": "bolt", "char": "hero", "x": 270, "y": 822, "scale": 1.3, "pose": "run_a", "face": "determined", "cycle": "run"}]),
    rank("Number four", "day_park", [{"id": "dog", "x": 250, "y": 720, "svg": quad("#C9B8A0", 170, 44, 34, 66), "anim": {"bob": 8, "period": 0.3}}], d="right"),
    rank("Number three", "day_park", [{"id": "horse", "x": 240, "y": 680, "svg": quad("#8A5E38", 200, 70, 50, 90, mane=True), "anim": {"bob": 8, "period": 0.35}}], cam="pan_left"),
    rank("Number two", "desert", [{"id": "cheetah", "x": 240, "y": 700, "svg": quad("#E8B84A", 200, 50, 30, 70, spots=True), "anim": {"bob": 7, "period": 0.25}}],
         fx=[{"type": "dust", "n": 50, "speed": 2.0, "color": "#E8B84A"}], d="right"),
    {"start": "And number one", "bg": "sky", "camera": "reveal", "cx": 270, "cy": 620, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "clouds", "speed": 4, "opacity": 0.7}],
     "objects": [{"id": "f1", "x": 270, "y": 600, "svg": FALCON, "anim": {"bob": 4, "period": 0.8}}]},
    {"start": "Diving", "bg": "sky", "camera": "static", "transition": "cut",
     "fx": [{"type": "warp", "x": 270, "y": 900, "n": 90, "speed": 2.4}, {"type": "clouds", "speed": 6, "opacity": 0.6}],
     "objects": [{"id": "f2", "x": 270, "y": 480, "svg": FALCON, "scale": 1.2, "anim": {"sway": 2, "period": 0.2},
                  "keys": [{"at": "three hundred eighty-nine", "y": 680, "dur": 0.6, "ease": "in", "sfx": "whoosh"}]}]},
    {"start": "No car", "bg": "stadium", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 30, "speed": 2.0}],
     "objects": [{"id": "car", "x": 300, "y": 800, "svg": CAR, "scale": 0.9, "anim": {"sway": 1, "period": 0.2}},
                 {"id": "f3", "x": 120, "y": 560, "svg": FALCON, "scale": 0.6, "rot": 70, "keys": [{"at": "ever gone", "x": 470, "dur": 0.6, "ease": "in", "sfx": "swish"}]}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Number five", "small": "THE FASTEST ANIMAL ALIVE", "text": "BEATS AN F1 CAR", "color": "#C8FF4D", "size": 60, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 USAIN BOLT", "text": "44 KM/H", "color": "#FFD27A"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 GREYHOUND", "text": "72 KM/H", "color": "#C9B8A0"},
    {"type": "marker", "at": "Number three", "until": "Number two", "label": "#3 QUARTER HORSE", "text": "88 KM/H", "color": "#FFB547"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 CHEETAH", "text": "110 KM/H", "color": "#E8B84A"},
    {"type": "marker", "at": "three hundred eighty-nine", "until": "No car", "label": "#1 PEREGRINE FALCON", "text": "389 KM/H", "color": "#C8FF4D"},
]

save(E, {"ep": "x15", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "three hundred eighty-nine+0.6", "accent": "#C8FF4D", "show_ep": False,
         "highlights": {"faster than a Formula One car": "green", "peregrine falcon": "green", "three hundred eighty-nine": "amber"},
         "music": [{"track": "music/now-or-never.mp3", "at": 0}, {"track": "music/fate.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "three hundred eighty-nine", "amp": 12, "dur": 0.4}]})
