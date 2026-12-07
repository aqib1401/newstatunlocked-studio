import json
import math
import random
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
PINK = "#FF9EC4"
GLOW = "#FFD27A"
CYAN = "#9BF6FF"
LIME = "#C8FF4D"
random.seed(59)

# --- props -----------------------------------------------------------------
BRAIN = (f"<g stroke='{INK}' stroke-linejoin='round' stroke-linecap='round'>"
         f"<rect x='-22' y='70' width='44' height='80' rx='16' fill='#E07AA8' stroke-width='7'/>"
         f"<path d='M-160 10 Q-170 -90 -90 -115 Q-40 -140 0 -110 Q40 -140 90 -115 Q170 -90 160 10 Q165 90 90 105 Q40 120 0 95 Q-40 120 -90 105 Q-165 90 -160 10 Z' fill='{PINK}' stroke-width='8'/>"
         f"<path d='M0 -108 Q-10 -40 0 0 Q10 50 0 92' fill='none' stroke-width='6'/>"
         f"<path d='M-130 -40 Q-100 -70 -70 -45 Q-40 -20 -70 10 M-140 40 Q-100 20 -80 50 Q-60 80 -30 60 M-60 -90 Q-30 -70 -50 -40' fill='none' stroke='#C25488' stroke-width='6'/>"
         f"<path d='M130 -40 Q100 -70 70 -45 Q40 -20 70 10 M140 40 Q100 20 80 50 Q60 80 30 60 M60 -90 Q30 -70 50 -40' fill='none' stroke='#C25488' stroke-width='6'/>"
         f"</g>")
SPARK = f"<path d='M0 -16 L4 -4 L16 0 L4 4 L0 16 L-4 4 L-16 0 L-4 -4 Z' fill='{GLOW}' stroke='{INK}' stroke-width='2'/>"


def neuron_net(n=26, x0=40, x1=500, y0=400, y1=780, link=120, line="#7FB3FF"):
    pts = [(random.uniform(x0, x1), random.uniform(y0, y1)) for _ in range(n)]
    lines = ""
    for i, (ax, ay) in enumerate(pts):
        for bx, by in pts[i + 1:]:
            if math.hypot(ax - bx, ay - by) < link:
                lines += f"<path d='M{ax:.0f} {ay:.0f} L{bx:.0f} {by:.0f}' stroke='{line}' stroke-width='4' opacity='.55'/>"
    return pts, lines


CAR = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
       f"<path d='M-110 10 L-100 -25 L-50 -30 L-25 -62 L45 -62 L75 -30 L110 -22 L112 10 Z' fill='#FF6B6B'/>"
       f"<path d='M-18 -54 L40 -54 L62 -32 L-38 -32 Z' fill='#BFE6FF'/>"
       f"<circle cx='-60' cy='14' r='22' fill='#3A3540'/><circle cx='65' cy='14' r='22' fill='#3A3540'/></g>")
GLOW_RING = f"<ellipse rx='130' ry='26' fill='none' stroke='{CYAN}' stroke-width='6' opacity='.7' stroke-dasharray='18 14'/>"
SWITCH_PLATE = f"<rect x='370' y='430' width='120' height='200' rx='14' fill='#E9E4F2' stroke='{INK}' stroke-width='7'/><text x='430' y='470' text-anchor='middle' font-size='26' font-weight='900' fill='{INK}'>100%</text>"
LEVER = f"<g stroke='{INK}' stroke-width='6'><rect x='-16' y='-70' width='32' height='70' rx='12' fill='{LIME}'/><circle r='16' fill='#8E7F72'/></g>"
MONITOR = (f"<rect x='90' y='420' width='360' height='250' rx='18' fill='#2A2733' stroke='{INK}' stroke-width='8'/>"
           f"<rect x='112' y='442' width='316' height='206' rx='8' fill='#0E1A16'/>"
           f"<rect x='250' y='670' width='40' height='90' fill='#8E7F72' stroke='{INK}' stroke-width='6'/>"
           f"<rect x='190' y='755' width='160' height='20' rx='8' fill='#8E7F72' stroke='{INK}' stroke-width='6'/>")


def eeg(amp, wl=24, col="#7EDC8A"):
    d, x, k = "M120 0", 120, 0
    while x < 418:
        a = amp * (0.4 + 0.6 * random.random())
        d += f" L{x + wl/2} {-a if k % 2 == 0 else a}"
        x += wl / 2
        k += 1
    return f"<path d='{d}' fill='none' stroke='{col}' stroke-width='5' stroke-linejoin='round'/>"


