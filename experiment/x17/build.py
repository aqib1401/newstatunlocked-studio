import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("Would you rather fly, or be invisible? Both have a catch. "
          "Flying sounds perfect. But climb past five and a half kilometers, and the air holds only half the oxygen. "
          "Go much higher and you'd pass out mid-air. "
          "Invisible sounds better. But to see anything, your eyes have to catch light. "
          "If light passed straight through you... you'd be completely blind. So... fly, or invisible?")

WINGS = (f"<path d='M0 0 Q-90 -110 -170 -60 Q-120 -30 -150 10 Q-80 0 0 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
         f"<path d='M0 0 Q90 -110 170 -60 Q120 -30 150 10 Q80 0 0 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>")
GHOST = (f"<path d='M-60 80 L-60 -30 Q-60 -100 0 -100 Q60 -100 60 -30 L60 80 L40 60 L20 80 L0 60 L-20 80 L-40 60 Z' fill='#F4F1FF' opacity='0.35' stroke='#F4F1FF' stroke-width='5' stroke-dasharray='12 10'/>"
         f"<circle cx='-20' cy='-40' r='9' fill='#F4F1FF' opacity='0.5'/><circle cx='20' cy='-40' r='9' fill='#F4F1FF' opacity='0.5'/>")
EYE = (f"<ellipse rx='150' ry='80' fill='#F4F1FF' stroke='{INK}' stroke-width='9'/><circle r='54' fill='#4FA3FF' stroke='{INK}' stroke-width='6'/>"
       f"<circle r='24' fill='{INK}'/><circle cx='18' cy='-18' r='9' fill='#FFFFFF'/>")
GLASSEYE = (f"<ellipse rx='150' ry='80' fill='#F4F1FF' opacity='0.18' stroke='#F4F1FF' stroke-width='5' stroke-dasharray='14 10'/>"
            f"<circle r='54' fill='none' stroke='#F4F1FF' stroke-width='4' stroke-dasharray='10 8' opacity='0.5'/>")
RAY = lambda w: f"<rect x='0' y='-6' width='{w}' height='12' rx='6' fill='#FFF3A8'/>"
O2 = lambda r: GLOW(r + 20, "#7FE0FF", 0.2) + f"<circle r='{r}' fill='#7FE0FF' stroke='{INK}' stroke-width='5'/>" + text("O₂", int(r * 0.9), INK, 0, stroke=False)
VS = text("OR", 60, "#F4F1FF", 0)

def choice_scene(start=None):
    k = "2" if start else ""
    s = {"bg": "sky", "transition": "none" if not start else "zoom", "fx": [{"type": "clouds", "speed": 1, "opacity": 0.6}],
         "objects": [{"id": "w" + k, "x": 130, "y": 600, "svg": WINGS, "scale": 0.7, "anim": {"bob": 8, "period": 1.2}},
                     {"id": "o" + k, "x": 270, "y": 620, "svg": VS, "anim": {"pulse": 0.06, "period": 0.8}},
                     {"id": "g" + k, "x": 410, "y": 620, "svg": GHOST, "anim": {"bob": 5, "period": 2.0}}]}
    if start:
        s["start"] = start
    else:
        s["cam_start"] = {"zoom": 1.3, "cx": 270, "cy": 600}
        s["cam"] = [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}]
    return s

