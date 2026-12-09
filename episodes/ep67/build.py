import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
GLOW = "#FFD27A"
CYAN = "#9BF6FF"
LIME = "#C8FF4D"
RED = "#FF6B6B"
SEA = "#3F8FD2"
PINK = "#FF8FA3"
SQUID = "#E0565B"

# --- props -----------------------------------------------------------------
SEA_FRONT = (f"<path d='M-20 690 Q60 676 140 690 Q220 704 300 690 Q380 676 460 690 Q520 700 560 690 L560 960 L-20 960 Z' "
             f"fill='{SEA}' opacity='0.92' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M-20 730 Q80 718 180 730 Q280 742 380 730 Q470 720 560 730' stroke='#BFE8FF' stroke-width='5' fill='none' opacity='0.6'/>")
SAND = f"<path d='M-20 700 Q200 680 560 705 L560 960 L-20 960 Z' fill='#E8C27A' stroke='{INK}' stroke-width='6'/>"
DEEP = "<rect x='-40' y='-40' width='620' height='1040' fill='#06142A' opacity='0.86'/>"
DEEP_SOLID = ("<rect x='-40' y='-40' width='620' height='1040' fill='#041026'/>"
              "<ellipse cx='270' cy='120' rx='420' ry='260' fill='#0D2B52' opacity='0.55'/>")
TRENCH = (f"<path d='M-20 -20 L150 -20 L120 200 L170 420 L110 640 L160 980 L-20 980 Z' fill='#0B1A2E' stroke='{INK}' stroke-width='6'/>"
          f"<path d='M560 -20 L390 -20 L430 240 L370 470 L440 700 L380 980 L560 980 Z' fill='#0B1A2E' stroke='{INK}' stroke-width='6'/>")


def fish(col, s=1.0):
    return (f"<g transform='scale({s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
            f"<path d='M-30 0 Q-5 -22 24 0 Q-5 22 -30 0 Z' fill='{col}'/><path d='M24 0 L44 -16 L44 16 Z' fill='{col}'/>"
            f"<circle cx='-14' cy='-4' r='4' fill='{INK}' stroke='none'/></g>")


def bubble(r):
    return f"<circle r='{r}' fill='#BFE8FF' fill-opacity='0.35' stroke='#E6FBFF' stroke-width='3'/>"


def o2(col, txt="O₂"):
    return (f"<g><circle r='62' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<text x='0' y='18' text-anchor='middle' font-size='52' font-weight='900' fill='{INK}' font-family='Inter'>{txt}</text></g>")


LOCK = (f"<g stroke='{INK}' stroke-width='9' stroke-linejoin='round'>"
        f"<path d='M-55 -20 L-55 -70 Q-55 -130 0 -130 Q55 -130 55 -70 L55 -20' fill='none' stroke='{CYAN}' stroke-width='22'/>"
        f"<path d='M-55 -20 L-55 -70 Q-55 -130 0 -130 Q55 -130 55 -70 L55 -20' fill='none'/>"
        f"<rect x='-90' y='-25' width='180' height='150' rx='22' fill='{GLOW}'/>"
        f"<circle cx='0' cy='35' r='16' fill='{INK}'/><path d='M0 40 L0 85' stroke-width='12'/></g>")
QMARK = f"<text x='0' y='30' text-anchor='middle' font-size='120' font-weight='900' fill='{RED}' stroke='{INK}' stroke-width='8' paint-order='stroke' font-family='Inter'>?</text>"
PHONE = f"<rect x='-11' y='-20' width='22' height='40' rx='5' fill='{INK}' stroke='#F4F1FF' stroke-width='3'/>"
FLAG = (f"<g stroke='{INK}' stroke-width='5'><path d='M0 0 L0 -90' stroke-width='6'/>"
        f"<path d='M0 -90 L60 -76 L0 -62 Z' fill='{RED}'/></g>")
PEAK = (f"<path d='M40 980 L270 330 L500 980 Z' fill='#DCE8F5' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
        f"<path d='M270 330 L215 490 L250 470 L270 520 L300 460 L330 500 Z' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>")
SODA = (f"<g stroke='{INK}' stroke-width='8' stroke-linejoin='round'>"
        f"<path d='M-55 -110 L-55 150 Q-55 180 -25 180 L25 180 Q55 180 55 150 L55 -110 Q55 -150 20 -170 L20 -215 L-20 -215 L-20 -170 Q-55 -150 -55 -110 Z' fill='#7BD389' fill-opacity='0.85'/>"
        f"<rect x='-58' y='-40' width='116' height='80' fill='{RED}'/>"
        f"<rect x='-26' y='-238' width='52' height='26' rx='6' fill='{GLOW}'/></g>")
