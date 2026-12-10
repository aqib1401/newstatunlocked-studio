import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"


def bubble(text, col="#F4F1FF", w=260, size=34, tcol=INK):
    h = 96
    return (f"<path d='M{-w/2} {-h/2} Q{-w/2} {-h/2-14} {-w/2+16} {-h/2-14} L{w/2-16} {-h/2-14} Q{w/2} {-h/2-14} {w/2} {-h/2} "
            f"L{w/2} {h/2-10} Q{w/2} {h/2+4} {w/2-16} {h/2+4} L-20 {h/2+4} L-46 {h/2+34} L-44 {h/2+4} L{-w/2+16} {h/2+4} "
            f"Q{-w/2} {h/2+4} {-w/2} {h/2-10} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<text x='0' y='{size*0.35-4}' text-anchor='middle' {FONT} font-size='{size}' fill='{tcol}'>{text}</text>")


GLOBE = (f"<circle r='150' fill='#4F7BFF' stroke='{INK}' stroke-width='8'/>"
         f"<path d='M-110 -60 Q-70 -110 -20 -90 Q10 -60 -30 -30 Q-60 0 -100 -10 Z' fill='#7BD88F' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M20 -120 Q80 -110 110 -60 Q90 -20 50 -30 Q20 -60 20 -120 Z' fill='#7BD88F' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M-20 20 Q40 10 70 60 Q60 110 10 120 Q-30 80 -20 20 Z' fill='#7BD88F' stroke='{INK}' stroke-width='5'/>"
         f"<circle r='150' fill='none' stroke='#F4F1FF' stroke-width='4' opacity='0.35'/>")
CROSS = f"<path d='M-50 -50 L50 50 M50 -50 L-50 50' stroke='#FF6B6B' stroke-width='20' stroke-linecap='round'/>"
CHECK = f"<path d='M-40 0 L-10 30 L45 -35' stroke='#C8FF4D' stroke-width='16' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
KITCHEN = (f"<rect x='0' y='560' width='540' height='18' fill='#C9A24C' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='0' y='578' width='540' height='190' fill='#E8D2A6' stroke='{INK}' stroke-width='5'/>"
           + "".join(f"<rect x='{20 + i * 130}' y='600' width='110' height='150' rx='8' fill='#D9BC86' stroke='{INK}' stroke-width='4'/>" for i in range(4))
           + f"<rect x='60' y='380' width='160' height='120' rx='8' fill='#7FD1FF' stroke='{INK}' stroke-width='5'/>")
