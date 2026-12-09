import json
import math
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
BCOL = ["#FFD27A", "#9BF6FF", "#C8FF4D", "#FF9EC4", "#B388FF", "#FF8A3D", "#7FB3FF", "#F4F1FF"]
WORDS = ["HELLO", "HOLA", "CIAO", "HALLO", "OLA", "SALUT", "JAMBO", "HEJ", "?!", "...", "HI!", "AHOJ"]


def bubble(c, word=None, w=118, flip=False):
    tail = f"<path d='M{-20 if not flip else 20} 26 L{-34 if not flip else 34} 48 L{-2 if not flip else 2} 28 Z' fill='{c}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
    body = f"<rect x='{-w/2:.0f}' y='-34' width='{w}' height='62' rx='26' fill='{c}' stroke='{INK}' stroke-width='5'/>"
    if word:
        inner = f"<text x='0' y='10' text-anchor='middle' {FONT} font-size='{30 if len(word) < 6 else 25}' fill='{INK}'>{word}</text>"
    else:
        inner = (f"<path d='M{-w/2+18:.0f} -8 Q{-w/4:.0f} -20 0 -8 T{w/2-18:.0f} -8' stroke='{INK}' stroke-width='5' fill='none' stroke-linecap='round'/>"
                 f"<path d='M{-w/2+18:.0f} 10 Q{-w/6:.0f} 0 {w/6:.0f} 10' stroke='{INK}' stroke-width='5' fill='none' stroke-linecap='round'/>")
    return tail + body + inner


EARTH = (f"<circle r='170' fill='#3A6FD8' stroke='{INK}' stroke-width='8'/>"
         f"<path d='M-120 -60 Q-80 -110 -20 -90 Q10 -40 -40 -10 Q-90 10 -120 -60 Z M30 20 Q90 0 120 50 Q100 110 50 100 Q20 60 30 20 Z M-60 80 Q-30 60 -10 100 Q-40 130 -60 80 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='5'/>")
BUS_BACK = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
            f"<rect x='10' y='470' width='520' height='360' rx='26' fill='#FFD27A'/>"
            f"<rect x='34' y='500' width='472' height='170' rx='12' fill='#BFE3FF'/></g>"
            + "".join(f"<path d='M{34 + 118*i} 500 L{34 + 118*i} 670' stroke='{INK}' stroke-width='7'/>" for i in range(1, 4)))
BUS_FRONT = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
             f"<rect x='10' y='690' width='520' height='140' rx='18' fill='#FFC24D'/>"
             f"<rect x='10' y='740' width='520' height='22' fill='#FF8A3D'/></g>")
HUT = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'>"
       f"<rect x='-40' y='-40' width='80' height='60' fill='#C0703D'/><path d='M-56 -36 L0 -90 L56 -36 Z' fill='#E8C27A'/>"
       f"<rect x='-12' y='-10' width='24' height='30' fill='#3A2E44'/></g>")
VALLEY = (f"<path d='M-20 800 Q140 520 270 760 Q400 520 560 800 L560 960 L-20 960 Z' fill='#2E5A44' stroke='{INK}' stroke-width='6'/>"
          f"<path d='M230 960 Q270 820 250 760 Q300 820 320 960 Z' fill='#4FA3E0' stroke='{INK}' stroke-width='4'/>")
PNG = (f"<path d='M-200 -40 Q-150 -90 -60 -70 Q10 -40 60 -60 Q110 -30 150 10 Q200 60 190 90 Q140 60 90 70 Q30 90 -30 60 Q-110 40 -170 30 Q-210 10 -200 -40 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
       f"<path d='M120 -110 Q180 -130 210 -90 Q170 -90 140 -80 Z M190 -40 Q230 -50 240 -10 Q210 -20 190 -40 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='6'/>")