BALLOON = (f"<g stroke='{INK}' stroke-width='7'><ellipse rx='80' ry='95' fill='{PINK}'/>"
           f"<path d='M0 95 L-10 112 L10 112 Z' fill='{PINK}'/><path d='M-30 -50 Q-45 -20 -35 10' stroke='#fff' stroke-width='9' fill='none' opacity='0.5' stroke-linecap='round'/></g>")
DROP = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'><path d='M0 -100 Q70 0 60 40 Q50 95 0 95 Q-50 95 -60 40 Q-70 0 0 -100 Z' fill='{SEA}'/>"
        f"<path d='M-25 10 Q-35 40 -15 60' stroke='#fff' stroke-width='8' fill='none' opacity='0.5' stroke-linecap='round'/></g>")
LABEL_AIR = f"<text x='0' y='0' text-anchor='middle' font-size='40' font-weight='900' fill='{PINK}' stroke='{INK}' stroke-width='6' paint-order='stroke' font-family='Inter'>AIR</text>"
LABEL_YOU = f"<text x='0' y='0' text-anchor='middle' font-size='40' font-weight='900' fill='{CYAN}' stroke='{INK}' stroke-width='6' paint-order='stroke' font-family='Inter'>YOU</text>"
PRESS = (f"<g stroke='{CYAN}' stroke-width='10' stroke-linecap='round' fill='none' opacity='0.8'>"
         + "".join(f"<path d='M0 -150 L0 -100 M-14 -116 L0 -100 L14 -116' transform='rotate({a})'/>" for a in range(0, 360, 45))
         + "</g>")
TENTACLE = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round' stroke-linecap='round'>"
            f"<path d='M0 -40 Q120 -70 240 -30 Q360 10 480 -20 Q560 -40 620 -10 L620 30 Q560 0 480 20 Q360 50 240 10 Q120 -30 0 40 Z' fill='{SQUID}'/>"
            + "".join(f"<circle cx='{x}' cy='{y}' r='9' fill='#FFC2C2'/>" for x, y in ((90, -8), (180, -10), (270, 2), (360, 20), (450, 8)))
            + "</g>")
EYE = (f"<g stroke='{INK}' stroke-width='9'><ellipse rx='190' ry='150' fill='{SQUID}'/>"
       f"<circle r='120' fill='#F4F1FF'/><circle r='78' fill='#1B2C55'/><circle r='44' fill='{INK}'/>"
       f"<circle cx='-30' cy='-36' r='18' fill='#fff' stroke='none'/></g>")
LID = f"<ellipse rx='196' ry='156' fill='{SQUID}' stroke='{INK}' stroke-width='9'/>"
SQUID_BODY = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
              + "".join(f"<path d='M{dx} 60 Q{dx + 30 * s} 220 {dx + 10 * s} 380 Q{dx - 10 * s} 420 {dx - 4} 380 Q{dx + 10 * s} 230 {dx - 14} 60 Z' fill='{SQUID}'/>"
                        for dx, s in ((-60, -1), (-30, 1), (0, -1), (30, 1), (60, -1)))
              + f"<path d='M-70 70 Q-90 -150 0 -300 Q90 -150 70 70 Z' fill='{SQUID}'/>"
              f"<path d='M-70 -230 L-150 -330 L0 -290 L150 -330 L70 -230' fill='{SQUID}'/>"
              f"<circle cx='-30' cy='20' r='26' fill='#F4F1FF'/><circle cx='-30' cy='20' r='13' fill='{INK}'/></g>")


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def fishes(pfx, n=4, y0=400, dy=110):
    cols = [GLOW, LIME, PINK, CYAN, "#B388FF"]
    out = []
    for i in range(n):
        left = i % 2 == 0
        out.append({"id": f"{pfx}f{i}", "x": 70 if left else 470, "y": y0 + dy * i, "svg": fish(cols[i % 5], 1.0 + 0.2 * (i % 2)),
                    "flip": not left, "anim": {"drift": [70 + 15 * i if left else -(70 + 15 * i), 0], "bob": 6, "period": 1.1 + 0.2 * i}})
    return out


def flipfish(o):
    # draw right-facing fish mirrored for those swimming left
    if o.pop("flip", False):
        o["svg"] = f"<g transform='scale(-1 1)'>{o['svg']}</g>"
    return o


