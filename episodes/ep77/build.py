import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"

# ---------- props ----------
PORTAL = ("".join(f"<ellipse rx='{r}' ry='{r * 0.92}' fill='none' stroke='{c}' stroke-width='{w}' stroke-dasharray='{d}' opacity='{o}'/>"
                  for r, c, w, d, o in [(190, "#9B7BFF", 10, "40 18", 0.9), (150, "#7FD1FF", 9, "28 14", 0.9),
                                        (110, "#C8FF4D", 8, "20 12", 0.85), (72, "#FFD27A", 7, "14 10", 0.8)])
          + f"<circle r='40' fill='#F4F1FF' opacity='0.85'/>")
REMOTE = (f"<rect x='-34' y='-100' width='68' height='200' rx='22' fill='#3A3350' stroke='{INK}' stroke-width='7'/>"
          f"<circle cx='0' cy='-66' r='13' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/>"
          + "".join(f"<rect x='{-22 + (i % 2) * 26}' y='{-36 + (i // 2) * 26}' width='18' height='16' rx='4' fill='#C9C4D8' stroke='{INK}' stroke-width='3'/>" for i in range(8))
          + f"<circle cx='0' cy='-108' r='6' fill='#FF6B6B'/>")
SOFA = (f"<rect x='250' y='620' width='270' height='130' rx='20' fill='#5A7BD8' stroke='{INK}' stroke-width='6'/>"
        f"<rect x='250' y='690' width='270' height='70' rx='12' fill='#6F8FE6' stroke='{INK}' stroke-width='6'/>"
        f"<rect x='262' y='760' width='18' height='46' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
        f"<rect x='490' y='760' width='18' height='46' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>")
CUSHION = f"<rect x='-50' y='-26' width='100' height='52' rx='16' fill='#FFD27A' stroke='{INK}' stroke-width='5'/>"
DOOR = (f"<rect x='20' y='470' width='150' height='340' fill='#8A5A3A' stroke='{INK}' stroke-width='6'/>"
        f"<rect x='34' y='484' width='122' height='326' fill='#2A2140' stroke='{INK}' stroke-width='4'/>"
        f"<circle cx='140' cy='650' r='8' fill='#FFD27A'/>")
DOORWAY = (f"<rect x='40' y='380' width='460' height='440' fill='none' stroke='#8A5A3A' stroke-width='26'/>"
           f"<rect x='0' y='808' width='540' height='20' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>")
CANE = f"<path d='M0 -70 L0 90 M0 -70 Q0 -96 22 -96 Q40 -96 40 -78' stroke='#8A5A3A' stroke-width='10' fill='none' stroke-linecap='round'/>"


def spine(gap):
    out, y = "", -200
    for i in range(6):
        out += f"<rect x='-60' y='{y}' width='120' height='46' rx='12' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
        y += 46
        if i < 5:
            out += f"<ellipse cx='0' cy='{y + gap / 2}' rx='52' ry='{max(gap / 2, 3)}' fill='#FF8FA3' stroke='{INK}' stroke-width='4'/>"
            y += gap
    return out


SPINE_YOUNG, SPINE_OLD = spine(26), spine(8)
EAR = (f"<path d='M-20 -150 Q110 -170 110 -30 Q110 60 40 90 Q20 150 -30 150 Q-70 150 -60 110 Q-20 70 -20 20 Q-70 -10 -60 -80 Q-55 -140 -20 -150 Z' "
       f"fill='#F2C9A0' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
       f"<path d='M-10 -100 Q70 -110 66 -30 Q60 20 20 30' fill='none' stroke='#C98E6A' stroke-width='10' stroke-linecap='round'/>")
RULER = (f"<rect x='-23' y='-200' width='46' height='400' fill='#FFD27A' stroke='{INK}' stroke-width='5'/>"
         + "".join(f"<path d='M-23 {-190 + i * 20} L{-3 if i % 5 else 13} {-190 + i * 20}' stroke='{INK}' stroke-width='3'/>" for i in range(20)))
HEART = (f"<path d='M0 70 C-140 -20 -110 -130 -40 -120 C-15 -116 -4 -100 0 -86 C4 -100 15 -116 40 -120 C110 -130 140 -20 0 70 Z' "
         f"fill='#FF6B6B' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
         f"<path d='M-60 -80 Q-70 -60 -62 -40' stroke='#FFB3B3' stroke-width='10' fill='none' stroke-linecap='round'/>")
