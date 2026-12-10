import json
import math
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"

RED_GROUND = (f"<path d='M-20 790 Q90 760 200 785 Q330 810 420 775 Q500 755 560 780 L560 960 L-20 960 Z' fill='#B5523A' stroke='{INK}' stroke-width='6'/>"
              f"<path d='M-20 860 Q140 840 300 870 Q430 890 560 860 L560 960 L-20 960 Z' fill='#9A4330'/>"
              f"<ellipse cx='110' cy='830' rx='34' ry='14' fill='#8A3B2A' stroke='{INK}' stroke-width='4'/>"
              f"<ellipse cx='400' cy='815' rx='22' ry='10' fill='#8A3B2A' stroke='{INK}' stroke-width='4'/>")
CRATER = (f"<ellipse cx='270' cy='850' rx='220' ry='46' fill='#8A3B2A' stroke='{INK}' stroke-width='6'/>"
          f"<ellipse cx='270' cy='842' rx='180' ry='30' fill='#6E2F22'/>")
BUTTERSCOTCH = "<rect x='0' y='0' width='540' height='960' fill='#C98B5A'/><rect x='0' y='0' width='540' height='420' fill='#B8784A' opacity='0.6'/>"
NIGHT_SKY = "<rect x='0' y='0' width='540' height='960' fill='#1A1530'/><rect x='0' y='520' width='540' height='300' fill='#3A2440' opacity='0.7'/>"
DOME = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
        f"<path d='M-120 0 A120 110 0 0 1 120 0 Z' fill='#E8E4F2'/>"
        f"<rect x='-130' y='-6' width='260' height='16' rx='6' fill='#C9C4D9'/>"
        f"<path d='M-34 0 L-34 -62 A34 30 0 0 1 34 -62 L34 0 Z' fill='#55506A'/>"
        f"<circle cx='70' cy='-50' r='14' fill='#9BF6FF'/></g>")
ROCKET = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<path d='M0 -110 Q38 -60 36 40 L-36 40 Q-38 -60 0 -110 Z' fill='#F4F1FF'/>"
          f"<circle cx='0' cy='-30' r='14' fill='#7FB3FF'/>"
          f"<path d='M-36 0 L-64 56 L-36 46 Z M36 0 L64 56 L36 46 Z' fill='#FF6B6B'/>"
          f"<path d='M-22 40 L0 100 L22 40 Z' fill='#FFB547'/></g>")
MARS = (f"<circle r='150' fill='#D0603F' stroke='{INK}' stroke-width='8'/>"
        f"<circle cx='-50' cy='-40' r='26' fill='#B5523A' stroke='{INK}' stroke-width='4'/>"
        f"<circle cx='60' cy='30' r='18' fill='#B5523A' stroke='{INK}' stroke-width='4'/>"
        f"<circle cx='-10' cy='80' r='14' fill='#B5523A' stroke='{INK}' stroke-width='4'/>"
        f"<path d='M-150 -10 Q-60 10 20 -10 Q90 -30 150 -6' stroke='#9A4330' stroke-width='10' fill='none'/>")
EARTH = (f"<circle r='170' fill='#3A6FD8' stroke='{INK}' stroke-width='8'/>"
         f"<path d='M-120 -60 Q-80 -110 -20 -90 Q10 -40 -40 -10 Q-90 10 -120 -60 Z M30 20 Q90 0 120 50 Q100 110 50 100 Q20 60 30 20 Z M-60 80 Q-30 60 -10 100 Q-40 130 -60 80 Z' fill='#3FAE6A' stroke='{INK}' stroke-width='5'/>")
STORM = (f"<circle r='154' fill='#7A5236' opacity='0.85'/>"
         f"<path d='M-140 -40 Q-60 -80 20 -50 Q100 -20 140 -60 M-150 30 Q-50 0 40 40 Q110 70 150 20 M-110 100 Q-20 80 90 110' stroke='#A9774E' stroke-width='14' fill='none' stroke-linecap='round'/>")


def screen(lines, color="#C8FF4D", w=360, h=220):
    t = "".join(f"<text x='0' y='{-h/2 + 70 + 52*i:.0f}' text-anchor='middle' {FONT} font-size='40' fill='{color}'>{s}</text>" for i, s in enumerate(lines))
    return (f"<rect x='{-w/2-16:.0f}' y='{-h/2-16:.0f}' width='{w+32}' height='{h+32}' rx='20' fill='#55506A' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='{-w/2:.0f}' y='{-h/2:.0f}' width='{w}' height='{h}' rx='10' fill='#10202A' stroke='{INK}' stroke-width='4'/>" + t)