scenes = [
    # 1. Opening: you floating calmly underwater, fish passing, no bubbles.
    {"bg": "underwater", "camera": "zoom_in", "zoom": 1.15, "cx": 250, "cy": 600,
     "fx": [{"type": "bubbles", "n": 8, "speed": 0.6}, {"type": "rays", "x": 270, "y": 0, "spin": 3, "opacity": 0.12, "color": "#BFE8FF"}],
     "objects": [flipfish(o) for o in fishes("s1", 3, 470, 120)],
     "actors": [hero(250, 700, 1.15, pose="idle", face="smug", shadow=False, lift=0,
                     keys=[{"at": 0.1, "lift": 30, "dur": 2.4, "ease": "inout"}])]},
    # 2. Minute one: closeup, holding your breath for fun; clock hand spinning.
    {"start": "Minute one", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "clk2", "x": 400, "y": 380, "scale": 0.6,
                  "svg": f"<g stroke='{INK}' stroke-width='7'><circle r='80' fill='#F4F1FF'/><circle r='7' fill='{INK}'/></g>"},
                 {"id": "hand2", "x": 400, "y": 380, "scale": 0.6, "svg": f"<path d='M0 0 L0 -62' stroke='{RED}' stroke-width='7' stroke-linecap='round'/>", "anim": {"spin": 240}}],
     "actors": [hero(200, 812, 1.3, pose="idle", face="determined",
                     keys=[{"at": "never runs out", "pose": "shrug", "face": "happy", "dur": 0.2}])]},
    # 3. Everyone around you breathing (crowd, breath pulses) — no hero.
    {"start": "Everyone around you", "bg": "city_day", "camera": "pan_right", "transition": "whip",
     "fx": [{"type": "pulse", "x": 140, "y": 560, "r": 30, "period": 0.9, "color": "#F4F1FF"},
            {"type": "pulse", "x": 300, "y": 560, "r": 30, "period": 1.1, "color": "#F4F1FF"},
            {"type": "pulse", "x": 430, "y": 560, "r": 30, "period": 1.0, "color": "#F4F1FF"}],
     "actors": [{"id": f"x{i}", "char": "extra", "shirt": c, "x": x, "y": 815, "scale": 1.0, "pose": p, "face": "neutral",
                 "keys": [{"at": "Everyone around you+0.3", "cycle": "walk", "x": x + 60, "dur": 3.5, "ease": "linear"}]}
                for i, (x, c, p) in enumerate(((120, GLOW, "walk_a"), (280, LIME, "walk_b"), (420, PINK, "walk_a")))]},
    # 4. Open loop: the one thing this power can't do — lock + question mark, glitch.
    {"start": "But there's one thing", "bg": "void", "camera": "push", "transition": "zoom",
     "fx": ["glitch", {"type": "pulse", "x": 270, "y": 560, "r": 80, "period": 1.4, "color": RED}],
     "objects": [{"id": "lock", "x": 270, "y": 600, "svg": LOCK, "anim": {"sway": 3, "period": 0.8}},
                 {"id": "q4", "x": 400, "y": 420, "scale": 0.1, "svg": QMARK, "anim": {"bob": 8, "period": 0.9},
                  "keys": [{"at": "worst possible moment", "scale": 1.0, "dur": 0.3, "ease": "back", "sfx": "thud"}]}]},
    # 5. Hour one: you walk into the sea until your head goes under.
    {"start": "Hour one", "bg": "dusk", "camera": "pan_right", "transition": "cut", "front_props": SEA_FRONT,
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.4}],
     "actors": [hero(90, 690, 1.0, pose="walk_a", face="happy", look=0.5,
                     keys=[{"at": "Hour one+0.2", "cycle": "walk", "x": 260, "y": 760, "dur": 2.2, "ease": "linear"},
                           {"at": "past your head", "cycle": "walk", "x": 400, "y": 990, "dur": 1.4, "ease": "linear"}])]},
    # 6. Sitting on the sea floor while fish swim past your face.
    {"start": "and sit on the sand", "bg": "underwater", "camera": "closeup", "focus": "hero", "zoom": 1.6, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 0, "spin": 4, "opacity": 0.14, "color": "#BFE8FF"}],
     "objects": [flipfish(o) for o in fishes("s6", 3, 560, 60)],
     "actors": [hero(220, 822, 1.3, pose="sit", face="happy", look=0.6)]},
    # 7. Week one: tiny you strolling up Everest (wide).
    {"start": "Week one", "bg": "snow", "camera": "tilt_up", "from_y": 760, "to_y": 420, "zoom": 1.3, "transition": "whip",
     "props": PEAK, "fx": [{"type": "snow", "n": 30, "speed": 1.4}, {"type": "speedlines", "dir": "left", "n": 8, "speed": 0.8}],
     "objects": [{"id": "flag", "x": 272, "y": 332, "svg": FLAG, "anim": {"sway": 6, "period": 0.6}}],
     "actors": [hero(150, 760, 0.45, pose="walk_a", face="happy",
                     keys=[{"at": "Week one+0.2", "cycle": "walk", "x": 235, "y": 470, "dur": 3.2, "ease": "linear"}])]},
    # 8. A third of the oxygen: three O2 bubbles, two fade.
    {"start": "Up there", "bg": "void", "camera": "static", "transition": "cut",
     "fx": [{"type": "snow", "n": 20, "speed": 0.6}, {"type": "rays", "x": 270, "y": 560, "spin": 6, "opacity": 0.1, "color": CYAN}],
     "objects": [{"id": f"o{i}", "x": 120 + 150 * i, "y": 600, "svg": o2(CYAN), "anim": {"bob": 8, "period": 1.0 + 0.2 * i},
                  "keys": ([{"at": "a third of the oxygen", "opacity": 0.15, "scale": 0.7, "dur": 0.5}] if i else
                           [{"at": "a third of the oxygen", "scale": 1.2, "dur": 0.3, "ease": "back"}])}
                 for i in range(3)]},
    # 9. Climbers gasp and stumble... you take a selfie.
    {"start": "so climbers gasp", "bg": "snow", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "snow", "n": 40, "speed": 1.8}],
     "objects": [{"id": "ph", "x": 0, "y": 0, "svg": PHONE, "opacity": 0, "front": True,
                  "keys": [{"at": "and you take a selfie", "attach": "hero.hand", "dx": 0, "dy": -20, "opacity": 1, "dur": 0.1}]}],
     "actors": [{"id": "c1", "char": "extra", "shirt": "#FFB547", "x": 90, "y": 810, "scale": 1.0, "pose": "tired", "face": "worried"},
                {"id": "c2", "char": "extra", "shirt": RED, "x": 410, "y": 810, "scale": 1.0, "pose": "tired", "face": "worried", "flip": True,
                 "keys": [{"at": "stumble", "pose": "crouch", "dur": 0.2}]},
                hero(250, 815, 1.2, pose="idle", face="happy",
                     keys=[{"at": "and you take a selfie", "pose": "reach_up", "face": "smug", "dur": 0.15, "sfx": "click"}])]},
    # 10. Month one: you dive from the sky into the sea.
    {"start": "Month one", "bg": "sky", "camera": "tilt_down", "from_y": 420, "to_y": 700, "zoom": 1.3, "transition": "flash",
     "front_props": SEA_FRONT, "fx": [{"type": "speedlines", "dir": "right", "n": 10, "speed": 1.2}, {"type": "clouds", "speed": 1.5, "opacity": 0.5}],
     "actors": [hero(270, 360, 1.0, pose="dive", face="determined", rot=180, shadow=False,
                     keys=[{"at": "Month one+0.2", "y": 900, "dur": 1.4, "ease": "in", "sfx": "swish"}])]},
    # 11. Divers' air fizzes like a shaken soda (lab, once).
    {"start": "Real divers", "bg": "lab", "camera": "push", "transition": "cut",
     "fx": [{"type": "bubbles", "n": 24, "speed": 1.8, "color": "#E6FBFF"}],
     "objects": [{"id": "soda", "x": 270, "y": 600, "svg": SODA, "anim": {"sway": 14, "period": 0.25},
                  "keys": [{"at": "fizzes in their blood", "stop_anim": True, "sfx": "buzz"}]},
                 {"id": "fz", "x": 270, "y": 360, "scale": 0.2, "opacity": 0, "svg": bubble(60),
                  "keys": [{"at": "like a shaken soda", "scale": 2.4, "opacity": 1, "y": 260, "dur": 0.5, "ease": "out"}]}]},
    # 12. You blow out every last bubble and sink.
    {"start": "You breathe nothing", "bg": "space", "camera": "closeup", "focus": "hero", "zoom": 1.9, "transition": "cut",
     "props": DEEP, "fx": [{"type": "dust", "n": 18, "color": "#8FD4FF"}],
     "objects": [{"id": f"b{i}", "x": 300, "y": 520, "svg": bubble(10 + 3 * i), "opacity": 0,
                  "keys": [{"at": f"every last bubble+{0.15 * i:.2f}", "opacity": 1, "dur": 0.05},
                           {"at": f"every last bubble+{0.15 * i + 0.05:.2f}", "y": 200, "x": 300 + 20 * (i % 2), "dur": 1.2, "ease": "in"}]}
                 for i in range(5)],
     "actors": [hero(250, 700, 1.3, pose="idle", face="focused", shadow=False,
                     keys=[{"at": "and sink", "y": 760, "face": "neutral", "dur": 1.2}])]},
    # 13. Deep water crushes air, not bodies: balloon squashed, water drop unchanged.
    {"start": "That's the secret", "bg": "void", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 150, "y": 560, "r": 90, "period": 1.0, "color": CYAN}],
     "objects": [{"id": "bal", "x": 150, "y": 560, "svg": BALLOON, "anim": {"bob": 4, "period": 1.2},
                  "keys": [{"at": "crushes air", "scale": 0.35, "dur": 0.6, "ease": "in", "sfx": "thud"}]},
                 {"id": "la", "x": 150, "y": 720, "svg": LABEL_AIR},
                 {"id": "drop", "x": 390, "y": 560, "svg": DROP, "anim": {"bob": 6, "period": 1.4}},
                 {"id": "ly", "x": 390, "y": 720, "svg": LABEL_YOU}]},
    # 14. Sinking down the Mariana Trench (tiny you between the walls).
    {"start": "So you sink all the way", "bg": "space", "camera": "tilt_down", "from_y": 380, "to_y": 700, "zoom": 1.3, "transition": "cut",
     "props": DEEP + TRENCH, "fx": [{"type": "bubbles", "n": 10, "speed": 0.5, "color": "#5FA8D8"}],
     "actors": [hero(270, 300, 0.5, pose="idle", face="neutral", shadow=False,
                     keys=[{"at": "So you sink all the way+0.2", "y": 860, "dur": 4.0, "ease": "linear"}])]},
    # 15. A thousand times the pressure, total darkness.
    {"start": "where the water presses", "bg": "desert", "camera": "drift", "transition": "cut",
     "props": DEEP_SOLID, "fx": [{"type": "dust", "n": 10, "color": "#3E6A9A"}],
     "objects": [{"id": "pr", "x": 270, "y": 600, "svg": PRESS, "anim": {"pulse": 0.12, "period": 0.7}}],
     "actors": [hero(270, 640, 0.6, pose="idle", face="neutral", shadow=False,
                     keys=[{"at": "Total darkness", "opacity": 0.35, "dur": 0.8}])]},
    # 16. On the way back up, ~800 m.
    {"start": "On the way back up", "bg": "night_city", "camera": "tilt_up", "from_y": 760, "to_y": 480, "zoom": 1.3, "transition": "cut",
     "props": DEEP_SOLID, "fx": [{"type": "bubbles", "n": 16, "speed": 0.8, "color": "#5FA8D8"},
                                 {"type": "rays", "x": 270, "y": 0, "spin": 2, "opacity": 0.06, "color": "#5FA8D8"}],
     "actors": [hero(270, 860, 0.9, pose="reach_up", face="happy", shadow=False,
                     keys=[{"at": "On the way back up+0.2", "y": 560, "dur": 4.0, "ease": "linear"}])]},
    # 17. Something huge glides past... and stops.
    {"start": "something huge glides", "bg": "forest", "camera": "drift", "transition": "cut",
     "props": DEEP_SOLID, "fx": [{"type": "dust", "n": 10, "color": "#3E6A9A"}],
     "objects": [{"id": "t1", "x": 560, "y": 520, "svg": TENTACLE, "anim": {"sway": 2, "period": 1.2},
                  "keys": [{"at": "something huge glides", "x": -120, "dur": 1.8, "ease": "out"},
                           {"at": "and stops", "x": -140, "dur": 0.3, "stop_anim": True}]},
                 {"id": "t2", "x": 600, "y": 680, "scale": 0.8, "svg": TENTACLE, "anim": {"sway": 3, "period": 1.0},
                  "keys": [{"at": "something huge glides+0.3", "x": -60, "dur": 1.8, "ease": "out"}]}],
     "actors": [hero(200, 820, 0.8, pose="idle", face="shocked", shadow=False)]},
    # 18. The dinner-plate eye opens and turns to look at you.
    {"start": "An eye as big", "bg": "future_city", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "zoom",
     "props": DEEP_SOLID,
     "objects": [{"id": "eye", "x": 270, "y": 560, "svg": EYE, "anim": {"pulse": 0.02, "period": 1.8}},
                 {"id": "pup", "x": 330, "y": 560, "svg": f"<circle r='44' fill='{INK}'/><circle cx='-14' cy='-16' r='12' fill='#fff'/>",
                  "keys": [{"at": "turns to look", "x": 250, "dur": 0.4, "ease": "out"}]},
                 {"id": "lid", "x": 270, "y": 560, "svg": LID,
                  "keys": [{"at": "An eye as big+0.15", "scale": 0.05, "opacity": 0, "dur": 0.5, "ease": "out"}]}]},
    # 19. Reveal: a giant squid.
    {"start": "A giant squid", "bg": "earth_orbit", "camera": "reveal", "cx": 240, "cy": 560, "zoom": 2.0, "transition": "cut",
     "props": DEEP_SOLID, "fx": [{"type": "bubbles", "n": 12, "speed": 0.6, "color": "#5FA8D8"}],
     "objects": [{"id": "sq", "x": 250, "y": 640, "scale": 0.85, "svg": SQUID_BODY, "anim": {"bob": 10, "sway": 3, "period": 2.0}}],
     "actors": [hero(430, 760, 0.45, pose="idle", face="shocked", shadow=False)]},
    # 20. Loop: back to the opening underwater shot; you try to scream, nothing.
    {"start": "And that's when you find", "bg": "underwater", "camera": "zoom_in", "zoom": 1.15, "cx": 250, "cy": 600, "transition": "cut",
     "fx": [{"type": "bubbles", "n": 8, "speed": 0.6}, {"type": "rays", "x": 270, "y": 0, "spin": 3, "opacity": 0.12, "color": "#BFE8FF"}],
     "cam": [{"at": "no air left", "zoom": 2.2, "cx": 250, "cy": 560, "dur": 0.5, "ease": "out"}],
     "objects": [flipfish(o) for o in fishes("s20", 3, 470, 120)],
     "actors": [hero(250, 730, 1.15, pose="idle", face="worried", shadow=False,
                     keys=[{"at": "no air left", "pose": "shrug", "face": "shocked", "dur": 0.12}])]},
]