scenes = [
    choice_scene(),
    {"start": "Flying sounds", "bg": "sky", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 3, "opacity": 0.7}],
     "actors": [{"id": "hero", "char": "hero", "x": 270, "y": 760, "scale": 1.2, "pose": "cheer", "face": "happy", "lift": 60,
                 "keys": [{"at": "five and a half", "lift": 200, "dur": 1.0, "ease": "out"}]}]},
    {"start": "and the air holds", "bg": "earth_orbit", "camera": "static", "transition": "cut", "fx": ["stars"],
     "objects": [{"id": "ox1", "x": 180, "y": 620, "svg": O2(60), "anim": {"bob": 5, "period": 1.4}},
                 {"id": "ox2", "x": 360, "y": 620, "svg": O2(60), "anim": {"bob": 5, "period": 1.7},
                  "keys": [{"at": "half the oxygen", "opacity": 0.15, "scale": 0.7, "dur": 0.4, "sfx": "thud"}]}]},
    {"start": "Go much higher", "bg": "earth_orbit", "camera": "closeup", "focus": "hero2", "zoom": 1.7, "transition": "cut", "fx": ["stars"],
     "actors": [{"id": "hero2", "char": "hero", "x": 270, "y": 760, "scale": 1.2, "pose": "tired", "face": "worried", "lift": 80,
                 "keys": [{"at": "pass out", "pose": "fall", "face": "sad", "lift": 0, "dur": 0.6, "ease": "in", "sfx": "whoosh"}]}]},
    {"start": "Invisible sounds", "bg": "city_day", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.5}],
     "actors": [{"id": "hero3", "char": "hero", "x": 270, "y": 822, "scale": 1.3, "pose": "wave", "face": "smug",
                 "keys": [{"at": "sounds better", "opacity": 0.2, "dur": 0.6}]}]},
    {"start": "But to see anything", "bg": "void", "camera": "push", "transition": "cut",
     "objects": [{"id": "eye", "x": 300, "y": 620, "svg": EYE},
                 {"id": "ray", "x": 0, "y": 620, "svg": RAY(200), "scale": 0.1, "keys": [{"at": "catch light", "scale": 1.0, "dur": 0.4, "ease": "out", "sfx": "swish"}]}]},
    {"start": "If light passed", "bg": "void", "camera": "static", "transition": "cut",
     "objects": [{"id": "geye", "x": 270, "y": 620, "svg": GLASSEYE},
                 {"id": "ray2", "x": 0, "y": 620, "svg": RAY(540), "scale": 0.1, "keys": [{"at": "straight through", "scale": 1.0, "dur": 0.5, "ease": "out", "sfx": "swish"}]},
                 {"id": "blk", "x": 270, "y": 560, "svg": f"<rect x='-400' y='-600' width='800' height='1400' fill='{INK}'/>", "front": True, "opacity": 0,
                  "keys": [{"at": "completely blind", "opacity": 0.92, "dur": 0.3}]}]},
    choice_scene(start="So... fly, or"),
]

hud = [
    {"type": "title", "at": 0.05, "until": "Flying sounds", "small": "PICK ONE", "text": "FLY OR INVISIBLE?", "sub": "BOTH HAVE A CATCH", "color": "#C8FF4D", "size": 58, "top": 150},
    {"type": "title", "at": "five and a half", "until": "Go much higher", "small": "ABOVE 5.5 KM", "text": "HALF THE OXYGEN", "color": "#7FE0FF", "size": 56, "captions": True},
    {"type": "title", "at": "your eyes have", "until": "If light passed", "small": "TO SEE, YOUR EYES MUST", "text": "CATCH LIGHT", "color": "#FFF3A8", "size": 64, "captions": True},
    {"type": "title", "at": "completely blind", "until": "So... fly, or", "small": "INVISIBLE MEANS", "text": "BLIND", "color": "#FF6B6B", "size": 100, "captions": True},
    {"type": "endcard", "at": "So... fly, or", "text": "Fly or invisible?", "a": "FLY", "b": "INVISIBLE"},
]

save(E, {"ep": "x17", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#C8FF4D", "show_ep": False,
         "highlights": {"Both have a catch": "amber", "half the oxygen": "amber", "catch light": "green", "completely blind": "amber"},
         "music": [{"track": "music/syntheticity.mp3", "at": 0}, {"track": "music/surreptitious.mp3", "at": "Invisible sounds"}],
         "music_db_below_voice": 20,
         "flashes": [{"at": "pass out", "dur": 0.12, "color": "#FFFFFF"}]})