HELMET = (f"<circle r='170' fill='#F4F1FF' stroke='{INK}' stroke-width='10'/>"
          f"<path d='M-120 -40 Q0 -120 120 -40 Q130 60 0 100 Q-130 60 -120 -40 Z' fill='#2A3A5A' stroke='{INK}' stroke-width='7'/>"
          f"<path d='M-80 -50 Q-40 -80 0 -78' stroke='#9BF6FF' stroke-width='10' fill='none' stroke-linecap='round' opacity='0.8'/>"
          f"<rect x='-60' y='150' width='120' height='40' rx='10' fill='#C9C4D9' stroke='{INK}' stroke-width='7'/>")
CO2 = (f"<circle r='22' fill='#55506A' stroke='{INK}' stroke-width='4'/>"
       f"<circle cx='-38' r='17' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/><circle cx='38' r='17' fill='#FF6B6B' stroke='{INK}' stroke-width='4'/>")
RADIO = (f"<g stroke='{INK}' stroke-width='5'><rect x='-60' y='-36' width='120' height='72' rx='10' fill='#C9C4D9'/>"
         f"<circle cx='-24' cy='0' r='18' fill='#55506A'/><rect x='10' y='-14' width='36' height='10' fill='#C8FF4D'/>"
         f"<path d='M40 -36 L60 -90' stroke-width='6'/></g>")
DESK = f"<rect x='40' y='690' width='300' height='18' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/><rect x='70' y='706' width='14' height='106' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/><rect x='300' y='706' width='14' height='106' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
CLOCK = (f"<circle r='50' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
         + "".join(f"<path d='M{40*math.cos(a*math.pi/6):.0f} {40*math.sin(a*math.pi/6):.0f} L{33*math.cos(a*math.pi/6):.0f} {33*math.sin(a*math.pi/6):.0f}' stroke='{INK}' stroke-width='4'/>" for a in range(12)))
HAND = f"<path d='M0 5 L0 -36' stroke='#FF6B6B' stroke-width='6' stroke-linecap='round'/><circle r='5' fill='{INK}'/>"
WAVE = "".join(f"<path d='M{-120 + 60*i} 0 q15 -22 30 0 t30 0' stroke='#9BF6FF' stroke-width='8' fill='none' stroke-linecap='round'/>" for i in range(4))


def bubble(c, word, w=150):
    return (f"<path d='M-20 26 L-34 48 L-2 28 Z' fill='{c}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<rect x='{-w/2:.0f}' y='-34' width='{w}' height='62' rx='26' fill='{c}' stroke='{INK}' stroke-width='5'/>"
            f"<text x='0' y='10' text-anchor='middle' {FONT} font-size='28' fill='{INK}'>{word}</text>")


SUN_BLUE = (f"<circle r='120' fill='#7FB3FF' opacity='0.25'/><circle r='70' fill='#9BC8FF' opacity='0.45'/>"
            f"<circle r='26' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>")
STAR_BLUE = f"<circle r='16' fill='#7FB3FF' opacity='0.4'/><circle r='7' fill='#DDEBFF' stroke='{INK}' stroke-width='2'/>"
ROCK = f"<path d='M-70 0 Q-60 -50 0 -56 Q60 -50 72 0 Z' fill='#8A3B2A' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
PANEL = (f"<g stroke='{INK}' stroke-width='5'><rect x='-90' y='-50' width='180' height='90' fill='#3A5FD8' transform='skewX(-12)'/>"
         f"<path d='M-60 -50 L-78 40 M-20 -50 L-38 40 M20 -50 L2 40 M60 -50 L42 40' stroke='#9BF6FF' stroke-width='3'/>"
         f"<rect x='-6' y='40' width='12' height='60' fill='#C9C4D9'/></g>")
DUST_COVER = f"<g transform='skewX(-12)'><rect x='-90' y='-50' width='180' height='90' fill='#9A6A44' stroke='{INK}' stroke-width='5'/></g>"
LAMP = (f"<circle r='40' fill='#FFD27A' opacity='0.35'/><rect x='-14' y='-20' width='28' height='40' rx='6' fill='#FFE9A8' stroke='{INK}' stroke-width='5'/>"
        f"<rect x='-18' y='20' width='36' height='10' fill='#55506A' stroke='{INK}' stroke-width='4'/>")