def ttl(at, until, text, small=None, color=GLOW, size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def marker(at, until, text, label, color=CYAN, **kw):
    d = {"type": "marker", "at": at, "until": until, "label": label, "text": text, "color": color}
    d.update(kw)
    return d


hud = [
    {"type": "title", "at": 0.05, "until": "Minute one", "small": "WHAT IF YOU NEVER", "text": "NEEDED TO BREATHE?", "color": CYAN, "size": 64, "top": 150},
    marker("Minute one", "you hold your breath", "1", "MINUTE"),
    ttl("twenty thousand times", "and you're done", "20,000", small="BREATHS A DAY", color=GLOW, size=100),
    marker("Hour one", "you walk into", "1", "HOUR"),
    marker("Week one", "you stroll up", "1", "WEEK"),
    ttl("a third of the oxygen", "so climbers gasp", "1/3 THE OXYGEN", small="TOP OF EVEREST", color=CYAN, size=74),
    marker("Month one", "you go deep", "1", "MONTH"),
    ttl("eleven kilometers deep", "where the water presses", "11 KM DOWN", small="MARIANA TRENCH", color=LIME, size=92),
    ttl("a thousand times harder", "Total darkness", "1,000x", small="THE PRESSURE", color=RED, size=110),
    ttl("A giant squid", "And that's when", "GIANT SQUID", color=SQUID, size=90),
    ttl("no air left", None, "NO AIR TO SCREAM", color=RED, size=72, captions=False),
]

ep.update({
    "ep": 67,
    "voiceover": "voiceover.wav",
    "accent": CYAN,
    "show_ep": False,
    "thumbnail": "An eye as big+0.9",
    "highlights": {"breathe": "green", "twenty thousand": "amber", "a third": "amber", "shaken soda": "green",
                   "Mariana Trench": "green", "a thousand times": "amber", "giant squid": "amber", "scream": "amber"},
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/surreptitious.mp3", "at": "Month one"},
              {"track": "music/ominosity.mp3", "at": "On the way back up"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "and stops", "amp": 14, "dur": 0.5},
               {"at": "A giant squid", "amp": 12, "dur": 0.4, "sfx": ""}],
    "flashes": [{"at": "Month one", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
