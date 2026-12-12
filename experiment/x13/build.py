import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("If Earth were a basketball, the Moon would be a tennis ball, seven meters away. "
          "That's the whole gap only twenty-four people have ever crossed. "
          "The Sun? A ball twenty-six meters wide, almost three kilometers down the road. "
          "And the nearest star? Seven hundred fifty thousand kilometers away. "
          "That's farther than the real Moon.")

def BALL(r=90):
    return (GLOW(r + 30, "#4DA3FF", 0.10) + f"<circle r='{r}' fill='#3E8EDE' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M{-r*.6:.0f} {-r*.3:.0f} Q{-r*.2:.0f} {-r*.6:.0f} {r*.1:.0f} {-r*.35:.0f} Q{r*.3:.0f} {-r*.1:.0f} {-r*.05:.0f} {r*.1:.0f} Q{-r*.45:.0f} {r*.05:.0f} {-r*.6:.0f} {-r*.3:.0f} Z' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M{r*.25:.0f} {r*.25:.0f} Q{r*.6:.0f} {r*.15:.0f} {r*.55:.0f} {r*.5:.0f} Q{r*.3:.0f} {r*.6:.0f} {r*.25:.0f} {r*.25:.0f} Z' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M{-r} 0 Q0 {r*.28:.0f} {r} 0 M0 {-r} Q{-r*.28:.0f} 0 0 {r}' stroke='{INK}' stroke-width='4' fill='none' opacity='0.55'/>")

GAP = (f"<path d='M-110 0 L110 0' stroke='#C8FF4D' stroke-width='6' stroke-dasharray='14 10'/>"
       f"<path d='M-110 -16 L-110 16 M110 -16 L110 16' stroke='#C8FF4D' stroke-width='6'/>")
STAR = GLOW(70, "#FFF3D6", 0.16) + "<circle r='26' fill='#FFF3D6'/>"

scenes = [
    {"bg": "space", "transition": "none", "fx": ["stars"],
     "cam_start": {"zoom": 1.3, "cx": 200, "cy": 640}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
     "objects": [{"id": "ball", "x": 130, "y": 640, "svg": BALL(80), "anim": {"spin": 10}},
                 {"id": "mn", "x": 440, "y": 640, "svg": moon(24), "opacity": 0,
                  "keys": [{"at": "tennis ball", "opacity": 1, "dur": 0.25, "ease": "back", "sfx": "thud"}]},
                 {"id": "gap", "x": 315, "y": 720, "svg": GAP, "opacity": 0, "keys": [{"at": "seven meters", "opacity": 1, "dur": 0.2}]},
                 {"id": "g7", "x": 315, "y": 790, "svg": text("7 M", 56, "#C8FF4D", 0), "opacity": 0, "keys": [{"at": "seven meters", "opacity": 1, "dur": 0.2}]}]},
    {"start": "That's the whole gap", "bg": "space", "camera": "push", "transition": "whip", "whip_dir": "left", "fx": ["stars"],
     "actors": [{"id": "hero", "char": "hero", "x": 180, "y": 822, "scale": 1.3, "pose": "point", "face": "shocked"}],
     "objects": [{"id": "mn2", "x": 400, "y": 560, "svg": moon(40), "anim": {"bob": 5, "period": 2}}]},
    {"start": "The Sun?", "bg": "city_day", "camera": "zoom_out", "transition": "zoom",
     "fx": [{"type": "rays", "x": 300, "y": 660, "spin": 6, "opacity": 0.16, "color": "#FFD27A"}],
     "actors": [{"id": "hero2", "char": "hero", "x": 90, "y": 830, "scale": 0.8, "pose": "shrug", "face": "shocked"}],
     "objects": [{"id": "sun1", "x": 320, "y": 650, "svg": sun(95), "scale": 0.6,
                  "keys": [{"at": "twenty-six meters", "scale": 2.0, "dur": 0.6, "ease": "back", "sfx": "thud"}]}]},
    {"start": "almost three kilometers", "bg": "day_park", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.5}],
     "objects": [{"id": "ball2", "x": 120, "y": 760, "svg": BALL(40), "anim": {"spin": 8}},
                 {"id": "sun2", "x": 430, "y": 560, "svg": sun(95), "scale": 0.45, "anim": {"pulse": 0.04, "period": 1}}]},
    {"start": "And the nearest star", "bg": "space", "camera": "zoom_out", "transition": "whip", "whip_dir": "right",
     "fx": ["stars", {"type": "warp", "x": 270, "y": 620, "n": 60, "speed": 1.0}],
     "objects": [{"id": "st", "x": 270, "y": 640, "svg": STAR, "anim": {"pulse": 0.08, "period": 0.9}}]},
    {"start": "That's farther", "bg": "earth_orbit", "camera": "push", "transition": "cut", "fx": ["stars"],
     "objects": [{"id": "mn3", "x": 400, "y": 560, "svg": moon(60), "anim": {"bob": 4, "period": 2.4}}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "That's the whole gap", "small": "IF EARTH WERE A BASKETBALL", "text": "MOON: 7 M AWAY", "color": "#C8FF4D", "size": 60, "top": 150},
    {"type": "title", "at": "twenty-four", "until": "The Sun?", "small": "PEOPLE WHO HAVE CROSSED IT", "text": "ONLY 24", "color": "#7FE0FF", "size": 80, "captions": True},
    {"type": "title", "at": "twenty-six meters", "until": "almost three kilometers", "small": "THE SUN", "text": "26 M WIDE", "color": "#FFD27A", "size": 80, "captions": True},
    {"type": "title", "at": "almost three kilometers", "until": "And the nearest star", "small": "THE SUN", "text": "2.8 KM AWAY", "color": "#FFB547", "size": 72, "captions": True},
    {"type": "title", "at": "Seven hundred fifty", "until": "That's farther", "small": "NEAREST STAR", "text": "750,000 KM", "color": "#F4F1FF", "size": 70, "captions": True},
    {"type": "title", "at": "That's farther", "until": "end:real Moon", "small": "THAT'S FARTHER THAN", "text": "THE REAL MOON", "color": "#C8FF4D", "size": 64, "captions": True},
]

save(E, {"ep": "x13", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#C8FF4D", "show_ep": False,
         "highlights": {"seven meters away": "green", "twenty-four people": "amber", "three kilometers": "amber", "farther than the real Moon": "green"},
         "music": [{"track": "music/the-forest-awakes.mp3", "at": 0}, {"track": "music/from-here.mp3", "at": "And the nearest star"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "Seven hundred fifty", "amp": 10, "dur": 0.35}]})