CAKE = (f"<g stroke='{INK}' stroke-width='5'><rect x='-60' y='-30' width='120' height='50' rx='8' fill='#FF9EC4'/>"
        f"<rect x='-60' y='-30' width='120' height='14' rx='6' fill='#F4F1FF'/>"
        + "".join(f"<rect x='{x-4}' y='-58' width='8' height='28' fill='#9BF6FF' stroke-width='3'/>" for x in (-30, 0, 30)) + "</g>")
FLAMES = "".join(f"<path d='M{x} -74 Q{x+8} -64 {x} -58 Q{x-8} -64 {x} -74 Z' fill='#FFB547' stroke='{INK}' stroke-width='2'/>" for x in (-30, 0, 30))
TABLE = f"<rect x='250' y='700' width='220' height='16' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/><rect x='350' y='714' width='16' height='100' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
WINDOW = (f"<rect x='90' y='220' width='360' height='420' rx='180' fill='#0B0A1A' stroke='{INK}' stroke-width='14'/>"
          f"<rect x='90' y='220' width='360' height='420' rx='180' fill='none' stroke='#C9C4D9' stroke-width='6'/>"
          f"<path d='M110 620 Q270 560 430 620 L430 640 L110 640 Z' fill='#B5523A'/>")
WALL = "<rect x='0' y='0' width='540' height='960' fill='#3A3550'/>"
SUN = f"<circle r='40' fill='#FFD27A' stroke='{INK}' stroke-width='6'/>"