PEAK = (f"<path d='M-150 150 L-40 -120 L10 -60 L40 -100 L150 150 Z' fill='#7E5BD6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-62 -66 L-40 -120 L-16 -86 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>")
WHISTLE = "".join(f"<path d='M{-160 + 80*i} 0 q20 -26 40 0 t40 0' stroke='#9BF6FF' stroke-width='8' fill='none' stroke-linecap='round'/>" for i in range(4))
COMPASS = (f"<circle r='160' fill='#F4F1FF' stroke='{INK}' stroke-width='10'/><circle r='140' fill='none' stroke='#C9C4D9' stroke-width='4'/>"
           + "".join(f"<text x='{118*math.sin(a):.0f}' y='{-118*math.cos(a)+14:.0f}' text-anchor='middle' {FONT} font-size='42' fill='{INK}'>{t}</text>"
                     for t, a in zip("NESW", [0, math.pi/2, math.pi, 3*math.pi/2])))
NEEDLE = (f"<path d='M0 -110 L18 0 L-18 0 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
          f"<path d='M0 110 L18 0 L-18 0 Z' fill='#C9C4D9' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/><circle r='12' fill='{INK}'/>")
MINI_NEEDLE = (f"<circle r='34' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
               f"<path d='M0 -26 L7 0 L-7 0 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='3'/><path d='M0 26 L7 0 L-7 0 Z' fill='#C9C4D9' stroke='{INK}' stroke-width='3'/>"
               f"<text x='0' y='-40' text-anchor='middle' {FONT} font-size='26' fill='#FF6B6B' stroke='{INK}' stroke-width='1.5'>N</text>")
HOUSE = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
         f"<rect x='-90' y='-80' width='180' height='130' fill='#C9A27A'/><path d='M-112 -74 L0 -160 L112 -74 Z' fill='#B54848'/>"
         f"<rect x='-60' y='-50' width='50' height='46' fill='#FFE9A8'/><rect x='18' y='-30' width='44' height='80' fill='#6B4A3A'/></g>")
JET = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
       f"<path d='M-150 0 Q-150 -26 -110 -26 L120 -22 Q170 -14 170 0 Q170 14 120 22 L-110 26 Q-150 26 -150 0 Z' fill='#F4F1FF'/>"
       f"<path d='M-20 -20 L40 -110 L70 -110 L40 -20 Z' fill='#7FB3FF'/><path d='M-20 20 L40 110 L70 110 L40 20 Z' fill='#7FB3FF'/>"
       f"<path d='M-140 -10 L-170 -80 L-140 -80 L-100 -20 Z' fill='#FF6B6B'/>"
       f"<path d='M120 -16 Q150 -12 158 -2 L118 -2 Z' fill='#5B9BFF'/></g>")
CLOCK = (f"<circle r='60' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
         + "".join(f"<path d='M{50*math.cos(a*math.pi/6):.0f} {50*math.sin(a*math.pi/6):.0f} L{42*math.cos(a*math.pi/6):.0f} {42*math.sin(a*math.pi/6):.0f}' stroke='{INK}' stroke-width='4'/>" for a in range(12)))
HAND = f"<path d='M0 6 L0 -44' stroke='#FF6B6B' stroke-width='6' stroke-linecap='round'/><circle r='6' fill='{INK}'/>"
MOON = f"<circle r='40' fill='#FFF6D0' stroke='{INK}' stroke-width='5'/><circle cx='-12' cy='-8' r='7' fill='#E8DDB0'/>"
CHAIR = (f"<g stroke='{INK}' stroke-width='5'><rect x='-40' y='-90' width='14' height='120' fill='#6B4A3A'/>"
         f"<rect x='-40' y='-10' width='84' height='14' fill='#6B4A3A'/><rect x='30' y='4' width='12' height='26' fill='#6B4A3A'/></g>")


