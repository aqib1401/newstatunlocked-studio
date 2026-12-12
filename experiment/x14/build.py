import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("The sunlight on your skin right now is eight minutes old. Nothing in the universe is faster than light. "
          "It reaches the Moon in about one second. The Sun, in eight minutes and twenty seconds. "
          "Neptune, about four hours. The nearest star, four years. "
          "And the Andromeda galaxy you can see on a dark night? Its light left two and a half million years ago, "
          "before our species even existed.")

BEAM = lambda w: f"<rect x='0' y='-10' width='{w}' height='20' rx='10' fill='#FFF3D6' opacity='0.9'/><rect x='0' y='-4' width='{w}' height='8' fill='#FFD27A'/>"
GALAXY = (GLOW(200, "#B48CFF", 0.10) + "".join(f"<ellipse rx='{r}' ry='{r*0.38:.0f}' fill='none' stroke='{c}' stroke-width='7' opacity='0.7' transform='rotate({a})'/>"
                                               for r, c, a in ((190, "#B48CFF", -20), (140, "#7FE0FF", -10), (90, "#FFD27A", 0)))
          + "<circle r='34' fill='#FFF3D6'/>")
NEPTUNE = planet(90, "#4D7CFF", "#2E4FB8")
STAR = GLOW(70, "#FFF3D6", 0.16) + "<circle r='26' fill='#FFF3D6'/>"

HOPS = [0]

def hop(start, bg, target, tr="whip", cam="push"):
    HOPS[0] += 1
    k = str(HOPS[0])
    return {"start": start, "bg": bg, "camera": cam, "transition": tr, "whip_dir": "left", "fx": ["stars"],
            "objects": [{"id": "b" + k, "x": 60, "y": 640, "svg": BEAM(260), "scale": 0.1,
                         "keys": [{"at": start, "scale": 1.0, "dur": 0.5, "ease": "out", "sfx": "swish"}]},
                        dict(target, id="t" + k)]}

scenes = [
    {"bg": "day_park", "transition": "none", "fx": [{"type": "rays", "x": 430, "y": 470, "spin": 6, "opacity": 0.18, "color": "#FFD27A"}],
     "cam_start": {"zoom": 1.3, "cx": 200, "cy": 700}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
     "actors": [{"id": "hero", "char": "hero", "x": 170, "y": 822, "scale": 1.3, "pose": "stand", "face": "happy",
                 "keys": [{"at": "eight minutes old", "face": "shocked", "dur": 0.2}]}],
     "objects": [{"id": "sun0", "x": 430, "y": 500, "svg": sun(70), "anim": {"pulse": 0.04, "period": 1}}]},
    {"start": "Nothing in the universe", "bg": "space", "camera": "static", "transition": "zoom",
     "fx": ["stars", {"type": "warp", "x": 270, "y": 620, "n": 80, "speed": 1.6}], "objects": []},
    hop("It reaches the Moon", "space", {"x": 420, "y": 640, "svg": moon(60)}),
    hop("The Sun, in", "space", {"x": 420, "y": 640, "svg": sun(80)}),
    hop("Neptune", "space", {"x": 420, "y": 640, "svg": NEPTUNE, "scale": 0.8}),
    hop("The nearest star", "space", {"x": 420, "y": 640, "svg": STAR}),
    {"start": "And the Andromeda", "bg": "night_city", "camera": "reveal", "cx": 270, "cy": 760, "zoom": 1.8, "transition": "zoom",
     "fx": ["stars"],
     "actors": [{"id": "hero2", "char": "hero", "x": 160, "y": 830, "scale": 1.2, "pose": "point", "face": "focused"}],
     "objects": [{"id": "gal", "x": 360, "y": 560, "svg": GALAXY, "scale": 0.5, "anim": {"spin": 14}}]},
    {"start": "Its light left", "bg": "space", "camera": "push", "transition": "cut", "fx": ["stars"],
     "objects": [{"id": "gal2", "x": 270, "y": 640, "svg": GALAXY, "scale": 0.9, "anim": {"spin": 14}}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Nothing in the universe", "small": "THE SUNLIGHT ON YOU IS", "text": "8 MINUTES OLD", "color": "#FFD27A", "size": 64, "top": 150},
    {"type": "marker", "at": "It reaches the Moon", "until": "The Sun, in", "label": "LIGHT TO THE MOON", "text": "1.3 SEC", "color": "#E8E4F4"},
    {"type": "marker", "at": "The Sun, in", "until": "Neptune", "label": "LIGHT TO THE SUN", "text": "8 MIN 20 S", "color": "#FFD27A", "size": 66},
    {"type": "marker", "at": "Neptune", "until": "The nearest star", "label": "LIGHT TO NEPTUNE", "text": "4 HOURS", "color": "#4D7CFF"},
    {"type": "marker", "at": "The nearest star", "until": "And the Andromeda", "label": "NEAREST STAR", "text": "4 YEARS", "color": "#F4F1FF"},
    {"type": "title", "at": "two and a half million", "until": "end:even existed", "small": "ANDROMEDA'S LIGHT IS", "text": "2.5 MILLION YEARS OLD", "color": "#B48CFF", "size": 50, "captions": True},
]

save(E, {"ep": "x14", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#FFD27A", "show_ep": False,
         "highlights": {"eight minutes old": "amber", "faster than light": "green", "two and a half million years": "green", "before our species": "amber"},
         "music": [{"track": "music/daybreak.mp3", "at": 0}, {"track": "music/destiny.mp3", "at": "And the Andromeda"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "two and a half million", "amp": 10, "dur": 0.35}]})