ECG = (f"<path d='M-260 0 L-90 0 L-70 -40 L-50 50 L-30 -90 L-10 40 L10 0 L260 0' fill='none' stroke='#C8FF4D' stroke-width='7' "
       f"stroke-linejoin='round' stroke-linecap='round'/>")


def tile(col):
    return f"<rect x='-34' y='-34' width='68' height='68' rx='10' fill='{col}' stroke='{INK}' stroke-width='5'/>"


MACHINE = (f"<ellipse cx='0' cy='120' rx='130' ry='20' fill='{INK}' opacity='0.35'/>"
           f"<rect x='-90' y='-130' width='180' height='240' rx='80' fill='#C9C4D8' stroke='{INK}' stroke-width='8'/>"
           f"<circle cx='0' cy='-40' r='52' fill='#7FD1FF' stroke='{INK}' stroke-width='7'/>"
           f"<path d='M-26 -60 Q-10 -74 6 -66' stroke='#F4F1FF' stroke-width='8' fill='none' stroke-linecap='round'/>"
           f"<rect x='-60' y='40' width='120' height='30' rx='8' fill='#3A3350' stroke='{INK}' stroke-width='5'/>"
           f"<circle cx='-30' cy='55' r='7' fill='#C8FF4D'/><circle cx='0' cy='55' r='7' fill='#FFD27A'/><circle cx='30' cy='55' r='7' fill='#FF6B6B'/>"
           f"<path d='M-70 100 L-100 140 M70 100 L100 140' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
           f"<path d='M-150 140 L150 140' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
SMOKE = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#7A748C' stroke='{INK}' stroke-width='4' opacity='0.85'/>" for x, y, r in [(0, 0, 34), (36, -30, 28), (-30, -40, 24), (10, -70, 22)])
RING = (f"<circle r='40' fill='none' stroke='#FFD27A' stroke-width='14'/><circle r='40' fill='none' stroke='{INK}' stroke-width='3'/>"
        f"<path d='M-16 -60 L0 -80 L16 -60 L0 -46 Z' fill='#7FD1FF' stroke='{INK}' stroke-width='4'/>")
HOUSE = (f"<path d='M-60 -10 L0 -64 L60 -10 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
         f"<rect x='-46' y='-10' width='92' height='70' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
         f"<rect x='-12' y='20' width='24' height='40' fill='#8A5A3A' stroke='{INK}' stroke-width='4'/>")
MONEY = (f"<path d='M-50 60 Q-70 0 -30 -30 L-20 -50 L20 -50 L30 -30 Q70 0 50 60 Z' fill='#C8FF4D' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
         f"<text x='0' y='38' text-anchor='middle' {FONT} font-size='54' fill='{INK}'>$</text>")


def bubble(inner):
    return (f"<circle r='78' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-30 66 L-56 104 L-4 74 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<g transform='scale(0.8)'>{inner}</g>")


QMARK = f"<text x='0' y='40' text-anchor='middle' {FONT} font-size='150' fill='#FFD27A' stroke='{INK}' stroke-width='5'>?</text>"
CROSS = f"<path d='M-40 -40 L40 40 M40 -40 L-40 40' stroke='#FF6B6B' stroke-width='18' stroke-linecap='round'/>"
CLOCK = (f"<circle r='70' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
         + "".join(f"<path d='M0 -60 L0 -50' stroke='{INK}' stroke-width='5' transform='rotate({a})'/>" for a in range(0, 360, 30)))
HAND_L = f"<path d='M0 0 L0 -50' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
HAND_S = f"<path d='M0 0 L0 -32' stroke='#FF6B6B' stroke-width='8' stroke-linecap='round'/><circle r='8' fill='{INK}'/>"


# ---------- helpers ----------
def hero(x, y, scale, aid="hero", **kw):
    a = {"id": aid, "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def old(x, y, scale=1.12, **kw):
    a = {"id": "old", "char": "hero", "x": x, "y": y, "scale": scale, "flip": True, "pose": "tired", "face": "neutral"}
    a.update(kw)
    return a


def cane(sid, owner="old"):
    return {"id": "cn" + sid, "x": 300, "y": 740, "svg": CANE, "front": True, "keys": [{"at": 0, "attach": owner + ".hand", "dx": 0, "dy": 60}]}


def mtitle(at, until, text, small=None, color="#FFD27A", size=74, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def pop_in(oid, x, y, svg, at, scale=1.0, **kw):
    o = {"id": oid, "x": x, "y": y, "svg": svg, "opacity": 0, "scale": 0.4,
         "keys": [{"at": at, "opacity": 1, "scale": scale, "dur": 0.25, "ease": "back"}]}
    o.update(kw)
    return o


def portal_scene(sid, start=None, **kw):
    s = {"bg": "void", "camera": "static",
         "fx": [{"type": "warp", "x": 270, "y": 640, "n": 40, "speed": 1.2, "color": "#9B7BFF"}, {"type": "dust", "n": 14}],
         "objects": [{"id": "pt" + sid, "x": 270, "y": 640, "scale": 1.15, "svg": PORTAL, "anim": {"spin": 90, "pulse": 0.04, "period": 1.0}},
                     {"id": "ck" + sid, "x": 270, "y": 640, "scale": 0.9, "svg": CLOCK, "opacity": 0.9},
                     {"id": "hl" + sid, "x": 270, "y": 640, "scale": 0.9, "svg": HAND_L, "anim": {"spin": 720}},
                     {"id": "hs" + sid, "x": 270, "y": 640, "scale": 0.9, "svg": HAND_S, "anim": {"spin": 120}},
                     {"id": "rm" + sid, "x": 400, "y": 760, "scale": 0.7, "rot": 30, "svg": REMOTE, "front": True, "anim": {"spin": 50, "bob": 10, "period": 1.4}}]}
    if start:
        s["start"] = start
    s.update(kw)
    return s


scenes = [
    # 1 portal with the remote tumbling (premise in motion)
    portal_scene("1", transition="none", cam_start={"zoom": 1.4, "cx": 270, "cy": 600},
                 cam=[{"at": 0, "zoom": 1.0, "cx": 270, "cy": 580, "dur": 2.4, "ease": "out"}]),
    # 2 digging through the couch, knock at the door
    {"start": "You were digging", "bg": "warm_interior", "props": SOFA + DOOR, "camera": "drift", "transition": "cut",
     "fx": [{"type": "dust", "n": 14}, {"type": "pulse", "x": 95, "y": 620, "r": 40, "period": 0.5, "color": "#FFD27A"}],
     "objects": [{"id": "cu2a", "x": 330, "y": 650, "svg": CUSHION, "front": True,
                  "keys": [{"at": "through the couch", "x": 200, "y": 560, "rot": -200, "dur": 0.6, "arc": 120, "sfx": "swish"},
                           {"at": "through the couch+0.6", "y": 790, "rot": -360, "dur": 0.3, "ease": "in"}]},
                 {"id": "cu2b", "x": 440, "y": 650, "svg": CUSHION, "front": True,
                  "keys": [{"at": "the TV remote", "x": 480, "y": 520, "rot": 160, "dur": 0.5, "arc": 100},
                           {"at": "the TV remote+0.5", "y": 780, "rot": 300, "dur": 0.3, "ease": "in"}]}],
     "actors": [hero(360, 812, 1.2, pose="crouch", face="focused",
                     keys=[{"at": "the TV remote", "pose": "reach_up", "face": "worried", "dur": 0.15},
                           {"at": "and now you're staring-0.6", "pose": "idle", "face": "shocked", "flip": True, "dur": 0.15}])]},
    # 3 the doorway: old you
    {"start": "and now you're staring", "bg": "dusk", "props": DOORWAY, "camera": "reveal", "focus": "old", "zoom": 2.4, "transition": "cut",
     "fx": [{"type": "dust", "n": 12}, {"type": "rays", "x": 270, "y": 520, "spin": 6, "opacity": 0.12, "color": "#FFD27A"}],
     "objects": [cane("3")],
     "actors": [old(330, 812, 1.12, keys=[{"at": "very, very old", "pose": "wave", "face": "happy", "dur": 0.2}]),
                hero(150, 812, 1.3, pose="idle", face="shocked", keys=[{"at": "very, very old", "pose": "facepalm", "dur": 0.15}])]},
    # 4 spine discs thin out
    {"start": "A bit shorter", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 620, "zoom": 1.15, "transition": "cut",
     "fx": [{"type": "dust", "n": 16, "color": "#FF8FA3"}],
     "objects": [{"id": "sp4", "x": 270, "y": 690, "scale": 1.05, "svg": SPINE_YOUNG, "anim": {"sway": 2, "period": 2.0},
                  "keys": [{"at": "thin out", "opacity": 0, "dur": 0.9}]},
                 {"id": "sp4b", "x": 270, "y": 766, "scale": 1.05, "svg": SPINE_OLD, "opacity": 0, "anim": {"sway": 2, "period": 2.0},
                  "keys": [{"at": "thin out", "opacity": 1, "dur": 0.9}]}]},
    # 5 the ear keeps growing
    {"start": "Bigger ears", "bg": "sky", "camera": "push", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.5, "y0": 120}],
     "objects": [{"id": "ru5", "x": 120, "y": 600, "svg": RULER, "anim": {"bob": 3, "period": 1.6}},
                 {"id": "ear5", "x": 310, "y": 600, "scale": 0.8, "svg": EAR, "anim": {"sway": 3, "period": 1.2},
                  "keys": [{"at": "keep getting longer", "scale": 1.05, "y": 620, "dur": 1.4, "ease": "inout"}]}]},
    # 6 the heart, 3 billion beats
    {"start": "Inside that chest", "bg": "space", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.2, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 600, "r": 90, "period": 0.85, "color": "#FF6B6B"}],
     "objects": [{"id": "ht6", "x": 270, "y": 610, "scale": 1.3, "svg": HEART, "anim": {"pulse": 0.1, "period": 0.85}},
                 {"id": "ecg6", "x": 270, "y": 800, "svg": ECG, "anim": {"drift": [-60, 0], "flicker": 0.2}}]},
    # 7 skin rebuilt: tiles swapping
    {"start": "And almost none", "bg": "lab", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "embers", "n": 18, "color": "#C8FF4D"}],
     "objects": [{"id": f"tl7{i}", "x": 140 + (i % 4) * 86, "y": 470 + (i // 4) * 86, "svg": tile("#F2C9A0"),
                  "keys": [{"at": f"replaces its outer layer+{0.12 * i:.2f}", "opacity": 0, "scale": 0.3, "dur": 0.2}]} for i in range(16)]
                + [{"id": f"tn7{i}", "x": 140 + (i % 4) * 86, "y": 470 + (i // 4) * 86, "svg": tile("#FFB98A"), "opacity": 0, "scale": 1.6,
                    "keys": [{"at": f"replaces its outer layer+{0.12 * i + 0.15:.2f}", "opacity": 1, "scale": 1.0, "dur": 0.2, "ease": "back"}]} for i in range(16)]},
    # 8 same you, rebuilt: young and old side by side
    {"start": "Same you", "bg": "future_city", "camera": "pull", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.14, "color": "#7FD1FF"}, {"type": "dust", "n": 10}],
     "objects": [cane("8")],
     "actors": [hero(170, 812, 1.3, pose="point", face="happy", keys=[{"at": "over and over", "pose": "shrug", "dur": 0.2}]),
                old(360, 812, 1.12, face="smug", keys=[{"at": "over and over", "pose": "shrug", "dur": 0.2}])]},
    # 9 time machine smoking on the lawn
    {"start": "Out on the lawn", "bg": "day_park", "camera": "tilt_up", "from_y": 760, "to_y": 540, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "embers", "n": 22, "color": "#FFB547"}, {"type": "clouds", "speed": 0.8, "opacity": 0.4, "y0": 120}],
     "objects": [{"id": "tm9", "x": 270, "y": 690, "svg": MACHINE, "anim": {"sway": 2, "period": 0.2}},
                 {"id": "sm9a", "x": 320, "y": 540, "svg": SMOKE, "anim": {"drift": [10, -30], "pulse": 0.1, "period": 1.0}},
                 {"id": "sm9b", "x": 230, "y": 520, "scale": 0.7, "svg": SMOKE, "anim": {"drift": [-8, -24], "pulse": 0.12, "period": 1.3}}]},
    # 10 the big questions
    {"start": "So you fire off", "bg": "city_day", "camera": "push", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.4, "y0": 120}],
     "objects": [pop_in("q10a", 120, 470, bubble(RING), "Who do I marry", anim={"bob": 8, "period": 1.0}, front=True),
                 pop_in("q10b", 270, 420, bubble(HOUSE), "Where do I live", anim={"bob": 8, "period": 1.1}, front=True),
                 pop_in("q10c", 420, 470, bubble(MONEY), "Do I get rich", anim={"bob": 8, "period": 1.2}, front=True)],
     "actors": [hero(220, 812, 1.25, pose="point", face="happy",
                     keys=[{"at": "Where do I live", "pose": "cheer", "dur": 0.12},
                           {"at": "Do I get rich", "pose": "point", "face": "determined", "dur": 0.12}])]},
    # 11 old you shakes their head
    {"start": "Old you shakes", "bg": "warm_interior", "props": SOFA, "camera": "closeup", "focus": "old", "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "dust", "n": 12}, {"type": "glitch"}],
     "objects": [cane("11"), pop_in("x11", 200, 470, CROSS, "it changes", scale=1.4, front=True, anim={"pulse": 0.08, "period": 0.5})],
     "actors": [old(300, 812, 1.12, face="worried",
                    keys=[{"at": "shakes their head", "look": -1, "dur": 0.2}, {"at": "shakes their head+0.3", "look": 1, "dur": 0.2},
                          {"at": "shakes their head+0.6", "look": -1, "dur": 0.2}, {"at": "If I tell you", "look": 0, "pose": "point", "face": "determined", "dur": 0.15}])]},
    # 12 why come back?
    {"start": "So why come back", "bg": "night_city", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.25, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 560, "r": 60, "period": 0.9, "color": "#FFD27A"}],
     "objects": [{"id": "qm12", "x": 270, "y": 560, "scale": 1.4, "svg": QMARK, "anim": {"bob": 10, "sway": 6, "pulse": 0.06, "period": 1.0}}]},
    # 13 old you grabs your shoulders
    {"start": "Old you grabs", "bg": "warm_interior", "props": DOOR, "camera": "drift", "transition": "cut",
     "fx": [{"type": "dust", "n": 12}, {"type": "alarm", "period": 1.2, "color": "#FFD27A"}],
     "objects": [cane("13")],
     "actors": [hero(160, 812, 1.3, pose="idle", face="worried", keys=[{"at": "for one question", "face": "shocked", "dur": 0.12}]),
                old(390, 812, 1.12, face="determined",
                    keys=[{"at": "grabs your shoulders", "x": 260, "pose": "hold", "dur": 0.2, "sfx": "thud"},
                          {"at": "I spent my whole life", "face": "sad", "dur": 0.4}])]},
    # 14 THE REMOTE
    {"start": "Where did you put", "bg": "earth_orbit", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.2, "transition": "flash",
     "fx": ["stars", {"type": "rays", "x": 270, "y": 560, "spin": 14, "opacity": 0.18, "color": "#FFD27A"}],
     "objects": [{"id": "rm14", "x": 270, "y": 580, "scale": 1.5, "rot": -12, "svg": REMOTE, "anim": {"sway": 8, "bob": 8, "period": 1.2}}]},
    # 15 loop: the portal again, remote still tumbling
    portal_scene("15", start="Because I never found it", transition="whip", whip_dir="left"),
]

