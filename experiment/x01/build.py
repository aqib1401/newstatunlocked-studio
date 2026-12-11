import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa

SCRIPT = ("Counting to one billion would take you thirty-one years. One number every second. No sleep, no breaks, no birthdays. "
          "Counting to a trillion? Thirty-one thousand years. You'd have to start before humans invented farming. "
          "And it's actually worse, because a number like seven hundred seventy-seven million, seven hundred seventy-seven thousand, "
          "seven hundred seventy-seven takes about five seconds to say. So you'd still be counting.")

COUNTER = (f"<rect x='-230' y='-70' width='460' height='140' rx='22' fill='#1E1A2B' stroke='{INK}' stroke-width='8'/>"
           + "".join(f"<rect x='{-218 + i*44}' y='-54' width='38' height='108' rx='8' fill='#2A2540'/>" for i in range(10))
           + text("1,000,000,000", 66, "#C8FF4D", 0, stroke=False))
CAMPFIRE = (f"<path d='M-50 30 L50 0 M-50 0 L50 30' stroke='#6B4A3A' stroke-width='16' stroke-linecap='round'/>"
            f"<path d='M0 -80 Q40 -30 24 10 Q0 30 -24 10 Q-40 -30 0 -80 Z' fill='#FF8A3D' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 -40 Q18 -14 10 6 Q0 14 -10 6 Q-18 -14 0 -40 Z' fill='#FFD27A'/>")
WHEAT = "".join(f"<g transform='translate({x} 0)'><path d='M0 0 L0 -70' stroke='#C9A24A' stroke-width='5'/>"
                f"<ellipse cy='-80' rx='9' ry='20' fill='#E8C45C' stroke='{INK}' stroke-width='3'/></g>" for x in range(-120, 140, 40))
NO = f"<circle r='120' fill='none' stroke='#FF4D4D' stroke-width='16'/><path d='M-85 -85 L85 85' stroke='#FF4D4D' stroke-width='16'/>"
LONGNUM = text("777,777,777", 92, "#FFB547", 0)

counter_scene = lambda start=None: {
    **({"start": start} if start else {}), "bg": "void", "transition": "none" if not start else "zoom",
    "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.16, "color": "#C8FF4D"}, {"type": "dust", "n": 26, "color": "#C8FF4D"}],
    "cam_start": {"zoom": 1.3, "cx": 270, "cy": 560}, "cam": [{"at": start or 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 2.4, "ease": "out"}],
    "objects": [{"id": "ctr" + ("2" if start else ""), "x": 270, "y": 560, "svg": COUNTER, "anim": {"pulse": 0.03, "period": 1.0}},
                {"id": "clk" + ("2" if start else ""), "x": 270, "y": 720, "svg": clock(60), "scale": 0.9, "anim": {"sway": 3, "period": 2}},
                {"id": "sec" + ("2" if start else ""), "x": 270, "y": 720, "svg": hand(60), "scale": 0.9, "anim": {"spin": 360}, "front": True}]}

