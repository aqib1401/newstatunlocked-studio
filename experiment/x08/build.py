import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("A billion dollars in hundred-dollar bills would stand over a kilometer tall. "
          "A stack of one million dollars only comes up to your waist. "
          "A hundred million? About as tall as a thirty-story building. "
          "And one billion? One point one kilometers. That's taller than three Eiffel Towers stacked on top of each other. "
          "And the richest people alive own hundreds of these stacks.")

def stack(h, w=120):
    return (GLOW(w, "#6BCB77", 0.08) + f"<rect x='{-w//2}' y='{-h}' width='{w}' height='{h}' fill='#6BCB77' stroke='{INK}' stroke-width='6'/>"
            + "".join(f"<path d='M{-w//2} {-y} L{w//2} {-y}' stroke='#4FA35A' stroke-width='3'/>" for y in range(10, h, 12)))
BUILDING = (f"<rect x='-80' y='-420' width='160' height='420' fill='#5A6380' stroke='{INK}' stroke-width='7'/>"
            + "".join(f"<rect x='{x}' y='{-400 + r*26}' width='22' height='14' fill='#FFD27A' opacity='0.8'/>" for r in range(15) for x in (-60, -20, 20, 50)))

scenes = [
    {"bg": "city_day", "transition": "none", "fx": [{"type": "clouds", "speed": 1, "opacity": 0.6}],
     "cam_start": {"zoom": 1.4, "cx": 270, "cy": 760}, "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.6, "ease": "out"}],
     "objects": [{"id": "bigstk", "x": 300, "y": 830, "svg": stack(760, 90), "anim": {"sway": 1, "period": 2}}]},
    {"start": "A stack of one million", "bg": "warm_interior", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 20}],
     "actors": [{"id": "hero", "char": "hero", "x": 170, "y": 812, "scale": 1.3, "pose": "point", "face": "happy",
                 "keys": [{"at": "up to your waist", "face": "shocked", "dur": 0.2}]}],
     "objects": [{"id": "s1", "x": 340, "y": 812, "svg": stack(150), "scale": 0.3,
                  "keys": [{"at": "one million dollars", "scale": 1.0, "dur": 0.4, "ease": "back", "sfx": "thud"}]}]},
    {"start": "A hundred million", "bg": "city_day", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1, "opacity": 0.5}],
     "objects": [{"id": "bld", "x": 170, "y": 818, "svg": BUILDING},
                 {"id": "s2", "x": 360, "y": 818, "svg": stack(420, 90), "anim": {"bob": 2, "period": 2}}]},
    {"start": "And one billion", "bg": "void", "camera": "zoom_out", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.16, "color": "#6BCB77"}],
     "objects": [{"id": "s3", "x": 270, "y": 1000, "svg": stack(700, 100), "anim": {"drift": [0, 20]}}]},
    {"start": "That's taller", "bg": "dusk", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "embers", "n": 16}],
     "objects": [{"id": "t1", "x": 170, "y": 820, "svg": tower(170), "keys": [{"at": "stacked on top", "y": 820, "dur": 0.1}]},
                 {"id": "t2", "x": 170, "y": 650, "svg": tower(170), "opacity": 0, "keys": [{"at": "three Eiffel Towers", "opacity": 1, "dur": 0.2, "sfx": "thud"}]},
                 {"id": "t3", "x": 170, "y": 480, "svg": tower(170), "opacity": 0, "keys": [{"at": "stacked on top", "opacity": 1, "dur": 0.2, "sfx": "thud"}]},
                 {"id": "s4", "x": 370, "y": 820, "svg": stack(560, 80), "anim": {"sway": 1, "period": 2}}]},
    {"start": "And the richest", "bg": "night_city", "camera": "drift", "transition": "cut",
     "fx": [{"type": "confetti", "n": 20}],
     "objects": [{"id": f"r{i}", "x": 60 + i * 70, "y": 815, "svg": stack(300 + (i % 3) * 90, 50), "scale": 0.3,
                  "keys": [{"at": "hundreds of these", "scale": 1.0, "dur": 0.3 + i * 0.05, "ease": "back"}]} for i in range(6)]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "A stack of one million", "small": "$1 BILLION IN $100 BILLS", "text": "1.1 KM TALL", "color": "#6BCB77", "size": 84, "top": 150},
    {"type": "marker", "at": "one million dollars", "until": "A hundred million", "label": "$1 MILLION", "text": "1.1 M", "color": "#FFB547"},
    {"type": "marker", "at": "A hundred million", "until": "And one billion", "label": "$100 MILLION", "text": "109 M", "color": "#7FE0FF"},
    {"type": "marker", "at": "One point one", "until": "And the richest", "label": "$1 BILLION", "text": "1,090 M", "color": "#C8FF4D"},
]

save(E, {"ep": "x08", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#6BCB77", "show_ep": False,
         "highlights": {"over a kilometer tall": "green", "your waist": "amber", "three Eiffel Towers": "green", "hundreds": "amber"},
         "music": [{"track": "music/daybreak.mp3", "at": 0}, {"track": "music/now-or-never.mp3", "at": "And one billion"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "One point one", "amp": 10, "dur": 0.35}]})