SCREEN_OFF = "<rect x='112' y='442' width='316' height='206' rx='8' fill='#05040A'/>"
CLIP_MASK = ("<rect x='-40' y='380' width='152' height='320' fill='#F2EEF7'/><rect x='428' y='380' width='160' height='320' fill='#F2EEF7'/>")
BULB = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
        f"<path d='M0 -110 L0 -60' fill='none'/>"
        f"<rect x='-26' y='-62' width='52' height='36' rx='6' fill='#8E7F72'/>"
        f"<path d='M-26 -26 Q-70 0 -70 50 Q-70 110 0 110 Q70 110 70 50 Q70 0 26 -26 Z' fill='#FFE9A8'/>"
        f"<path d='M-14 -20 L-8 40 L8 40 L14 -20' fill='none' stroke='#E0A030' stroke-width='5'/></g>")
SNOW_HILL = f"<path d='M-40 820 Q150 760 300 800 Q420 830 580 790 L580 1000 L-40 1000 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
SOUND = ''.join(f"<path d='M{-r} {-r*0.6:.0f} Q0 {-r*1.3:.0f} {r} {-r*0.6:.0f}' fill='none' stroke='#FF6B6B' stroke-width='9' stroke-linecap='round' opacity='{1-r/400:.2f}'/>" for r in (80, 150, 220, 290))
FADE = "<rect x='-400' y='-600' width='800' height='1200' fill='#05040A'/>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def ttl(at, until, text, small=None, color=GLOW, size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def brain_objs(pfx, x, y, scale=1.0, sparks=10, spread=150, **kw):
    objs = [{"id": f"{pfx}b", "x": x, "y": y, "svg": BRAIN, "scale": scale, "anim": {"pulse": 0.04, "period": 1.1}, **kw}]
    for i in range(sparks):
        a = i / sparks * 2 * math.pi
        r = spread * scale * (0.5 + 0.5 * random.random())
        objs.append({"id": f"{pfx}s{i}", "x": x + r * math.cos(a), "y": y - 10 + 0.75 * r * math.sin(a), "svg": SPARK,
                     "scale": 0.7 + 0.5 * random.random(), "front": True,
                     "anim": {"flicker": 0.8, "period": 0.3 + 0.07 * i, "spin": 90}})
    return objs


def net_objs(pfx, bright, one=None):
    pts, lines = neuron_net()
    objs = [{"id": f"{pfx}L", "x": 0, "y": 0, "svg": lines, "anim": {"flicker": 0.4 if bright else 0.0, "period": 0.2}}]
    for i, (x, y) in enumerate(pts):
        col = GLOW if bright else "#4A4560"
        o = {"id": f"{pfx}n{i}", "x": x, "y": y, "svg": f"<circle r='11' fill='{col}' stroke='{INK}' stroke-width='3'/>"}
        o["anim"] = {"flicker": 0.7, "period": 0.15 + 0.03 * (i % 5), "pulse": 0.2} if bright else {"pulse": 0.05, "period": 3 + i % 3}
        objs.append(o)
    if one is not None:
        x, y = pts[one]
        objs.append({"id": f"{pfx}one", "x": x, "y": y, "opacity": 0, "front": True,
                     "svg": f"<circle r='16' fill='{GLOW}' stroke='{INK}' stroke-width='4'/>",
                     "anim": {"pulse": 0.35, "period": 0.8},
                     "keys": [{"at": "how one thought", "opacity": 1, "dur": 0.3, "sfx": "ding"}]})
    return objs, pts


def open_shot(pfx, start=None, transition="none"):
    s = {"bg": "void", "camera": "push", "transition": transition,
         "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 80, "period": 1.2, "color": PINK},
                {"type": "rays", "x": 270, "y": 600, "spin": 6, "opacity": 0.12, "color": GLOW}],
         "objects": brain_objs(pfx, 270, 600, 1.25)}
    if start:
        s["start"] = start
    return s


# --- scenes ----------------------------------------------------------------
s1 = open_shot("s1")

net4, _ = net_objs("s4", True)
net9, pts9 = net_objs("s9", False, one=11)

regions = [(-90, -50, "#FF6B6B"), (80, -60, LIME), (-100, 40, CYAN), (95, 40, GLOW), (0, -90, "#B48CFF"), (0, 60, "#FF8A6B")]
s10_objs = [{"id": "s10b", "x": 270, "y": 610, "svg": BRAIN, "scale": 1.3}]
for i, (dx, dy, c) in enumerate(regions):
    s10_objs.append({"id": f"s10r{i}", "x": 270 + dx * 1.3, "y": 610 + dy * 1.3, "opacity": 0, "front": True,
                     "svg": f"<circle r='38' fill='{c}' opacity='.75'/>", "anim": {"pulse": 0.15, "period": 0.9},
                     "keys": [{"at": f"Brain scans+{0.35 * i:.2f}", "opacity": 1, "dur": 0.25},
                              {"at": f"Brain scans+{0.35 * i + 1.1:.2f}", "opacity": 0.25, "dur": 0.4}]})