scenes = [
    counter_scene(),
    {"start": "One number every second", "bg": "warm_interior", "camera": "push", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 20}],
     "actors": [{"id": "hero", "char": "hero", "x": 170, "y": 810, "scale": 1.3, "pose": "point", "face": "focused"}],
     "objects": [{"id": "wclk", "x": 370, "y": 520, "svg": clock(80), "anim": {"sway": 2, "period": 1}},
                 {"id": "wsec", "x": 370, "y": 520, "svg": hand(80), "anim": {"spin": 60}, "front": True},
                 {"id": "bub", "x": 230, "y": 470, "svg": speech("4,018,227...", 300, 40), "front": True, "scale": 0.8, "anim": {"bob": 4, "period": 1}}]},
    {"start": "No sleep", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "dust", "n": 40, "speed": 0.3}],
     "actors": [{"id": "hero", "char": "hero", "x": 170, "y": 810, "scale": 1.3, "pose": "tired", "face": "bored",
                 "keys": [{"at": "no birthdays", "face": "sad", "dur": 0.2}]}],
     "objects": [{"id": f"c{i}", "x": 90 + i * 110, "y": 430 + (i % 2) * 70, "svg": cal(y), "front": True,
                  "anim": {"drift": [25 - i * 15, 45], "spin": 50 * (1 if i % 2 else -1), "bob": 6, "period": 1.1}}
                 for i, y in enumerate([2026, 2035, 2046, 2057])]},
    {"start": "Counting to a trillion", "bg": "space", "camera": "static", "transition": "zoom",
     "fx": [{"type": "warp", "x": 270, "y": 540, "n": 80, "speed": 1.4}, "stars"],
     "objects": [{"id": "big", "x": 270, "y": 560, "svg": text("1,000,000,000,000", 46, "#7FE0FF", 0), "anim": {"pulse": 0.05, "period": 0.8},
                  "keys": [{"at": "Thirty-one thousand years", "scale": 1.15, "dur": 0.3, "ease": "back"}]}]},
    {"start": "You'd have to start", "bg": "dusk", "camera": "pan_left", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "embers", "n": 30}],
     "props": f"<g transform='translate(380 790)'>{WHEAT}</g>",
     "actors": [{"id": "cave", "char": "extra", "shirt": "#8B5E3C", "x": 150, "y": 815, "scale": 1.3, "pose": "point", "face": "happy"}],
     "objects": [{"id": "fire", "x": 260, "y": 790, "svg": CAMPFIRE, "anim": {"flicker": 0.25, "sway": 3, "period": 0.5}},
                 {"id": "no", "x": 380, "y": 700, "svg": NO, "front": True, "opacity": 0, "scale": 0.6,
                  "keys": [{"at": "invented farming", "opacity": 1, "scale": 0.8, "dur": 0.25, "ease": "back", "sfx": "thud"}]}]},
    {"start": "And it's actually worse", "bg": "cool_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 20}],
     "actors": [{"id": "hero", "char": "hero", "x": 150, "y": 810, "scale": 1.3, "pose": "think", "face": "worried"}],
     "objects": [{"id": "lng", "x": 640, "y": 500, "svg": LONGNUM, "front": True,
                  "keys": [{"at": "seven hundred seventy-seven million", "x": 300, "dur": 1.0, "ease": "out"}]}]},
    {"start": "seven hundred seventy-seven thousand", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 560, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "n": 26, "speed": 1.6}, "glitch"],
     "objects": [{"id": "n1", "x": 270, "y": 480, "svg": text("777,777,777", 84, "#FFB547", 0), "anim": {"sway": 2, "period": 0.6}},
                 {"id": "n2", "x": 270, "y": 600, "svg": text("SEVEN HUNDRED SEVENTY-SEVEN", 30, "#F4F1FF", 0), "anim": {"drift": [-40, 0]}},
                 {"id": "n3", "x": 300, "y": 660, "svg": text("MILLION, SEVEN HUNDRED...", 30, "#F4F1FF", 0), "anim": {"drift": [-55, 0]}}]},
    {"start": "takes about five seconds", "bg": "cool_interior", "camera": "closeup", "focus": "hero", "zoom": 2.3, "transition": "cut",
     "fx": [{"type": "pulse", "x": 180, "y": 560, "r": 90, "period": 0.8, "color": "#FF6B6B"}],
     "actors": [{"id": "hero", "char": "hero", "x": 170, "y": 810, "scale": 1.3, "pose": "facepalm", "face": "shocked"}]},
    counter_scene(start="So you'd still be counting"),
]

hud = [
    {"type": "title", "at": 0.05, "until": "One number every second", "small": "COUNTING TO ONE BILLION", "text": "31 YEARS", "color": "#C8FF4D", "size": 92, "top": 150},
    {"type": "title", "at": "Thirty-one thousand years", "until": "You'd have to start", "small": "TO A TRILLION", "text": "31,000 YEARS", "color": "#7FE0FF", "size": 74, "captions": True},
    {"type": "title", "at": "before humans", "until": "And it's actually worse", "text": "BEFORE FARMING", "color": "#FFB547", "size": 62, "captions": True},
    {"type": "title", "at": "takes about five seconds", "until": "So you'd still be counting", "small": "TO SAY ONE NUMBER", "text": "5 SECONDS", "color": "#FF6B6B", "size": 80, "captions": True},
]

save(E, {"ep": "x01", "script": SCRIPT, "voiceover": "voiceover.wav", "scenes": scenes, "hud": hud,
         "thumbnail": 1.0, "accent": "#C8FF4D", "show_ep": False,
         "highlights": {"thirty-one years": "green", "Thirty-one thousand years": "green", "farming": "amber", "five seconds": "amber"},
         "music": [{"track": "music/syntheticity.mp3", "at": 0}, {"track": "music/now-or-never.mp3", "at": "And it's actually worse"}],
         "music_db_below_voice": 20,
         "shakes": [{"at": "Thirty-one thousand years", "amp": 10, "dur": 0.35}]})