hud = [
    mtitle(0.05, "You were digging", "KNOCKED ON YOUR DOOR?", small="WHAT IF 80-YEAR-OLD YOU", size=40, captions=False),
    mtitle("You get one minute", "You were digging", "1 MINUTE", small="TOGETHER", color="#C8FF4D", size=90, sfx=""),
    {"type": "note", "at": "A bit shorter", "until": "Bigger ears", "label": "REAL SCIENCE", "text": "Spine discs thin out with age."},
    mtitle("about three billion", "And almost none", "3,000,000,000", small="HEARTBEATS BY 80", color="#FF6B6B", size=64),
    mtitle("about once a month", "Same you", "NEW SKIN", small="EVERY MONTH", color="#C8FF4D", size=80),
    mtitle("If I tell you", "So why come back", "IT CHANGES", small="KNOWING THE FUTURE", color="#7FD1FF", size=72),
    mtitle("Where did you put", "Because I never found it", "THE REMOTE?!", color="#FFD27A", size=96, sfx="thud"),
]

ep.update({
    "voiceover": "voiceover.wav",
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/now-or-never.mp3", "at": "Out on the lawn"},
              {"track": "music/remember.mp3", "at": "Old you grabs"}],
    "music_db_below_voice": 20,
    "thumbnail": "very, very old",
    "accent": "#C8FF4D",
    "highlights": {"three billion": "amber", "time machine": "green", "the remote": "amber"},
    "shakes": [{"at": "and now you're staring", "amp": 10, "dur": 0.35, "sfx": "thud"},
               {"at": "a time machine", "amp": 12, "dur": 0.45},
               {"at": "put the remote", "amp": 16, "dur": 0.5, "sfx": ""}],
    "flashes": [{"at": "Where did you put", "dur": 0.15, "color": "#fff"}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