windows = []
for i in range(16):
    bx = 40 + (i % 8) * 60
    by = 560 + (i // 8) * 110 + random.randint(-30, 30)
    windows.append({"id": f"s11w{i}", "x": bx, "y": by, "opacity": 0,
                    "svg": f"<rect x='-14' y='-18' width='28' height='36' fill='{GLOW}' stroke='{INK}' stroke-width='3'/>",
                    "keys": [{"at": f"like windows+{0.18 * i:.2f}", "opacity": 1, "dur": 0.15},
                             {"at": f"like windows+{0.18 * i + 1.3:.2f}", "opacity": 0.15 if i % 3 else 1, "dur": 0.3}]})

s13 = open_shot("s13", start="And it runs on", transition="zoom")
s13["objects"] = brain_objs("s13", 200, 640, 0.9, sparks=6) + [
    {"id": "s13bulb", "x": 420, "y": 610, "svg": BULB, "scale": 0.9, "anim": {"sway": 8, "period": 2.2, "flicker": 0.15},
     "keys": [{"at": "dim light bulb", "scale": 1.05, "dur": 0.3, "ease": "back"}]}]
s13["cam"] = [{"at": "And it runs on", "zoom": 1.0, "cx": 270, "cy": 480, "dur": 0.1},
              {"at": "dim light bulb", "zoom": 1.1, "cx": 270, "cy": 500, "dur": 1.6, "ease": "inout"}]
s13["camera"] = "static"

scenes = [
    # 1. Void: a giant glowing brain sparking; title card (no hero).
    s1,
    # 2. Movie fantasy: hero lifts a car with his mind in the city.
    {"start": "You've seen the movies", "bg": "city_day", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "pulse", "x": 150, "y": 600, "r": 30, "period": 0.8, "color": CYAN}, {"type": "clouds", "speed": 0.6, "opacity": 0.5}],
     "objects": [{"id": "s2c", "x": 360, "y": 790, "svg": CAR, "scale": 1.1, "anim": {"bob": 8, "period": 1.2},
                  "keys": [{"at": "lift cars", "y": 560, "rot": -8, "dur": 1.0, "ease": "out", "sfx": "riser"}]},
                 {"id": "s2g", "x": 360, "y": 815, "svg": GLOW_RING, "anim": {"pulse": 0.15, "period": 0.6}, "opacity": 0,
                  "keys": [{"at": "lift cars", "opacity": 1, "dur": 0.3}]}],
     "actors": [hero(140, 815, 1.15, pose="swing_ready", face="determined", look=0.6,
                     keys=[{"at": "kung fu", "pose": "throw", "dur": 0.12},
                           {"at": "lift cars", "pose": "reach_up", "face": "focused", "dur": 0.15}])]},
    # 3. The switch: hero flips a giant 100% switch.
    {"start": "So you flip", "bg": "warm_interior", "camera": "zoom_in", "zoom": 1.35, "cx": 330, "cy": 600, "transition": "cut",
     "fx": [{"type": "pulse", "x": 430, "y": 560, "r": 30, "period": 0.7, "color": LIME}],
     "props": SWITCH_PLATE,
     "objects": [{"id": "s3l", "x": 430, "y": 570, "svg": LEVER, "rot": 160, "front": True,
                  "keys": [{"at": "flip the switch", "rot": 0, "dur": 0.15, "ease": "back", "sfx": "click"}]}],
     "actors": [hero(250, 812, 1.3, pose="reach_up", face="smug", look=0.8,
                     keys=[{"at": "flip the switch", "pose": "cheer", "face": "happy", "dur": 0.12}])]},
    # 4. Neuron storm: every node blazing (no hero).
    {"start": "and eighty-six billion", "bg": "void", "camera": "drift", "transition": "flash",
     "fx": [{"type": "glitch"}, {"type": "alarm", "period": 0.6}], "objects": net4},
    # 5. Stadium roar (no hero).
    {"start": "Picture a stadium", "bg": "stadium", "camera": "zoom_in", "zoom": 1.35, "cx": 270, "cy": 560, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "pulse", "x": 270, "y": 500, "r": 60, "period": 0.5, "color": "#FF6B6B"}, {"type": "confetti", "n": 30}],
     "objects": [{"id": "s5w", "x": 270, "y": 640, "svg": SOUND, "anim": {"pulse": 0.18, "period": 0.35}}],
     "actors": [{"id": f"fan{i}", "char": "extra", "shirt": c, "x": x, "y": 830, "scale": 1.0, "pose": "cheer", "face": "happy", "flip": i == 2,
                 "keys": [{"at": f"yells at full+{0.12*i:.2f}", "lift": 30, "dur": 0.2}, {"at": f"yells at full+{0.12*i+0.25:.2f}", "lift": 0, "dur": 0.2},
                          {"at": "full volume", "lift": 30, "dur": 0.2}, {"at": "full volume+0.3", "lift": 0, "dur": 0.2}]}
                for i, (x, c) in enumerate([(110, "#FF6B6B"), (270, "#FFD27A"), (420, "#7EDC8A")])]},
    # 6. Closeup: hero covering ears, glitching.
    {"start": "Nobody can hear", "bg": "cool_interior", "camera": "closeup", "focus": "hero", "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "glitch"}, {"type": "speedlines", "dir": "left", "n": 10, "speed": 2}],
     "actors": [hero(250, 812, 1.3, pose="facepalm", face="worried",
                     keys=[{"at": "a single thought", "face": "shocked", "dur": 0.12}])]},
    # 7. Monitor with a spiking brain trace, then it goes dark (no hero).
    {"start": "That part is real", "bg": "warm_interior", "camera": "push", "transition": "cut",
     "props": MONITOR,
     "fx": [{"type": "pulse", "x": 270, "y": 545, "r": 40, "period": 0.9, "color": "#7EDC8A"}],
     "objects": [{"id": "s7e", "x": 0, "y": 545, "svg": eeg(60), "anim": {"flicker": 0.3, "period": 0.2}},
                 {"id": "s7e2", "x": 0, "y": 600, "svg": eeg(25, 18, "#9BF6FF"), "anim": {"bob": 6, "period": 0.3}},
                 {"id": "s7off", "x": 0, "y": 0, "svg": SCREEN_OFF, "opacity": 0, "front": True,
                  "keys": [{"at": "goes offline", "opacity": 1, "dur": 0.2, "sfx": "glitch"}]}]},
    # 8. Quiet: snowy night, tiny hero sitting.
    {"start": "Because your brain works", "bg": "snow", "camera": "tilt_down", "from_y": 380, "to_y": 620, "zoom": 1.25, "transition": "none",
     "fx": [{"type": "snow", "n": 40, "speed": 0.5}, "stars"],
     "actors": [hero(200, 805, 0.6, pose="sit", face="happy", look=0.4)]},
    # 9. Dim neuron net, one thought lights up (no hero).
    {"start": "At any moment", "bg": "space", "camera": "zoom_in", "zoom": 1.5, "cx": pts9[11][0], "cy": pts9[11][1], "transition": "cut",
     "fx": [{"type": "stars", "n": 30, "speed": 0.3}], "objects": net9},
    # 10. Brain scan in the lab: regions light up in turns (no hero).
    {"start": "And here's the twist", "bg": "lab", "camera": "reveal", "zoom": 2.0, "cx": 270, "cy": 610, "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 610, "spin": 8, "opacity": 0.12, "color": CYAN}],
     "objects": s10_objs},
    # 11. Windows lighting up across the city at night (no hero).
    {"start": "like windows", "bg": "night_city", "camera": "pan_left", "transition": "cut",
     "fx": ["stars"], "objects": windows},
    # 12. Dusk: hero cheers.
    {"start": "So you already have", "bg": "dusk", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "embers", "n": 18, "color": GLOW}],
     "actors": [hero(230, 815, 1.3, pose="think", face="shocked", look=0.3,
                     keys=[{"at": "hundred percent brain", "pose": "cheer", "face": "happy", "dur": 0.15}])]},
    # 13. Loop: the brain beside a dim bulb in the void, same glow as the opening.
    s13,
]