def bubbles_around(pfx, n, cx, cy, r, at, step=0.12, words=True, scale=0.8, seed=0):
    out = []
    for i in range(n):
        a = (i * 137.5 + seed * 40) * math.pi / 180
        rr = r * (0.75 + 0.25 * ((i * 7) % 4) / 3)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        w = WORDS[(i + seed) % len(WORDS)] if words and i % 3 != 2 else None
        out.append({"id": f"{pfx}{i}", "x": round(x), "y": round(y), "svg": bubble(BCOL[(i + seed) % 8], w), "scale": 0.0, "opacity": 0,
                    "anim": {"bob": 5, "period": 1.1 + 0.13 * (i % 5)},
                    "keys": [{"at": at if isinstance(at, (int, float)) and step == 0 else (f"{at}+{step*i:.2f}" if isinstance(at, str) else round(at + step * i, 2)),
                              "opacity": 1, "scale": scale, "dur": 0.25, "ease": "back"}]})
    return out


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def extra(i, x, y, scale, shirt, **kw):
    a = {"id": i, "char": "extra", "shirt": shirt, "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def ttl(at, until, text, small=None, color="#FFD27A", size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def earth_scene(pfx, start=None, transition="none", n=12):
    s = {"bg": "earth_orbit", "camera": "push", "transition": transition,
         "fx": ["stars", {"type": "pulse", "x": 270, "y": 600, "r": 190, "period": 1.8, "color": "#9BF6FF"}],
         "objects": [{"id": f"{pfx}e", "x": 270, "y": 560, "svg": EARTH, "scale": 0.95, "anim": {"spin": 18}}]
         + bubbles_around(f"{pfx}b", n, 270, 560, 210, 0.1 if not start else start, step=0.18, seed=1)}
    if start:
        s["start"] = start
    return s


scenes = [
    # 1. Earth spinning, hello bubbles popping up all over it (no hero).
    earth_scene("s1"),
    # 2. The bus: two tourists whisper, you answer in Italian.
    {"start": "Two tourists on the bus", "bg": "city_day", "camera": "drift", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "left", "speed": 1.2, "n": 10}],
     "props": BUS_BACK, "front_props": BUS_FRONT,
     "objects": [{"id": "s2w", "x": 330, "y": 470, "svg": bubble("#FF9EC4", "PSST...", 140), "opacity": 0,
                  "keys": [{"at": "whisper about", "opacity": 1, "dur": 0.2, "ease": "back"}, {"at": "so you answer", "opacity": 0, "dur": 0.2}]},
                 {"id": "s2a", "x": 130, "y": 450, "svg": bubble("#C8FF4D", "GRAZIE!", 150), "opacity": 0, "front": True,
                  "keys": [{"at": "so you answer", "opacity": 1, "scale": 1.15, "dur": 0.2, "ease": "back", "sfx": "pop"}]}],
     "actors": [hero(130, 812, 1.1, pose="idle", face="neutral",
                     keys=[{"at": "about your shoes", "face": "worried", "look": 0.8, "dur": 0.15},
                           {"at": "so you answer", "pose": "point", "face": "smug", "dur": 0.15}]),
                extra("s2t1", 320, 812, 1.05, "#FF6B6B", pose="idle", face="smug", flip=True,
                      keys=[{"at": "in Italian.", "pose": "shrug", "face": "shocked", "dur": 0.12}]),
                extra("s2t2", 420, 812, 1.0, "#3FAE6A", pose="idle", face="happy", flip=True,
                      keys=[{"at": "in Italian.", "face": "shocked", "dur": 0.12}])]},
    # 3. Then it gets weird: a wall of bubbles bursts out of the dark (no hero).
    {"start": "Then it gets weird", "bg": "void", "camera": "pull", "transition": "zoom",
     "fx": ["glitch", {"type": "rays", "x": 270, "y": 600, "spin": 8, "opacity": 0.14, "color": "#B388FF"}],
     "objects": bubbles_around("s3b", 18, 270, 620, 200, "Then it gets weird", step=0.06, seed=3, scale=0.7)},
    # 4. Papua New Guinea, glowing with 800 dots (no hero).
    {"start": "Over eight hundred", "bg": "space", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 620, "transition": "flash",
     "fx": ["stars", {"type": "pulse", "x": 250, "y": 620, "r": 220, "period": 1.4, "color": "#C8FF4D"}],
     "objects": [{"id": "s4m", "x": 260, "y": 620, "svg": PNG, "scale": 1.0, "anim": {"bob": 4, "period": 2.0}}]
     + [{"id": f"s4d{i}", "x": 100 + (i * 53) % 330, "y": 570 + (i * 31) % 80, "svg": f"<circle r='7' fill='{BCOL[i % 8]}' stroke='{INK}' stroke-width='2'/>",
         "opacity": 0, "anim": {"flicker": 0.4, "period": 0.5 + 0.05 * i},
         "keys": [{"at": f"eight hundred+{0.08*i:.2f}", "opacity": 1, "dur": 0.1}]} for i in range(22)]},
    # 5. One valley, two villages, two totally different bubbles; tiny you walking between.
    {"start": "Cross one valley", "bg": "forest", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "clouds", "speed": 0.5, "opacity": 0.4, "y0": 420, "h": 120}],
     "props": VALLEY + f"<g transform='translate(90 655) scale(0.8)'>{HUT}</g><g transform='translate(450 655) scale(0.8)'>{HUT}</g>",
     "objects": [{"id": "s5a", "x": 100, "y": 520, "svg": bubble("#FFD27A", None), "anim": {"bob": 6, "period": 1.0}},
                 {"id": "s5b", "x": 440, "y": 520, "svg": bubble("#9BF6FF", None, flip=True), "opacity": 0, "anim": {"bob": 6, "period": 1.2},
                  "keys": [{"at": "the next village", "opacity": 1, "dur": 0.2, "ease": "back"}]},
                 {"id": "s5q", "x": 270, "y": 600, "svg": f"<text text-anchor='middle' {FONT} font-size='70' fill='#FF6B6B' stroke='{INK}' stroke-width='3'>?!</text>",
                  "opacity": 0, "anim": {"pulse": 0.15, "period": 0.6},
                  "keys": [{"at": "completely different", "opacity": 1, "dur": 0.2}]}],
     "actors": [hero(120, 760, 0.45, pose="walk_a", face="happy",
                     keys=[{"at": "Cross one valley", "x": 250, "y": 762, "dur": 2.5, "cycle": "walk", "ease": "linear"}])]},
    # 6. Canary Islands: whistles flying across the mountains, you whistle back.
    {"start": "In the Canary Islands", "bg": "dusk", "camera": "push", "transition": "zoom",
     "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.4, "y0": 180}],
     "props": f"<g transform='translate(110 690)'>{PEAK}</g><g transform='translate(430 700) scale(0.9)'>{PEAK}</g>",
     "objects": [{"id": "s6w", "x": 150, "y": 470, "svg": WHISTLE, "scale": 0.6, "opacity": 0, "anim": {"pulse": 0.08, "period": 0.5},
                  "keys": [{"at": "talk by whistling", "opacity": 1, "dur": 0.2},
                           {"at": "carries for kilometers", "x": 360, "dur": 2.0, "ease": "linear"},
                           {"at": "so you whistle back", "opacity": 0, "dur": 0.2}]},
                 {"id": "s6r", "x": 340, "y": 470, "svg": WHISTLE, "scale": 0.6, "opacity": 0, "anim": {"pulse": 0.08, "period": 0.5},
                  "keys": [{"at": "so you whistle back", "opacity": 1, "dur": 0.2, "sfx": "ding"},
                           {"at": "so you whistle back+0.3", "x": 160, "dur": 1.6, "ease": "linear"}]}],
     "actors": [extra("s6s", 110, 568, 0.55, "#FF8A3D", pose="cheer", face="happy", shadow=False),
                hero(430, 588, 0.55, pose="idle", face="neutral", flip=True, shadow=False,
                     keys=[{"at": "so you whistle back", "pose": "cheer", "face": "happy", "dur": 0.15}])]},
    # 7. Australia: a giant compass spinning in the desert (no hero).
    {"start": "In one Australian language", "bg": "desert", "camera": "reveal", "cx": 270, "cy": 600, "zoom": 1.8, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 16, "color": "#FFD27A"}, {"type": "rays", "x": 270, "y": 600, "spin": 4, "opacity": 0.16, "color": "#FFD27A"}],
     "objects": [{"id": "s7c", "x": 270, "y": 600, "svg": COMPASS, "scale": 1.1},
                 {"id": "s7n", "x": 270, "y": 600, "svg": NEEDLE, "scale": 1.1, "anim": {"spin": 220}}]},
    # 8. Closeup: a compass needle over your head swings to north and locks.
    {"start": "They say north", "bg": "void", "camera": "push", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 520, "r": 70, "period": 1.0, "color": "#FF6B6B"}],
     "objects": [{"id": "s8n", "x": 270, "y": 520, "svg": MINI_NEEDLE, "scale": 1.3, "rot": 0, "anim": {"spin": 300},
                  "keys": [{"at": "and now your brain", "stop_anim": True, "rot": 0, "dur": 0.3, "ease": "back", "sfx": "click"}]}],
     "actors": [hero(270, 830, 0.95, pose="idle", face="neutral",
                     keys=[{"at": "north, south", "look": -0.6, "dur": 0.2}, {"at": "east and west", "look": 0.6, "dur": 0.2},
                           {"at": "always knows", "pose": "point", "face": "smug", "look": 0, "dur": 0.15}])]},
    # 9. Ten bubbles; four of them fade to grey (no hero).
    {"start": "But around four in ten", "bg": "void", "camera": "pull", "transition": "flash",
     "fx": [{"type": "pulse", "x": 270, "y": 620, "r": 220, "period": 2.2, "color": "#FF6B6B"}, {"type": "dust", "n": 10}],
     "objects": [{"id": f"s9b{i}", "x": 110 + 80 * (i % 5), "y": 560 + 120 * (i // 5), "svg": bubble(BCOL[i % 8], None, 70), "scale": 0.9,
                  "anim": {"bob": 4, "period": 1.0 + 0.1 * i}} for i in range(10)]
     + [{"id": f"s9g{i}", "x": 110 + 80 * (i % 5), "y": 560 + 120 * (i // 5), "svg": bubble("#55506A", None, 70), "scale": 0.9, "opacity": 0,
         "front": True, "anim": {"bob": 4, "period": 1.0 + 0.1 * i},
         "keys": [{"at": f"are endangered+{0.25*j:.2f}", "opacity": 1, "dur": 0.3}]} for j, i in enumerate((1, 3, 6, 8))]},
    # 10. One speaker left: one tiny house in the snowy night, one bubble (no hero).
    {"start": "and some have just one", "bg": "snow", "camera": "reveal", "cx": 270, "cy": 640, "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "snow", "n": 26, "speed": 0.06}, {"type": "pulse", "x": 270, "y": 600, "r": 60, "period": 1.6, "color": "#FFE9A8"}],
     "props": f"<g transform='translate(270 760) scale(0.7)'>{HOUSE}</g>",
     "objects": [{"id": "s10b", "x": 300, "y": 600, "svg": bubble("#FFE9A8", "...", 90), "scale": 0.7, "anim": {"bob": 5, "period": 1.6}}]},
    # 11. You fly: a jet over the clouds (no hero).
    {"start": "So you fly", "bg": "sky", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "clouds", "speed": 1.6, "opacity": 0.6, "y0": 380, "h": 260}, {"type": "speedlines", "dir": "left", "speed": 1.6, "n": 10}],
     "objects": [{"id": "s11j", "x": 140, "y": 560, "svg": JET, "scale": 0.8, "rot": -6, "anim": {"bob": 8, "period": 1.4},
                  "keys": [{"at": "So you fly", "x": 330, "dur": 2.4, "ease": "out"}]}]},
    # 12. The door: you say hello to the old woman.
    {"start": "and say hello", "bg": "warm_interior", "camera": "push", "transition": "zoom",
     "fx": [{"type": "dust", "n": 14, "color": "#FFE9A8", "speed": 0.15}],
     "props": f"<g transform='translate(420 800)'>{CHAIR}</g>",
     "objects": [{"id": "s12h", "x": 170, "y": 470, "svg": bubble("#C8FF4D", "HELLO", 130), "opacity": 0, "front": True,
                  "keys": [{"at": "say hello", "opacity": 1, "dur": 0.2, "ease": "back", "sfx": "pop"}]}],
     "actors": [hero(150, 812, 1.15, pose="walk_a", face="happy",
                     keys=[{"at": "and say hello", "x": 170, "pose": "wave", "dur": 0.3}]),
                extra("s12w", 370, 812, 1.1, "#C9C4D9", pose="idle", face="neutral", flip=True,
                      keys=[{"at": "nobody has spoken", "face": "shocked", "dur": 0.2}])]},
    # 13. Closeup on her: she doesn't cry... she grins.
    {"start": "She doesn't cry", "bg": "warm_interior", "camera": "closeup", "focus": "s13w", "zoom": 2.2, "focus_y": 600, "transition": "cut",
     "fx": [{"type": "rays", "x": 330, "y": 560, "spin": 8, "opacity": 0.12, "color": "#FFD27A"}],
     "actors": [extra("s13w", 330, 812, 1.1, "#C9C4D9", pose="idle", face="sad", flip=True,
                      keys=[{"at": "She doesn't cry+0.5", "face": "happy", "pose": "cheer", "dur": 0.15}])]},
    # 14. Night outside the house: bubbles pour out of the window, the moon crosses (no hero).
    {"start": "She talks for nine hours", "bg": "night_city", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 600, "transition": "whip", "whip_dir": "left",
     "fx": ["stars"],
     "props": f"<g transform='translate(250 770)'>{HOUSE}</g>",
     "objects": [{"id": "s14m", "x": 70, "y": 560, "svg": MOON, "keys": [{"at": "She talks", "x": 470, "y": 560, "arc": 80, "dur": 4.5, "ease": "linear"}]},
                 {"id": "s14c", "x": 430, "y": 690, "svg": CLOCK, "scale": 0.9},
                 {"id": "s14ch", "x": 430, "y": 690, "svg": HAND, "scale": 0.9, "anim": {"spin": 720}}]
     + [{"id": f"s14b{i}", "x": 215, "y": 720, "svg": bubble(BCOL[i % 8], WORDS[(i * 5) % len(WORDS)] if i % 2 else None, 100), "scale": 0.5, "opacity": 0,
         "anim": {"bob": 6, "period": 0.9 + 0.1 * (i % 4)},
         "keys": [{"at": f"She talks+{0.35*i:.2f}", "opacity": 1, "x": 60 + (i * 83) % 340, "y": 500 + (i * 47) % 170, "scale": 0.7, "dur": 0.6, "ease": "out"}]}
        for i in range(12)]},
    # 15. Back to Earth with bubbles everywhere (loop to the opening).
    earth_scene("s15", start="because she has", transition="zoom", n=14),
]