def overlay(oid, color, at, op, dur=1.2):
    return {"id": oid, "x": 270, "y": 480, "front": True, "opacity": 0,
            "svg": f"<rect x='-300' y='-520' width='600' height='1040' fill='{color}'/>",
            "keys": [{"at": at, "opacity": op, "dur": dur}]}


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def ttl(at, until, text, small=None, color="#FFD27A", size=100, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def mk(at, until, text, sub=None, color="#FFD27A"):
    d = {"type": "marker", "at": at, "until": until, "label": "DAY", "text": text, "color": color}
    if sub:
        d["sub"] = sub
    return d


def opening(start=None, transition="none", rocket=True, final=False):
    s = {"bg": "mars", "camera": "static" if not final else "pull", "transition": transition,
         "fx": [{"type": "dust", "n": 18, "color": "#E8A07A"}],
         "props": f"<g transform='translate(400 820) scale(0.8)'>{DOME}</g>",
         "objects": [],
         "actors": [hero(150, 822, 0.75, pose="wave" if not final else "idle", face="worried" if not final else "neutral")]}
    if rocket:
        s["objects"].append({"id": "op_r" if not final else "fn_r", "x": 300, "y": 700, "svg": ROCKET, "scale": 0.9,
                             "keys": [{"at": 0.3, "y": 120, "scale": 0.35, "dur": 3.2, "ease": "in"}]})
        s["fx"].append({"type": "embers", "n": 18, "color": "#FFB547"})
    if final:
        s["actors"] = [hero(400, 822, 0.75, pose="walk_a", face="neutral",
                            keys=[{"at": "so you step back out", "x": 220, "dur": 1.8, "cycle": "walk", "ease": "linear"},
                                  {"at": "barely halfway", "cycle": None, "pose": "slump", "face": "sad", "dur": 0.4},
                                  {"at": "halfway there", "pose": "shrug", "face": "determined", "dur": 0.3}])]
    if start:
        s["start"] = start
    return s


scenes = [
    # 1. Mars surface: the rocket lifts off and leaves you behind, waving.
    opening(),
    # 2. Space: the rocket shrinks away from the red planet.
    {"start": "Your crew has to fly home", "bg": "space", "camera": "pull", "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "s2m", "x": 190, "y": 640, "svg": MARS, "scale": 0.9, "anim": {"spin": 6}},
                 {"id": "s2r", "x": 300, "y": 520, "svg": ROCKET, "scale": 0.5, "rot": 60,
                  "keys": [{"at": "Your crew", "x": 480, "y": 330, "scale": 0.12, "dur": 3.5, "ease": "in"}]}]},
    # 3. The last message on a glowing screen.
    {"start": "their last message says", "bg": "void", "camera": "push", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 210, "period": 1.6, "color": "#C8FF4D"}, "glitch"],
     "objects": [{"id": "s3s", "x": 270, "y": 560, "svg": screen(["HOLD ON", "1 YEAR.", "WE'LL BE BACK."], w=380, h=240), "scale": 1.05,
                  "anim": {"flicker": 0.15, "period": 0.4}}]},
    # 4. Butterscotch sky: you step out of the hatch.
    {"start": "So you step out", "bg": "void", "camera": "push", "transition": "zoom",
     "fx": [{"type": "dust", "n": 16, "color": "#F0B890"}],
     "props": BUTTERSCOTCH + RED_GROUND + f"<g transform='translate(380 800)'>{DOME}</g>",
     "actors": [hero(380, 805, 0.9, pose="walk_a", face="neutral",
                     keys=[{"at": "So you step out", "x": 230, "dur": 1.6, "cycle": "walk", "ease": "linear"},
                           {"at": "strangely light", "cycle": None, "pose": "shrug", "face": "shocked", "lift": 18, "dur": 0.4}])]},
    # 5. Earth beside little Mars: 38% gravity.
    {"start": "Gravity here", "bg": "void", "camera": "pull", "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 620, "spin": 5, "opacity": 0.12, "color": "#FF8A3D"}],
     "objects": [{"id": "s5e", "x": 170, "y": 620, "svg": EARTH, "scale": 0.6, "anim": {"spin": 10}},
                 {"id": "s5m", "x": 400, "y": 650, "svg": MARS, "scale": 0.36, "anim": {"spin": 14, "bob": 6, "period": 1.4}}]},
    # 6. One little hop: you fly up (tilt up).
    {"start": "so one little hop", "bg": "space", "camera": "tilt_up", "from_y": 640, "to_y": 420, "zoom": 1.25, "transition": "cut",
     "fx": ["stars", {"type": "dust", "n": 10, "color": "#E8A07A"}],
     "props": RED_GROUND,
     "actors": [hero(270, 800, 0.9, pose="crouch", face="determined", shadow=True,
                     keys=[{"at": "sends you", "pose": "jump", "face": "happy", "lift": 220, "dur": 1.1, "ease": "out", "sfx": "boing"},
                           {"at": "back home", "lift": 0, "pose": "cheer", "dur": 1.0, "ease": "in"}])]},
    # 7. Bouncing across the crater like a kangaroo.
    {"start": "You bounce across", "bg": "mars", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 14, "color": "#E8A07A"}],
     "props": CRATER,
     "actors": [hero(80, 822, 0.7, pose="jump", face="happy",
                     keys=[{"at": "You bounce", "x": 200, "arc": 120, "dur": 0.9},
                           {"at": "You bounce+0.9", "x": 320, "arc": 120, "dur": 0.9},
                           {"at": "You bounce+1.8", "x": 430, "arc": 120, "dur": 0.9, "pose": "cheer"}])]},
    # 8. The helmet, CO2 drifting outside.
    {"start": "And that helmet", "bg": "void", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": [{"type": "dust", "n": 12, "color": "#E8A07A"}],
     "objects": [{"id": "s8h", "x": 270, "y": 560, "svg": HELMET, "scale": 1.0, "anim": {"bob": 6, "period": 2.0}}]
     + [{"id": f"s8c{i}", "x": 80 + (i * 97) % 380, "y": 420 + (i * 71) % 320, "svg": CO2, "scale": 0.7, "opacity": 0, "front": True,
         "anim": {"spin": 20 + 7 * i, "drift": [6 - 3 * (i % 4), -5]},
         "keys": [{"at": f"carbon dioxide+{0.12*i:.2f}", "opacity": 1, "dur": 0.25}]} for i in range(8)]},
    # 9. Inside the base: you on the radio, waiting.
    {"start": "Day ten", "bg": "cool_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 10, "speed": 0.15}],
     "props": DESK,
     "objects": [{"id": "s9r", "x": 250, "y": 660, "svg": RADIO, "scale": 0.9},
                 {"id": "s9c", "x": 400, "y": 470, "svg": CLOCK, "scale": 1.0},
                 {"id": "s9h", "x": 400, "y": 470, "svg": HAND, "scale": 1.0, "anim": {"spin": 360}}],
     "actors": [hero(140, 812, 1.0, pose="idle", face="happy",
                     keys=[{"at": "You call your mom", "pose": "point", "dur": 0.2},
                           {"at": "and wait", "pose": "idle", "face": "bored", "dur": 0.4},
                           {"at": "and wait#2", "pose": "slump", "face": "bored", "dur": 0.5}])]},
    # 10. A radio wave crawling from Mars to Earth.
    {"start": "Radio waves", "bg": "space", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": ["stars"],
     "objects": [{"id": "s10m", "x": 80, "y": 620, "svg": MARS, "scale": 0.32, "anim": {"spin": 8}},
                 {"id": "s10e", "x": 470, "y": 560, "svg": EARTH, "scale": 0.25, "anim": {"spin": 10}},
                 {"id": "s10w", "x": 140, "y": 610, "svg": WAVE, "scale": 0.5, "anim": {"pulse": 0.1, "period": 0.5},
                  "keys": [{"at": "Radio waves", "x": 390, "y": 570, "dur": 5.0, "ease": "linear"}]}]},
    # 11. Hello goes out... reply comes back.
    {"start": "so one hello", "bg": "void", "camera": "drift", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 160, "period": 2.0, "color": "#9BF6FF"}],
     "objects": [{"id": "s11a", "x": 150, "y": 500, "svg": bubble("#C8FF4D", "HI MOM!"), "opacity": 0,
                  "keys": [{"at": "so one hello", "opacity": 1, "dur": 0.2, "ease": "back", "sfx": "pop"}]},
                 {"id": "s11c", "x": 270, "y": 640, "svg": CLOCK, "scale": 1.4},
                 {"id": "s11h", "x": 270, "y": 640, "svg": HAND, "scale": 1.4, "anim": {"spin": 540}},
                 {"id": "s11b", "x": 390, "y": 780, "svg": bubble("#FF9EC4", "HI SWEETIE!", 170), "opacity": 0,
                  "keys": [{"at": "almost forty-five", "opacity": 1, "dur": 0.2, "ease": "back", "sfx": "ding"}]}]},
    # 12. The blue sunset; you sit on a rock.
    {"start": "Day forty", "bg": "void", "camera": "reveal", "cx": 270, "cy": 520, "zoom": 1.8, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 640, "spin": 3, "opacity": 0.12, "color": "#9BC8FF"}],
     "props": BUTTERSCOTCH + f"<rect x='0' y='520' width='540' height='300' fill='#7A6070' opacity='0.5'/>" + RED_GROUND + f"<g transform='translate(170 800)'>{ROCK}</g>",
     "objects": [{"id": "s12s", "x": 330, "y": 620, "svg": SUN_BLUE, "anim": {"pulse": 0.06, "period": 2.4},
                  "keys": [{"at": "Day forty", "y": 700, "dur": 6.0, "ease": "linear"}]},
                 {"id": "s12o", "x": 270, "y": 480, "front": True, "opacity": 0, "svg": "<rect x='-300' y='-520' width='600' height='1040' fill='#5B9BFF'/>",
                  "keys": [{"at": "and it's blue", "opacity": 0.22, "dur": 0.6}]}],
     "actors": [hero(170, 752, 0.6, pose="sit", face="neutral",
                     keys=[{"at": "and it's blue", "face": "shocked", "dur": 0.15}])]},
    # 13. Why: Sun with a blue halo, red dust drifting.
    {"start": "The fine red dust", "bg": "void", "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 30, "color": "#E07A50", "speed": 0.3}, {"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.18, "color": "#7FB3FF"}],
     "objects": [{"id": "s13s", "x": 270, "y": 560, "svg": SUN_BLUE, "scale": 2.0, "anim": {"pulse": 0.08, "period": 1.6}}]},
    # 14. Night over red ground: one bright blue star.
    {"start": "Low on the horizon", "bg": "void", "camera": "zoom_in", "zoom": 1.5, "cx": 380, "cy": 640, "transition": "cut",
     "fx": ["stars"],
     "props": NIGHT_SKY + RED_GROUND,
     "objects": [{"id": "s14s", "x": 380, "y": 640, "svg": STAR_BLUE, "scale": 1.3, "anim": {"pulse": 0.25, "period": 1.2}}],
     "actors": [hero(140, 805, 0.55, pose="idle", face="sad", look=0.6)]},
    # 15. That's Earth.
    {"start": "That's Earth", "bg": "earth_orbit", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.2, "transition": "zoom",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 560, "r": 200, "period": 2.0, "color": "#9BF6FF"}],
     "objects": [{"id": "s15e", "x": 270, "y": 560, "svg": EARTH, "scale": 0.9, "anim": {"spin": 8}}]},
    # 16. Sky goes orange, brown, black.
    {"start": "Day one hundred", "bg": "mars", "camera": "drift", "transition": "cut",
     "fx": [{"type": "dust", "n": 30, "color": "#C08A5A", "speed": 0.5}, {"type": "speedlines", "dir": "left", "n": 8, "speed": 0.8}],
     "props": f"<g transform='translate(300 820) scale(0.8)'>{DOME}</g>",
     "objects": [overlay("s16o", "#E0782E", "turns orange", 0.35, 0.8),
                 overlay("s16b", "#6B4226", "then brown", 0.45, 0.8),
                 overlay("s16k", "#120C10", "almost black", 0.6, 0.8)]},
    # 17. The storm swallows the whole planet.
    {"start": "A dust storm", "bg": "space", "camera": "push", "transition": "flash",
     "fx": ["stars"],
     "objects": [{"id": "s17m", "x": 270, "y": 600, "svg": MARS, "scale": 1.1, "anim": {"spin": 10}},
                 {"id": "s17s", "x": 270, "y": 600, "svg": STORM, "scale": 0.3, "opacity": 0, "anim": {"spin": -18},
                  "keys": [{"at": "rolls in", "scale": 1.1, "opacity": 1, "dur": 2.5, "ease": "out"}]}]},
    # 18. Solar panels vanish under dust.
    {"start": "Your solar panels", "bg": "void", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "n": 14, "speed": 1.6}, {"type": "dust", "n": 30, "color": "#9A6A44", "speed": 0.6}],
     "props": "<rect x='0' y='0' width='540' height='960' fill='#5A3A2A'/>" + RED_GROUND,
     "objects": [{"id": f"s18p{i}", "x": 110 + 160 * i, "y": 700, "svg": PANEL, "scale": 0.8} for i in range(3)]
     + [{"id": f"s18d{i}", "x": 110 + 160 * i, "y": 700, "svg": DUST_COVER, "scale": 0.8, "opacity": 0,
         "keys": [{"at": f"go dark+{0.3*i:.1f}", "opacity": 1, "dur": 0.6}]} for i in range(3)]},
    # 19. Freezing nights, one lamp.
    {"start": "the nights drop", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "snow", "n": 14, "speed": 0.04, "color": "#DDEBFF"}],
     "objects": [{"id": "s19l", "x": 360, "y": 700, "svg": LAMP, "scale": 1.1, "anim": {"flicker": 0.35, "period": 0.7}},
                 overlay("s19o", "#0B1030", 0, 0.45, 0.1)],
     "actors": [hero(240, 812, 1.0, pose="sit", face="worried",
                     keys=[{"at": "you ration", "pose": "hug", "face": "sad", "dur": 0.4}])]},
    # 20. Day 365: party.
    {"start": "Day three hundred", "bg": "cool_interior", "camera": "push", "transition": "zoom",
     "fx": [{"type": "confetti", "n": 30}],
     "props": TABLE,
     "objects": [{"id": "s20c", "x": 360, "y": 672, "svg": CAKE, "scale": 0.9},
                 {"id": "s20f", "x": 360, "y": 672, "svg": FLAMES, "scale": 0.9, "anim": {"flicker": 0.3, "period": 0.3},
                  "keys": [{"at": "blow out the candles+0.3", "opacity": 0, "dur": 0.2, "sfx": "swish"}]}],
     "actors": [hero(170, 812, 1.0, pose="cheer", face="happy",
                     keys=[{"at": "blow out", "pose": "idle", "face": "focused", "dur": 0.2},
                           {"at": "and stand", "pose": "cheer", "face": "happy", "dur": 0.2}])]},
    # 21. Watching for the ship at the window.
    {"start": "and stand at the window", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 460, "transition": "cut",
     "fx": [{"type": "stars", "n": 30}],
     "props": WALL + WINDOW,
     "objects": [{"id": "s21dot", "x": 200, "y": 330, "svg": f"<circle r='5' fill='#F4F1FF'/>", "anim": {"flicker": 0.6, "period": 0.9}}],
     "actors": [hero(270, 830, 1.1, pose="idle", face="happy", look=-0.4)]},
    # 22. The computer beeps.
    {"start": "until the base computer", "bg": "void", "camera": "push", "transition": "flash",
     "fx": [{"type": "alarm", "period": 0.8}, "glitch"],
     "objects": [{"id": "s22s", "x": 270, "y": 560, "svg": screen(["!!", "ONE YEAR =", "A MARS YEAR"], color="#FF6B6B", w=380, h=240), "scale": 1.05,
                  "anim": {"flicker": 0.2, "period": 0.3}}]},
    # 23. Orbit diagram: Earth laps Mars.
    {"start": "They meant a Mars year", "bg": "space", "camera": "pull", "transition": "zoom",
     "fx": [{"type": "stars", "n": 30}],
     "props": (f"<circle cx='270' cy='600' r='120' fill='none' stroke='#7FB3FF' stroke-width='3' stroke-dasharray='8 8'/>"
               f"<circle cx='270' cy='600' r='200' fill='none' stroke='#E07A50' stroke-width='3' stroke-dasharray='8 8'/>"),
     "objects": [{"id": "s23sun", "x": 270, "y": 600, "svg": SUN, "anim": {"pulse": 0.08, "period": 1.2}},
                 {"id": "s23e", "x": 270, "y": 600, "svg": f"<g transform='translate(120 0) scale(0.12)'>{EARTH}</g>", "anim": {"spin": 72}},
                 {"id": "s23m", "x": 270, "y": 600, "svg": f"<g transform='translate(200 0) scale(0.12)'>{MARS}</g>", "anim": {"spin": 38}}]},
    # 24. Echo of the opening: you step back out onto the red dust.
    opening(start="so you step back out", transition="whip", rocket=False, final=True) | {"whip_dir": "right"},
]