PANCAKES = ("".join(f"<ellipse cx='0' cy='{-i*16}' rx='62' ry='16' fill='#E0A85A' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + f"<rect x='-16' y='-84' width='32' height='18' rx='4' fill='#FFE9A8' stroke='{INK}' stroke-width='4'/>"
            + f"<path d='M-40 -70 Q-30 -40 -44 -20 M30 -70 Q40 -30 26 -10' stroke='#B8576A' stroke-width='8' fill='none' stroke-linecap='round'/>"
            + f"<ellipse cx='0' cy='14' rx='86' ry='14' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>")
TV = (f"<rect x='40' y='300' width='460' height='330' rx='18' fill='#2A2140' stroke='{INK}' stroke-width='8'/>"
      f"<rect x='62' y='322' width='416' height='286' rx='8' fill='#7FD1FF'/>"
      f"<rect x='62' y='560' width='416' height='48' fill='#FF6B6B'/>"
      f"<text x='270' y='594' text-anchor='middle' {FONT} font-size='30' fill='#F4F1FF'>WEATHER: NO IDEA</text>"
      f"<rect x='250' y='630' width='40' height='100' fill='#3A3350' stroke='{INK}' stroke-width='5'/>")
SUN = (f"<circle r='38' fill='#FFD27A' stroke='{INK}' stroke-width='5'/>"
       + "".join(f"<path d='M0 -50 L0 -66' stroke='#FFD27A' stroke-width='8' stroke-linecap='round' transform='rotate({a})'/>" for a in range(0, 360, 45)))
CLOUD = f"<path d='M-60 20 Q-70 -10 -40 -16 Q-30 -46 0 -40 Q30 -56 46 -24 Q74 -20 66 20 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
QMARK = f"<text x='0' y='30' text-anchor='middle' {FONT} font-size='110' fill='#FFD27A' stroke='{INK}' stroke-width='4'>?</text>"
BILLBOARD = (f"<rect x='40' y='300' width='460' height='220' rx='10' fill='#F4F1FF' stroke='{INK}' stroke-width='8'/>"
             f"<text x='270' y='390' text-anchor='middle' {FONT} font-size='36' fill='{INK}'>THIS SODA IS</text>"
             f"<text x='270' y='460' text-anchor='middle' {FONT} font-size='44' fill='#FF6B6B'>MOSTLY SUGAR</text>"
             f"<rect x='150' y='520' width='20' height='300' fill='#7A748C' stroke='{INK}' stroke-width='5'/>"
             f"<rect x='370' y='520' width='20' height='300' fill='#7A748C' stroke='{INK}' stroke-width='5'/>")
CAN = (f"<rect x='-40' y='-80' width='80' height='160' rx='14' fill='#FF6B6B' stroke='{INK}' stroke-width='6'/>"
       f"<rect x='-40' y='-30' width='80' height='50' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
       f"<text x='0' y='4' text-anchor='middle' {FONT} font-size='22' fill='{INK}'>SODA</text>"
       f"<rect x='-28' y='-92' width='56' height='14' rx='5' fill='#C9C4D8' stroke='{INK}' stroke-width='4'/>")
MACHINE = (f"<rect x='-150' y='-90' width='300' height='180' rx='14' fill='#3A3350' stroke='{INK}' stroke-width='7'/>"
           f"<rect x='-130' y='-70' width='260' height='110' rx='6' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
           f"<path d='M-124 -10 L-100 -10 L-90 -40 L-78 24 L-64 -50 L-50 30 L-36 -20 L-20 -10 L0 -10 L10 -44 L24 30 L38 -54 L52 20 L66 -10 L124 -10' "
           f"stroke='#FF6B6B' stroke-width='5' fill='none' stroke-linejoin='round'/>"
           f"<circle cx='-100' cy='66' r='10' fill='#C8FF4D' stroke='{INK}' stroke-width='4'/>"
           f"<circle cx='-70' cy='66' r='10' fill='#FFD27A' stroke='{INK}' stroke-width='4'/>")
BIN = (f"<path d='M-70 -80 L70 -80 L56 90 L-56 90 Z' fill='#7A748C' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
       f"<rect x='-82' y='-96' width='164' height='20' rx='6' fill='#5E5870' stroke='{INK}' stroke-width='6'/>"
       f"<path d='M-30 -50 L-24 70 M0 -50 L0 70 M30 -50 L24 70' stroke='{INK}' stroke-width='5' opacity='0.5'/>")
HEART = f"<path d='M0 40 L-60 -10 Q-90 -50 -50 -70 Q-20 -80 0 -50 Q20 -80 50 -70 Q90 -50 60 -10 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
DROP = f"<path d='M0 -30 Q22 0 16 14 Q0 30 -16 14 Q-22 0 0 -30 Z' fill='#7FD1FF' stroke='{INK}' stroke-width='5'/>"
COIN = (f"<circle r='90' fill='#FFD27A' stroke='{INK}' stroke-width='8'/>"
        f"<circle r='70' fill='none' stroke='#C9A24C' stroke-width='6'/>"
        f"<text x='0' y='24' text-anchor='middle' {FONT} font-size='70' fill='#C9A24C'>?</text>")
CAKEFACE = (f"<rect x='-130' y='-40' width='260' height='110' rx='14' fill='#FF8FA3' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-140' y='70' width='280' height='16' rx='6' fill='#C9C4D8' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='0' cy='-110' r='70' fill='#F4F1FF' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='-24' cy='-118' r='9' fill='{INK}'/><circle cx='24' cy='-118' r='9' fill='{INK}'/>"
            f"<path d='M-30 -88 Q0 -62 30 -88' stroke='{INK}' stroke-width='7' fill='none' stroke-linecap='round'/>"
            f"<path d='M-70 -40 Q-40 -10 -10 -40 Q20 -10 50 -40 Q80 -10 110 -40' stroke='#F4F1FF' stroke-width='10' fill='none'/>"
            + "".join(f"<rect x='{x-6}' y='-214' width='12' height='40' fill='#7FD1FF' stroke='{INK}' stroke-width='4'/>"
                      f"<path d='M{x} -236 Q{x+10} -222 {x} -212 Q{x-10} -222 {x} -236 Z' fill='#FFB547' stroke='{INK}' stroke-width='3'/>" for x in (-40, 0, 40)))
BANNER = (f"<path d='M40 300 Q270 360 500 300' stroke='{INK}' stroke-width='4' fill='none'/>"
          + "".join(f"<path d='M{60 + i*44} {306 + (i-5)**2*-1.2 + 30} l18 34 l18 -34 Z' fill='{['#FF6B6B','#FFD27A','#C8FF4D','#7FD1FF','#9B7BFF'][i%5]}' stroke='{INK}' stroke-width='3'/>" for i in range(10)))
PARTYROOM = (f"<rect x='330' y='640' width='170' height='16' fill='#8A6A2C' stroke='{INK}' stroke-width='5'/>"
             f"<rect x='350' y='656' width='14' height='150' fill='#8A6A2C' stroke='{INK}' stroke-width='4'/>"
             f"<rect x='466' y='656' width='14' height='150' fill='#8A6A2C' stroke='{INK}' stroke-width='4'/>")


def hero(x, y, scale, aid="hero", **kw):
    a = {"id": aid, "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def extra(aid, x, y, scale, shirt, **kw):
    a = {"id": aid, "char": "extra", "shirt": shirt, "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#FFD27A", size=74, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def pop_in(oid, x, y, svg, at, **kw):
    o = {"id": oid, "x": x, "y": y, "svg": svg, "opacity": 0, "scale": 0.4,
         "keys": [{"at": at, "opacity": 1, "scale": kw.pop("scale", 1.0), "dur": 0.25, "ease": "back"}]}
    o.update(kw)
    return o


def globe_scene(sid, last=False, **kw):
    objs = [{"id": "gl" + sid, "x": 270, "y": 640, "scale": 1.15, "svg": GLOBE, "anim": {"spin": 22}}]
    words = [("NICE HAIR!", 120, 500, "#F4F1FF"), ("I'M FINE", 430, 540, "#F4F1FF"), ("LOVE IT!", 110, 820, "#F4F1FF"), ("ON MY WAY", 430, 800, "#F4F1FF")]
    for i, (w, x, y, c) in enumerate(words):
        objs.append({"id": f"b{sid}{i}", "x": x, "y": y, "scale": 0.62, "svg": bubble(w, c, w=250, size=36),
                     "anim": {"bob": 8, "sway": 4, "period": 1.0 + i * 0.17}, "front": True})
    if last:
        objs.append(pop_in("lie" + sid, 270, 560, bubble("WOW, NO IDEA!", "#FF6B6B", w=330, size=38, tcol="#F4F1FF"),
                           "you just told", scale=1.0, front=True, anim={"pulse": 0.06, "period": 0.6}))
    s = {"bg": "void", "camera": "static",
         "fx": [{"type": "rays", "x": 270, "y": 640, "spin": 8, "opacity": 0.14, "color": "#7FD1FF"}, "stars"],
         "objects": objs}
    s.update(kw)
    return s


scenes = [
    # 1 talking globe, title
    globe_scene("1", transition="none", cam_start={"zoom": 1.35, "cx": 270, "cy": 640},
                cam=[{"at": 0, "zoom": 1.0, "cx": 270, "cy": 600, "dur": 2.4, "ease": "out"}]),
    # 2 busy street, everyone; "or so you think"
    {"start": "Every single person", "bg": "city_day", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.4, "y0": 120}],
     "objects": [pop_in("q2", 120, 520, QMARK, "or so you think", scale=0.9, anim={"bob": 8, "period": 0.8}, front=True)],
     "actors": [extra("e2a", 520, 815, 0.95, "#FF8FA3", flip=True, keys=[{"at": 0.0, "x": 300, "dur": 4, "cycle": "walk"}]),
                extra("e2b", 380, 815, 1.0, "#FFD27A", flip=True, keys=[{"at": 0.0, "x": 200, "dur": 4, "cycle": "walk"}]),
                extra("e2c", 600, 815, 0.9, "#7BD88F", flip=True, keys=[{"at": 0.0, "x": 420, "dur": 4, "cycle": "walk"}]),
                hero(120, 815, 1.05, pose="idle", face="neutral",
                     keys=[{"at": "or so you think", "face": "smug", "look": 1, "dur": 0.15}])]},
    # 3 breakfast verdict
    {"start": "At breakfast", "bg": "warm_interior", "props": KITCHEN, "camera": "drift", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "pc3", "x": 270, "y": 540, "svg": PANCAKES, "anim": {"bob": 3, "period": 1.2}},
                 {"id": "fork", "x": 380, "y": 600, "svg": f"<path d='M0 -40 L0 40 M-10 -40 L-10 -18 M10 -40 L10 -18' stroke='#C9C4D8' stroke-width='6' stroke-linecap='round'/>",
                  "keys": [{"at": 0, "attach": "mom.hand", "dx": 0, "dy": -20}]}],
     "actors": [hero(130, 812, 1.15, pose="hold", face="happy",
                     keys=[{"at": "honestly terrible", "pose": "slump", "face": "shocked", "dur": 0.12}]),
                {"id": "mom", "char": "mom", "x": 400, "y": 812, "scale": 1.25, "flip": True, "pose": "think", "face": "neutral",
                 "keys": [{"at": "these are", "face": "bored", "dur": 0.2},
                          {"at": "honestly terrible", "pose": "shrug", "face": "sad", "dur": 0.15}]}]},
    # 4 two lies a day
    {"start": "On average", "bg": "space", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.2, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 620, "r": 80, "period": 1.1, "color": "#FFD27A"}],
     "objects": [pop_in("b4a", 210, 600, bubble("NICE HAIRCUT!", w=300, size=36), "mostly tiny", scale=1.0, anim={"bob": 8, "period": 1.1}),
                 pop_in("b4b", 330, 740, bubble("I LOVE IT!", w=250, size=36), "like nice haircut", scale=1.0, anim={"bob": 8, "period": 1.3})]},
    # 5 the world can't say anything false
    {"start": "Now nobody", "bg": "earth_orbit", "camera": "pull", "transition": "flash",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 820, "r": 120, "period": 1.0, "color": "#C8FF4D"}],
     "objects": [pop_in("x5", 270, 560, CROSS, "Now nobody", scale=1.4, anim={"pulse": 0.06, "period": 0.5})]},
    # 6 weatherman
    {"start": "On the news", "bg": "future_city", "props": TV, "camera": "push", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 460, "spin": 6, "opacity": 0.1}],
     "objects": [{"id": "sun6", "x": 380, "y": 400, "scale": 0.9, "svg": SUN, "anim": {"spin": 30}},
                 {"id": "cl6", "x": 400, "y": 470, "scale": 0.8, "svg": CLOUD, "anim": {"drift": [-14, 0], "bob": 4, "period": 1.5}, "front": True},
                 pop_in("q6", 410, 430, QMARK, "it's a guess", scale=0.8, anim={"bob": 6, "period": 0.7}, front=True)],
     "actors": [{"id": "wx", "char": "drlee", "x": 150, "y": 555, "scale": 0.85, "pose": "point", "face": "focused", "shadow": False,
                 "keys": [{"at": "stares into the camera", "pose": "idle", "face": "neutral", "look": 1, "dur": 0.2},
                          {"at": "it's a guess", "pose": "shrug", "face": "bored", "dur": 0.15}]}]},
    # 7 honest billboard
    {"start": "Ads shrink", "bg": "city_day", "props": "<g transform='translate(0 150)'>" + BILLBOARD + "</g>", "camera": "tilt_up", "from_y": 760, "to_y": 560, "zoom": 1.15, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.5, "y0": 100}],
     "objects": [{"id": "can7", "x": 440, "y": 760, "scale": 1.0, "svg": CAN, "rot": 10, "anim": {"sway": 8, "bob": 6, "period": 0.9}, "front": True}]},
    # 8 lie detector into the bin
    {"start": "Police throw out", "bg": "night_city", "camera": "drift", "transition": "cut",
     "fx": ["stars"],
     "objects": [{"id": "bin8", "x": 400, "y": 720, "svg": BIN},
                 {"id": "m8", "x": 200, "y": 520, "scale": 0.9, "svg": MACHINE, "anim": {"sway": 2, "period": 0.3},
                  "keys": [{"at": "lie detectors", "x": 400, "y": 640, "rot": 160, "scale": 0.4, "dur": 0.7, "arc": 140, "ease": "in", "sfx": "thud", "stop_anim": True},
                           {"at": "lie detectors+0.75", "opacity": 0, "dur": 0.1}]}]},
    # 9 only sweat and a racing heart
    {"start": "which is funny", "bg": "lab", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.25, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 90, "period": 0.45, "color": "#FF6B6B"}],
     "objects": [{"id": "m9", "x": 270, "y": 560, "scale": 0.9, "svg": MACHINE, "anim": {"sway": 1, "period": 0.2}},
                 pop_in("dr9", 140, 760, DROP, "only sweat", scale=1.5, anim={"bob": 10, "period": 0.7}),
                 pop_in("ht9", 370, 760, HEART, "a racing heart", scale=1.1, anim={"pulse": 0.14, "period": 0.35})]},
    # 10 the wild part: 54%
    {"start": "And here's the wild part", "bg": "space", "camera": "reveal", "cx": 270, "cy": 600, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "warp", "x": 270, "y": 600, "n": 60, "speed": 1.2}],
     "objects": [{"id": "t10", "x": 150, "y": 680, "scale": 0.8, "svg": bubble("TRUTH?", "#C8FF4D", w=220, size=38), "anim": {"bob": 10, "sway": 5, "period": 0.9}},
                 {"id": "l10", "x": 390, "y": 720, "scale": 0.8, "svg": bubble("LIE?", "#FF6B6B", w=180, size=38, tcol="#F4F1FF"), "anim": {"bob": 10, "sway": 5, "period": 1.1}}]},
    # 11 coin flip
    {"start": "That's a coin flip", "bg": "sky", "camera": "tilt_up", "from_y": 760, "to_y": 480, "transition": "flash",
     "fx": [{"type": "clouds", "speed": 1.6, "opacity": 0.6, "y0": 140}],
     "objects": [{"id": "coin", "x": 270, "y": 820, "svg": COIN, "anim": {"spin": 720},
                  "keys": [{"at": "That's a coin flip", "y": 520, "dur": 0.6, "ease": "out"},
                           {"at": "That's a coin flip+0.7", "y": 600, "dur": 0.8, "ease": "inout"}]}]},
    # 12 Mia blurts it out
    {"start": "Your best friend Mia", "bg": "day_park", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5, "y0": 120}],
     "actors": [hero(60, 815, 1.15, pose="walk_a", face="happy",
                     keys=[{"at": "Your best friend Mia", "x": 170, "dur": 1.4, "cycle": "walk"},
                           {"at": "so you ask", "cycle": None, "pose": "point", "face": "smug", "dur": 0.15},
                           {"at": "throwing you a surprise party", "pose": "idle", "face": "shocked", "dur": 0.12}]),
                {"id": "mia", "char": "mia", "x": 360, "y": 815, "scale": 1.15, "flip": True, "pose": "idle", "face": "happy",
                 "keys": [{"at": "she blurts out", "pose": "facepalm", "face": "worried", "dur": 0.12},
                          {"at": "throwing you a surprise party", "pose": "cheer", "face": "shocked", "dur": 0.12}]}]},
    # 13 cake shaped like your face
    {"start": "with a cake", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.2, "transition": "cut",
     "fx": [{"type": "confetti", "n": 30}, {"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.14, "color": "#FF8FA3"}],
     "objects": [{"id": "ck13", "x": 270, "y": 640, "scale": 1.1, "svg": CAKEFACE, "anim": {"bob": 4, "sway": 3, "period": 1.0}}]},
    # 14 Saturday: surprise!
    {"start": "Saturday comes", "bg": "warm_interior", "props": BANNER + PARTYROOM, "camera": "static", "transition": "cut",
     "fx": [{"type": "dust", "n": 10}],
     "objects": [{"id": "ck14", "x": 415, "y": 610, "scale": 0.42, "svg": CAKEFACE}],
     "actors": [hero(110, 812, 1.1, pose="walk_a", face="neutral",
                     keys=[{"at": "Saturday comes", "x": 170, "dur": 1.0, "cycle": "walk"},
                           {"at": "Everyone jumps out", "cycle": None, "pose": "idle", "face": "neutral", "dur": 0.1}]),
                {"id": "mia", "char": "mia", "x": 300, "y": 812, "scale": 1.05, "flip": True, "pose": "crouch", "face": "happy", "opacity": 0,
                 "keys": [{"at": "Everyone jumps out", "opacity": 1, "pose": "cheer", "lift": 30, "arc": 40, "dur": 0.2}]},
                extra("e14", 440, 812, 1.0, "#FFD27A", flip=True, pose="crouch", face="happy", opacity=0,
                      keys=[{"at": "Everyone jumps out", "opacity": 1, "pose": "cheer", "lift": 30, "arc": 40, "dur": 0.2}])]},
    # 15 closeup: the line
    {"start": "You smile and say", "bg": "warm_interior", "props": BANNER, "camera": "closeup", "focus": "hero", "zoom": 1.6, "transition": "cut",
     "fx": [{"type": "confetti", "n": 24}],
     "actors": [hero(220, 812, 1.2, pose="idle", face="neutral",
                     keys=[{"at": "You smile", "face": "happy", "dur": 0.2},
                           {"at": "wow, I had no idea", "pose": "cheer", "face": "smug", "dur": 0.15}])]},
    # 16 room freezes
    {"start": "The whole room freezes", "bg": "dusk", "props": BANNER, "camera": "pull", "transition": "flash",
     "fx": ["glitch", {"type": "pulse", "x": 270, "y": 640, "r": 60, "period": 0.8, "color": "#FF6B6B"}],
     "actors": [hero(270, 812, 1.1, pose="cheer", face="smug",
                     keys=[{"at": "The whole room freezes+0.3", "pose": "shrug", "face": "worried", "dur": 0.2}]),
                {"id": "mia", "char": "mia", "x": 110, "y": 812, "scale": 1.05, "pose": "idle", "face": "shocked"},
                extra("e16", 430, 812, 1.0, "#FFD27A", flip=True, pose="idle", face="shocked")]},
    # 17 loop: the globe, one lie left
    globe_scene("17", last=True, start="because you just told", transition="zoom"),
]

hud = [
    mtitle(0.05, "Every single person", "FORGOT HOW TO LIE?", small="WHAT IF EVERYONE ON EARTH", size=44, captions=False),
    mtitle("On average", "Now nobody", "2 LIES A DAY", small="THE AVERAGE PERSON", color="#C8FF4D", size=82, top=200),
    mtitle("Now nobody", "On the news", "0 LIES", small="EIGHT BILLION PEOPLE", color="#FF6B6B", size=96),
    {"type": "note", "at": "which is funny", "until": "And here's the wild part", "label": "REAL SCIENCE", "text": "Lie detectors measure stress, not lies."},
    mtitle("only about fifty four", "That's a coin flip", "54%", small="HOW OFTEN WE SPOT A LIE", color="#FFD27A", size=130, top=380),
    mtitle("That's a coin flip", "Your best friend Mia", "COIN FLIP", color="#7FD1FF", size=86),
    mtitle("the last lie on Earth", 999, "THE LAST LIE", small="ON EARTH", color="#FF6B6B", size=72, top=140, captions=False),
]

ep.update({
    "voiceover": "voiceover.wav",
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/unknown.mp3", "at": "And here's the wild part"},
              {"track": "music/find-you.mp3", "at": "Saturday comes"}],
    "music_db_below_voice": 20,
    "thumbnail": "honestly terrible",
    "accent": "#FF6B6B",
    "highlights": {"terrible": "amber", "coin flip": "green", "last lie": "amber"},
    "shakes": [{"at": "honestly terrible", "amp": 12, "dur": 0.45},
               {"at": "Everyone jumps out", "amp": 14, "dur": 0.45}],
    "flashes": [{"at": "Everyone jumps out", "dur": 0.15, "color": "#fff"}],
    "sfx": [{"name": "glitch", "at": "The whole room freezes", "gain": 0.7}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