hud = [
    ttl(0.05, "Two tourists", "EVERY LANGUAGE?", small="WHAT IF YOU SPOKE", color="#C8FF4D", size=74, top=150, captions=False),
    ttl("Then it gets weird", "Over eight hundred", "7,000", small="LANGUAGES ON EARTH", color="#FFD27A", size=110),
    ttl("Over eight hundred", "Cross one valley", "800+", small="IN ONE COUNTRY", sub="PAPUA NEW GUINEA", color="#C8FF4D", size=110),
    ttl("nobody says left", "and now your brain", "NO LEFT. NO RIGHT.", sub="ONLY NORTH · SOUTH · EAST · WEST", color="#FF8A3D", size=50, top=150),
    ttl("are endangered", "and some have just", "4 IN 10", small="LANGUAGES ENDANGERED", color="#FF6B6B", size=110),
    ttl("nine hours straight", "because she has", "9 HOURS", small="SHE TALKS FOR", sub="STRAIGHT", color="#9BF6FF", size=110),
]

ep.update({
    "ep": 69,
    "voiceover": "voiceover.wav",
    "accent": "#C8FF4D",
    "show_ep": False,
    "thumbnail": "so you answer them+0.4",
    "highlights": {"every language": "green", "seven thousand": "green", "eight hundred": "green", "whistling": "amber",
                   "left or right": "amber", "four in ten": "amber", "one speaker left": "amber", "nine hours straight": "green",
                   "thirty years of gossip": "green"},
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/home.mp3", "at": "But around four in ten"},
              {"track": "music/syntheticity.mp3", "at": "She doesn't cry"}],
    "music_db_below_voice": 20,
    "shakes": [{"at": "Then it gets weird", "amp": 10, "dur": 0.4}, {"at": "nine hours straight", "amp": 12, "dur": 0.4, "sfx": "thud"}],
    "flashes": [{"at": "Over eight hundred", "dur": 0.15, "color": "#fff"}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