hud = [
    ttl(0.05, "Your crew", "STUCK ON MARS?", small="WHAT IF YOU WERE", sub="FOR ONE YEAR", color="#FF8A3D", size=76, top=150, captions=False),
    mk("Day one", "Gravity here", "1"),
    ttl("percent of Earth's", "You bounce", "38%", small="MARS GRAVITY", color="#C8FF4D", size=120),
    mk("Day ten", "You call your mom", "10"),
    ttl("minutes to cross", "Day forty", "22 MIN", small="ONE WAY TO EARTH", color="#9BF6FF", size=110),
    mk("Day forty", "and it's blue", "40"),
    ttl("and it's blue", "Low on the horizon", "BLUE", small="A MARS SUNSET IS", color="#7FB3FF", size=120),
    mk("Day one hundred", "A dust storm", "150", color="#FF8A3D"),
    ttl("minus seventy", "Day three hundred", "-70°C", small="EVERY NIGHT", color="#9BF6FF", size=110),
    mk("Day three hundred", "You throw a party", "365", color="#C8FF4D"),
    ttl("six hundred and", "so you step back", "687 DAYS", small="ONE MARS YEAR", color="#FF6B6B", size=100),
    mk("barely halfway", 999, "365 / 687", sub="HALFWAY", color="#FF8A3D"),
]

ep.update({
    "ep": 70,
    "voiceover": "voiceover.wav",
    "accent": "#FF8A3D",
    "show_ep": False,
    "thumbnail": "and it's blue+0.6",
    "highlights": {"stuck alone on Mars": "amber", "one year": "amber", "thirty-eight percent": "green", "three times higher": "green",
                   "a hundred times thinner": "green", "twenty-two minutes": "green", "it's blue": "green", "That's Earth": "green",
                   "whole planet": "amber", "minus seventy": "amber", "a Mars year": "amber", "six hundred and eighty-seven days": "amber",
                   "barely halfway": "amber"},
    "music": [{"track": "music/the-forest-awakes.mp3", "at": 0},
              {"track": "music/ominosity.mp3", "at": "Day one hundred"},
              {"track": "music/remember.mp3", "at": "They said one year"}],
    "music_db_below_voice": 20,
    "shakes": [{"at": "rolls in", "amp": 14, "dur": 0.6}, {"at": "computer beeps", "amp": 12, "dur": 0.4, "sfx": "buzz"}],
    "flashes": [{"at": "and it's blue", "dur": 0.15, "color": "#BFE3FF"}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
