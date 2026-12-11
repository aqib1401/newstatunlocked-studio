import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("Something on Earth got over three hundred thousand times hotter than the center of the Sun. "
          "Number five: lava, about twelve hundred degrees. Number four: the surface of the Sun, fifty-five hundred. "
          "Number three: a lightning bolt, around thirty thousand. That's five times hotter than the Sun's surface. "
          "Number two: the Sun's core, fifteen million degrees. And number one... five and a half trillion degrees. "
          "Scientists made it by smashing atoms together near Geneva... and it lasted less than a blink.")

PLASMA = (GLOW(190, "#FF6BD6", 0.12) + GLOW(120, "#FFF3A8", 0.2) + f"<circle r='70' fill='#FFF3A8' stroke='#FFFFFF' stroke-width='6'/>"
          + "".join(f"<path d='M0 0 L{140*__import__('math').cos(a/57.3):.0f} {140*__import__('math').sin(a/57.3):.0f}' stroke='#FF6BD6' stroke-width='5' opacity='.6'/>" for a in range(0, 360, 30)))
VOLCANO = (f"<path d='M-260 200 L-70 -60 L70 -60 L260 200 Z' fill='#5E4030' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
           f"<path d='M-70 -60 Q0 -90 70 -60 L40 20 Q20 60 30 120 L-10 120 Q0 60 -20 20 Z' fill='#FF6B3D' stroke='{INK}' stroke-width='6'/>"
           f"<ellipse cy='-62' rx='70' ry='14' fill='#FFB547'/>")
CORE = "".join(f"<circle r='{r}' fill='{c}' stroke='{INK}' stroke-width='5'/>" for r, c in [(200, "#FFB547"), (150, "#FF8A3D"), (100, "#FF6B3D"), (55, "#FFF3A8")])
RING = (f"<circle r='190' fill='none' stroke='#9AA3B5' stroke-width='26'/><circle r='190' fill='none' stroke='{INK}' stroke-width='4' stroke-dasharray='14 18'/>"
        + "".join(f"<rect x='-18' y='-206' width='36' height='32' rx='6' fill='#4FA3FF' stroke='{INK}' stroke-width='4' transform='rotate({a})'/>" for a in range(0, 360, 45)))
DOT = lambda c: GLOW(26, c, 0.3) + f"<circle r='14' fill='{c}' stroke='#FFFFFF' stroke-width='3'/>"
EYE = (f"<ellipse rx='150' ry='80' fill='#F4F1FF' stroke='{INK}' stroke-width='9'/><circle r='54' fill='#4FA3FF' stroke='{INK}' stroke-width='6'/>"
       f"<circle r='24' fill='{INK}'/><circle cx='18' cy='-18' r='9' fill='#FFFFFF'/>")
LID = f"<path d='M-160 0 Q0 -110 160 0 Z' fill='#E8C4A0' stroke='{INK}' stroke-width='8'/>"

