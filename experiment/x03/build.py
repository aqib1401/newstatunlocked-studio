import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("Hold your breath right now. Most people last about a minute. "
          "Number five: a sea otter, five minutes. Number four: a beaver, fifteen minutes. "
          "Number three: a sperm whale, ninety minutes, hunting squid in total darkness. "
          "Number two: an elephant seal, two whole hours. And number one... Cuvier's beaked whale. "
          "Three hours and forty-two minutes, on one breath. Okay... you can breathe now.")

OTTER = (f"<ellipse rx='110' ry='38' fill='#8B5E3C' stroke='{INK}' stroke-width='7'/>"
         f"<ellipse rx='70' ry='22' cy='-6' fill='#C49A6C'/>"
         f"<circle cx='-120' cy='-20' r='42' fill='#8B5E3C' stroke='{INK}' stroke-width='7'/><circle cx='-122' cy='-14' r='26' fill='#E8D2B0'/>"
         f"<circle cx='-134' cy='-30' r='5' fill='{INK}'/><circle cx='-110' cy='-30' r='5' fill='{INK}'/><ellipse cx='-122' cy='-16' rx='8' ry='5' fill='{INK}'/>"
         f"<circle cx='-40' cy='-34' r='14' fill='#8B5E3C' stroke='{INK}' stroke-width='5'/><circle cx='-10' cy='-34' r='14' fill='#8B5E3C' stroke='{INK}' stroke-width='5'/>")
BEAVER = (f"<ellipse cx='-60' cy='20' rx='70' ry='24' fill='#5E4030' stroke='{INK}' stroke-width='6' transform='rotate(-10 -60 20)'/>"
          f"<ellipse rx='80' ry='55' fill='#8B5E3C' stroke='{INK}' stroke-width='7'/>"
          f"<circle cx='70' cy='-30' r='40' fill='#8B5E3C' stroke='{INK}' stroke-width='7'/><circle cx='84' cy='-40' r='6' fill='{INK}'/>"
          f"<rect x='96' y='-18' width='12' height='16' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>")
WHALE = lambda c, w=1.0: (f"<g transform='scale({w} 1)'><path d='M-200 0 Q-200 -70 -80 -70 L120 -50 Q170 -40 180 -10 L240 -50 L230 10 L250 50 L180 20 Q160 50 100 50 "
                          f"L-120 50 Q-200 50 -200 0 Z' fill='{c}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
                          f"<circle cx='-150' cy='-20' r='7' fill='{INK}'/></g>")
SQUID = (f"<ellipse rx='26' ry='50' fill='#FF8AA8' stroke='{INK}' stroke-width='5'/>"
         + "".join(f"<path d='M{x} 40 Q{x+6} 80 {x-4} 110' stroke='#FF8AA8' stroke-width='7' fill='none' stroke-linecap='round'/>" for x in (-16, -6, 4, 14)))
SEAL = (f"<path d='M-160 30 Q-150 -40 -40 -50 Q60 -55 110 -20 Q140 0 160 40 L130 40 Q100 30 60 40 L-160 40 Z' fill='#9AA3B5' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-150 -10 Q-200 -20 -190 20 Q-180 40 -150 30' fill='#7A8396' stroke='{INK}' stroke-width='6'/>"
        f"<circle cx='-130' cy='-14' r='6' fill='{INK}'/>")
TROPHY = (f"<path d='M-50 -60 L50 -60 L40 10 Q0 40 -40 10 Z' fill='#FFD27A' stroke='{INK}' stroke-width='6'/>"
          f"<rect x='-12' y='20' width='24' height='30' fill='#FFD27A' stroke='{INK}' stroke-width='5'/><rect x='-40' y='48' width='80' height='18' rx='4' fill='#FFB547' stroke='{INK}' stroke-width='5'/>"
          + text("1", 40, INK, -20, stroke=False))

def rank_scene(start, bg, obj, extra=None, cam="push", tr="cut", fx=None):
    s = {"start": start, "bg": bg, "camera": cam, "transition": tr, "fx": fx or [{"type": "bubbles", "n": 24}], "objects": [obj] + (extra or [])}
    return s

