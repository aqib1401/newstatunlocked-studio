import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

# Dec 17 daily Short. Niche check (Monid free search, Dec 17): bite-force rankings are among the
# strongest recent animal-ranking topics (several 1.3-1.4M view uploads in 2025-26).
SCRIPT = ("A crocodile bites twenty-three times harder than you. "
          "Number five: you, about one hundred sixty pounds per square inch. "
          "Number four: a lion, six hundred fifty. "
          "Number three: a grizzly bear, eleven hundred sixty. "
          "Number two: a hippo, eighteen hundred twenty. "
          "And number one... the saltwater crocodile. Three thousand seven hundred. "
          "The strongest bite ever measured in a living animal.")

TEETH = lambda x0, x1, y, d: "".join(f"<path d='M{x} {y} L{x+8} {y+d} L{x+16} {y} Z' fill='#F4F1FF' stroke='{INK}' stroke-width='2'/>" for x in range(x0, x1, 18))
CROC = (f"<path d='M-230 10 Q-260 0 -300 20 Q-260 30 -230 24 Z' fill='#4F7A3A' stroke='{INK}' stroke-width='6'/>"
        f"<ellipse cx='-90' cy='10' rx='150' ry='44' fill='#5E8C45' stroke='{INK}' stroke-width='7'/>"
        + "".join(f"<path d='M{x} -30 L{x+10} -48 L{x+20} -30 Z' fill='#4F7A3A' stroke='{INK}' stroke-width='3'/>" for x in range(-200, 20, 30))
        + f"<path d='M40 -20 L230 -40 L240 -24 L50 6 Z' fill='#6E9C52' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
        + f"<path d='M40 20 L230 50 L236 34 L50 6 Z' fill='#5E8C45' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
        + TEETH(70, 220, -16, 14) + TEETH(70, 220, 30, -14)
        + f"<circle cx='60' cy='-34' r='16' fill='#FFD27A' stroke='{INK}' stroke-width='4'/><rect x='57' y='-46' width='6' height='24' rx='3' fill='{INK}'/>"
        + "".join(f"<path d='M{x} 48 L{x-10} 80' stroke='#4F7A3A' stroke-width='16' stroke-linecap='round'/>" for x in (-170, -110, -40, 0)))