hud = [
    {"type": "title", "at": 0.05, "until": "You've seen the movies", "small": "WHAT IF YOU USED", "text": "100% OF YOUR BRAIN?",
     "color": PINK, "size": 74, "top": 150},
    ttl("eighty-six billion", "Picture a stadium", "86 BILLION", small="NEURONS AT ONCE", color=GLOW, size=96),
    ttl("in a seizure", "Because your brain works", "SEIZURE", small="THE REAL VERSION", color="#FF6B6B", size=100),
    ttl("nearly all of it", "like windows", "NEARLY 100%", small="IN ONE ORDINARY DAY", color=LIME, size=96),
    ttl("twenty watts", "end:dim light bulb", "20 WATTS", small="YOUR WHOLE BRAIN", color=GLOW, size=92, top=130),
]

ep.update({
    "ep": 59,
    "voiceover": "voiceover.wav",
    "accent": PINK,
    "show_ep": False,
    "thumbnail": "eighty-six billion+0.8",
    "highlights": {"one hundred percent": "green", "eighty-six billion neurons": "amber", "seizure": "amber",
                   "quiet": "green", "nearly all of it": "green", "twenty watts": "amber"},
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/now-or-never.mp3", "at": "So you flip"},
              {"track": "music/crossroads.mp3", "at": "And here's the twist"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "eighty-six billion", "amp": 16, "dur": 0.6},
               {"at": "goes offline", "amp": 8, "dur": 0.3, "sfx": ""}],
    "flashes": [{"at": "flip the switch", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