def plasma(start=None):
    k = "2" if start else ""
    s = {"bg": "void", "transition": "none" if not start else "flash",
         "fx": [{"type": "rays", "x": 270, "y": 580, "spin": 14, "opacity": 0.2, "color": "#FF6BD6"}, {"type": "embers", "n": 40, "color": "#FF6BD6"}],
         "cam_start": {"zoom": 1.35, "cx": 270, "cy": 580}, "cam": [{"at": start or 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
         "objects": [{"id": "pl" + k, "x": 270, "y": 580, "svg": PLASMA, "anim": {"spin": 40, "pulse": 0.08, "period": 0.5, "flicker": 0.15}}]}
    if start:
        s["start"] = start
    return s

scenes = [
    plasma(),
    {"start": "Number five", "bg": "dusk", "camera": "tilt_up", "from_y": 700, "to_y": 560, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "embers", "n": 50, "speed": 1.2}],
     "objects": [{"id": "volc", "x": 270, "y": 640, "svg": VOLCANO, "anim": {"sway": 0.5, "period": 0.4}}]},
    {"start": "Number four", "bg": "space", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "whip", "whip_dir": "right",
     "fx": ["stars", {"type": "rays", "x": 270, "y": 560, "spin": 5, "opacity": 0.16, "color": "#FFD27A"}],
     "objects": [{"id": "sun", "x": 270, "y": 580, "svg": sun(140), "anim": {"pulse": 0.04, "spin": 6, "period": 2}}]},
    {"start": "Number three", "bg": "night_city", "camera": "drift", "transition": "flash",
     "fx": [{"type": "rain", "n": 80, "speed": 1.4}, {"type": "clouds", "speed": 1.4, "opacity": 0.5}],
     "objects": [{"id": "bolt", "x": 280, "y": 500, "svg": bolt(0.9), "anim": {"flicker": 0.4, "sway": 1.5, "period": 0.3}}]},
    {"start": "That's five times hotter", "bg": "space", "camera": "pan_left", "transition": "cut",
     "fx": ["stars"],
     "objects": [{"id": "sun2", "x": 380, "y": 600, "svg": sun(90), "anim": {"pulse": 0.04, "period": 2}},
                 {"id": "bolt2", "x": 160, "y": 560, "svg": bolt(0.55), "anim": {"flicker": 0.4, "period": 0.3}},
                 {"id": "x5", "x": 270, "y": 760, "svg": text("×5", 90, "#FFF3A8", 0), "front": True, "opacity": 0,
                  "keys": [{"at": "five times", "opacity": 1, "scale": 1.1, "dur": 0.25, "ease": "back"}]}]},
    {"start": "Number two", "bg": "void", "camera": "reveal", "cx": 270, "cy": 580, "zoom": 2.4, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 580, "r": 220, "period": 1.2, "color": "#FFB547"}],
     "objects": [{"id": "core", "x": 270, "y": 580, "svg": CORE, "anim": {"spin": 12, "pulse": 0.03, "period": 1}}]},
    {"start": "And number one", "bg": "lab", "camera": "push", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 580, "r": 120, "period": 0.6, "color": "#FF6BD6"}],
     "objects": [{"id": "ring", "x": 270, "y": 580, "svg": RING, "anim": {"spin": 4}},
                 {"id": "a", "x": 80, "y": 580, "svg": DOT("#7FE0FF"), "front": True, "keys": [{"at": "five and a half trillion", "x": 262, "dur": 0.5, "ease": "in"}]},
                 {"id": "b", "x": 460, "y": 580, "svg": DOT("#FF6BD6"), "front": True, "keys": [{"at": "five and a half trillion", "x": 278, "dur": 0.5, "ease": "in"}]}]},
    {"start": "Scientists made it", "bg": "void", "camera": "zoom_in", "zoom": 1.4, "cx": 270, "cy": 580, "transition": "flash",
     "fx": [{"type": "warp", "x": 270, "y": 580, "n": 70, "speed": 1.6, "color": "#FF6BD6"}, "glitch"],
     "objects": [{"id": "boom", "x": 270, "y": 580, "svg": PLASMA, "scale": 0.7, "anim": {"spin": 60, "pulse": 0.12, "period": 0.3}}]},
    {"start": "and it lasted", "bg": "void", "camera": "push", "transition": "cut",
     "objects": [{"id": "eye", "x": 270, "y": 580, "svg": EYE},
                 {"id": "lid", "x": 270, "y": 500, "svg": LID, "front": True, "opacity": 0,
                  "keys": [{"at": "less than a blink", "opacity": 1, "y": 580, "dur": 0.12}, {"at": "less than a blink+0.25", "opacity": 0, "y": 500, "dur": 0.12}]}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Number five", "small": "MADE ON EARTH", "text": "366,000× HOTTER", "sub": "THAN THE SUN'S CORE", "color": "#FF6BD6", "size": 64, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 LAVA", "text": "1,200 °C", "color": "#FF8A3D"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 SUN'S SURFACE", "text": "5,500 °C", "color": "#FFD27A"},
    {"type": "marker", "at": "Number three", "until": "That's five times", "label": "#3 LIGHTNING", "text": "30,000 °C", "color": "#FFF3A8"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 SUN'S CORE", "text": "15,000,000 °C", "color": "#FFB547", "size": 58},
    {"type": "marker", "at": "five and a half trillion", "until": "and it lasted", "label": "#1 CERN, 2012", "text": "5.5 TRILLION °C", "color": "#FF6BD6", "size": 58},
]

save(E, {"ep": "x04", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "five and a half trillion+0.8", "accent": "#FF6BD6", "show_ep": False,
         "highlights": {"three hundred thousand times": "amber", "five times hotter": "green", "five and a half trillion degrees": "amber", "less than a blink": "green"},
         "music": [{"track": "music/surreptitious.mp3", "at": 0}, {"track": "music/find-you.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "five and a half trillion+0.5", "amp": 18, "dur": 0.6}],
         "flashes": [{"at": "five and a half trillion+0.5", "dur": 0.2, "color": "#FFFFFF"}]})