def quad(c, w=170, h=54, neck=40, legs=70, mane=None, ears=False):
    lg = "".join(f"<path d='M{x} {h//3} L{x+dx} {h//3+legs}' stroke='{c}' stroke-width='22' stroke-linecap='round'/>"
                 for x, dx in ((-w//2+24, -6), (-w//2+56, 6), (w//2-56, -6), (w//2-24, 6)))
    hx, hy = w//2 + neck//2 + 10, -h//2 - neck//3
    mn = f"<circle cx='{hx}' cy='{hy}' r='{56}' fill='{mane}' stroke='{INK}' stroke-width='6'/>" if mane else ""
    er = (f"<circle cx='{hx-20}' cy='{hy-34}' r='14' fill='{c}' stroke='{INK}' stroke-width='5'/>"
          f"<circle cx='{hx+18}' cy='{hy-34}' r='14' fill='{c}' stroke='{INK}' stroke-width='5'/>") if ears else ""
    return (lg + f"<ellipse rx='{w//2}' ry='{h//2}' fill='{c}' stroke='{INK}' stroke-width='7'/>" + mn + er
            + f"<ellipse cx='{hx}' cy='{hy}' rx='40' ry='34' fill='{c}' stroke='{INK}' stroke-width='6'/>"
            + f"<ellipse cx='{hx+30}' cy='{hy+10}' rx='20' ry='14' fill='{c}' stroke='{INK}' stroke-width='5'/>"
            + f"<circle cx='{hx+4}' cy='{hy-8}' r='6' fill='{INK}'/><circle cx='{hx+44}' cy='{hy+6}' r='4' fill='{INK}'/>")

LION = quad("#E8B84A", 200, 70, 40, 70, mane="#A8642A")
BEAR = quad("#7A5232", 230, 100, 30, 60, ears=True)
HIPPO = quad("#8E87A8", 260, 110, 20, 44, ears=True)

def rank(start, bg, objs, actors=None, cam="push", tr="whip", fx=None, d="left"):
    s = {"start": start, "bg": bg, "camera": cam, "transition": tr, "whip_dir": d,
         "fx": fx or [{"type": "dust", "n": 30, "speed": 1.0}], "objects": objs}
    if actors:
        s["actors"] = actors
    return s

CHOMP = lambda at: [{"at": at, "scale": 1.12, "dur": 0.12, "sfx": "swish"}]

scenes = [
    {"bg": "dusk", "transition": "none", "fx": [{"type": "dust", "n": 30, "speed": 0.6, "color": "#FFB547"}],
     "cam_start": {"zoom": 1.35, "cx": 300, "cy": 640}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
     "objects": [{"id": "c0", "x": 300, "y": 660, "svg": CROC, "scale": 0.8, "anim": {"bob": 4, "period": 1.2}}],
     "actors": [{"id": "h0", "char": "hero", "x": 110, "y": 815, "scale": 1.0, "pose": "hold", "face": "worried"}]},
    rank("Number five", "day_park", [], actors=[{"id": "hero", "char": "hero", "x": 270, "y": 815, "scale": 1.3, "pose": "hold", "face": "determined",
                                                 "keys": [{"at": "pounds per square inch", "face": "focused", "dur": 0.2}]}],
         fx=[{"type": "clouds", "speed": 1, "opacity": 0.6}]),
    rank("Number four", "desert", [{"id": "lion", "x": 230, "y": 690, "svg": LION, "anim": {"bob": 5, "period": 0.8}, "keys": CHOMP("six hundred fifty")}],
         fx=[{"type": "dust", "n": 40, "speed": 1.2, "color": "#E8B84A"}], d="right"),
    rank("Number three", "forest", [{"id": "bear", "x": 230, "y": 700, "svg": BEAR, "anim": {"bob": 5, "period": 1.0}, "keys": CHOMP("eleven hundred sixty")}],
         cam="pan_left", fx=[{"type": "rain", "n": 30, "speed": 0.8}]),
    rank("Number two", "underwater", [{"id": "hippo", "x": 230, "y": 680, "svg": HIPPO, "anim": {"bob": 8, "period": 2.0}, "keys": CHOMP("eighteen hundred twenty")}],
         fx=[{"type": "bubbles", "n": 30}], d="right"),
    {"start": "And number one", "bg": "void", "camera": "static", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.18, "color": "#C8FF4D"}],
     "objects": [{"id": "c1", "x": 300, "y": 600, "svg": CROC, "scale": 0.9, "anim": {"bob": 6, "period": 1.0}}]},
    {"start": "Three thousand", "bg": "dusk", "camera": "reveal", "cx": 400, "cy": 600, "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "pulse", "x": 420, "y": 620, "r": 90, "period": 0.6, "color": "#C8FF4D"}],
     "objects": [{"id": "c2", "x": 270, "y": 640, "svg": CROC, "anim": {"bob": 4, "period": 1.0},
                  "keys": [{"at": "seven hundred", "scale": 1.1, "dur": 0.15, "sfx": "whoosh"}]}]},
    {"start": "The strongest bite", "bg": "dusk", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 30, "speed": 0.6, "color": "#FFB547"}],
     "objects": [{"id": "c3", "x": 300, "y": 660, "svg": CROC, "scale": 0.8, "anim": {"bob": 4, "period": 1.2}}],
     "actors": [{"id": "h3", "char": "hero", "x": 110, "y": 815, "scale": 1.0, "pose": "hold", "face": "worried"}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Number five", "small": "A CROCODILE BITES", "text": "23x HARDER THAN YOU", "color": "#C8FF4D", "size": 56, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 YOU", "text": "160 PSI", "color": "#FFD27A"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 LION", "text": "650 PSI", "color": "#E8B84A"},
    {"type": "marker", "at": "Number three", "until": "Number two", "label": "#3 GRIZZLY BEAR", "text": "1,160 PSI", "color": "#C49A6C"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 HIPPO", "text": "1,820 PSI", "color": "#B8B0D8"},
    {"type": "marker", "at": "Three thousand", "until": "The strongest bite", "label": "#1 SALTWATER CROCODILE", "text": "3,700 PSI", "color": "#C8FF4D", "size": 76},
]

save(E, {"ep": "x19", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "Three thousand+0.6", "accent": "#C8FF4D", "show_ep": False,
         "highlights": {"twenty-three times harder": "green", "saltwater crocodile": "green", "Three thousand seven hundred": "amber"},
         "music": [{"track": "music/now-or-never.mp3", "at": 0}, {"track": "music/fate.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "seven hundred", "amp": 12, "dur": 0.4}]})