scenes = [
    {"bg": "underwater", "transition": "none", "fx": [{"type": "bubbles", "n": 40, "speed": 1.2}, {"type": "rays", "x": 270, "y": 200, "spin": 2, "opacity": 0.12}],
     "cam_start": {"zoom": 1.3, "cx": 270, "cy": 600}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
     "objects": [{"id": "bw0", "x": 290, "y": 620, "svg": WHALE("#7A8396"), "scale": 0.9, "anim": {"bob": 10, "sway": 3, "period": 3, "drift": [-8, 0]}}]},
    {"start": "Most people last", "bg": "day_park", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.6}],
     "actors": [{"id": "hero", "char": "hero", "x": 200, "y": 815, "scale": 1.3, "pose": "hold", "face": "focused",
                 "keys": [{"at": "about a minute", "face": "worried", "dur": 0.3}]}]},
    rank_scene("Number five", "underwater", {"id": "otter", "x": 290, "y": 560, "svg": OTTER, "anim": {"bob": 8, "sway": 4, "period": 2}}, tr="whip"),
    rank_scene("Number four", "forest", {"id": "beaver", "x": 260, "y": 640, "svg": BEAVER, "anim": {"bob": 5, "period": 1}},
               extra=[{"id": "log", "x": 270, "y": 760, "svg": f"<rect x='-180' y='-18' width='360' height='36' rx='18' fill='#6B4A3A' stroke='{INK}' stroke-width='6'/>"}],
               cam="pan_left", fx=[{"type": "rain", "n": 40, "speed": 0.8}]),
    rank_scene("Number three", "underwater", {"id": "sperm", "x": 300, "y": 560, "svg": WHALE("#4E5468", 1.0), "anim": {"bob": 8, "period": 3, "drift": [-14, 0]}},
               extra=[{"id": "squid", "x": 460, "y": 700, "svg": SQUID, "anim": {"bob": 12, "sway": 8, "period": 1.4}}], cam="zoom_in",
               fx=[{"type": "bubbles", "n": 14, "speed": 0.6}, {"type": "dust", "n": 30, "speed": 0.2, "color": "#7FE0FF"}]),
    rank_scene("Number two", "snow", {"id": "seal", "x": 270, "y": 760, "svg": SEAL, "anim": {"bob": 3, "period": 1.6}}, cam="pan_right", tr="whip",
               fx=[{"type": "snow", "n": 50, "speed": 0.6}]),
    {"start": "And number one", "bg": "void", "camera": "static", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.18, "color": "#FFD27A"}, {"type": "confetti", "n": 30}],
     "objects": [{"id": "trophy", "x": 270, "y": 560, "svg": TROPHY, "scale": 1.6, "anim": {"bob": 8, "sway": 4, "period": 1}}]},
    {"start": "Cuvier's beaked whale", "bg": "underwater", "camera": "reveal", "cx": 160, "cy": 560, "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "bubbles", "n": 30}, {"type": "rays", "x": 270, "y": 200, "spin": 2, "opacity": 0.12}],
     "objects": [{"id": "bw", "x": 290, "y": 600, "svg": WHALE("#7A8396"), "anim": {"bob": 10, "sway": 3, "period": 3, "drift": [-10, 0]}}]},
    {"start": "Okay", "bg": "day_park", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.6}, {"type": "pulse", "x": 230, "y": 560, "r": 80, "period": 0.7, "color": "#7FE0FF"}],
     "actors": [{"id": "hero2", "char": "hero", "x": 200, "y": 815, "scale": 1.3, "pose": "hold", "face": "worried",
                 "keys": [{"at": "you can breathe now", "pose": "cheer", "face": "happy", "dur": 0.15, "sfx": "swish"}]}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "Most people last", "small": "RIGHT NOW", "text": "HOLD YOUR BREATH", "color": "#7FE0FF", "size": 62, "top": 150},
    {"type": "marker", "at": "Number five", "until": "Number four", "label": "#5 SEA OTTER", "text": "5 MIN", "color": "#C49A6C"},
    {"type": "marker", "at": "Number four", "until": "Number three", "label": "#4 BEAVER", "text": "15 MIN", "color": "#FFB547"},
    {"type": "marker", "at": "Number three", "until": "Number two", "label": "#3 SPERM WHALE", "text": "90 MIN", "color": "#7FE0FF"},
    {"type": "marker", "at": "Number two", "until": "And number one", "label": "#2 ELEPHANT SEAL", "text": "2 HOURS", "color": "#C8FF4D"},
    {"type": "marker", "at": "Three hours", "until": "Okay", "label": "#1 CUVIER'S BEAKED WHALE", "text": "3 H 42 MIN", "color": "#FFD27A", "size": 76},
]

save(E, {"ep": "x03", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": "Three hours+0.6", "accent": "#7FE0FF", "show_ep": False,
         "highlights": {"about a minute": "amber", "Three hours and forty-two minutes": "green", "breathe now": "green"},
         "music": [{"track": "music/lost-islands.mp3", "at": 0}, {"track": "music/destiny.mp3", "at": "And number one"}],
         "music_db_below_voice": 20,
         "sfx": [{"name": "riser", "at": "And number one", "gain": 0.7}]})
