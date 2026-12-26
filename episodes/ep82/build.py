import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
S = f"stroke='{INK}'"
GOLD, LIME, RED, CYAN, LAVA = "#FFD27A", "#C8FF4D", "#FF6B6B", "#5BE7FF", "#FF8A3D"


def O(id, x, y, svg, **kw):
    d = {"id": id, "x": x, "y": y, "svg": svg}
    d.update(kw)
    return d


def hero(x, y, scale=1.0, **kw):
    d = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "pose": "sit", "face": "neutral", "shadow": False}
    d.update(kw)
    return d


# ---------- props ----------
EARTH = (f"<circle r='120' fill='#2F6FD6' {S} stroke-width='7'/>"
         f"<path d='M-70 -60 Q-30 -90 0 -60 Q20 -30 -20 -10 Q-60 0 -70 -60 Z M30 20 Q80 0 90 50 Q60 90 30 60 Z' fill='#6BCB77' {S} stroke-width='4'/>")
LAVA_EARTH = (f"<circle r='130' fill='#C9402A' {S} stroke-width='7'/>"
              f"<path d='M-90 -40 L-40 -20 L-10 -60 L40 -30 L90 -50 M-100 30 L-50 50 L0 20 L50 60 L100 30 M-30 -100 L-10 -60 M10 20 L-10 110' "
              f"stroke='{GOLD}' stroke-width='9' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
              f"<circle r='130' fill='none' stroke='{LAVA}' stroke-width='18' opacity='0.35'/>")
THEIA = (f"<circle r='60' fill='#B5705A' {S} stroke-width='6'/><circle cx='-18' cy='-14' r='12' fill='#8E5040'/><circle cx='20' cy='18' r='9' fill='#8E5040'/>")
MOON = (f"<circle r='44' fill='#E8E4F4' {S} stroke-width='6'/><circle cx='-12' cy='-10' r='9' fill='#C9C4DA'/><circle cx='14' cy='14' r='7' fill='#C9C4DA'/>")
DEBRIS = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#B5705A' {S} stroke-width='3'/>" for x, y, r in
                 [(-160, -20, 10), (-120, -70, 7), (-60, -110, 9), (20, -120, 6), (90, -100, 10), (150, -50, 8), (170, 20, 6), (130, 80, 9)])
METEOR = (f"<path d='M10 -10 L90 -60' stroke='{GOLD}' stroke-width='16' stroke-linecap='round' opacity='.7'/>"
          f"<circle r='22' fill='#7A5A4A' {S} stroke-width='5'/>")
BIG_ROCK = (f"<path d='M40 -40 L260 -220' stroke='{LAVA}' stroke-width='60' stroke-linecap='round' opacity='.45'/>"
            f"<path d='M30 -30 L200 -170' stroke='{GOLD}' stroke-width='26' stroke-linecap='round' opacity='.8'/>"
            f"<path d='M-60 -20 L-30 -60 L20 -64 L60 -30 L56 20 L20 56 L-30 52 L-64 20 Z' fill='#7A5A4A' {S} stroke-width='7' stroke-linejoin='round'/>"
            f"<circle cx='-14' cy='-10' r='12' fill='#5E4438'/><circle cx='22' cy='18' r='9' fill='#5E4438'/>")
MICROBE = (f"<ellipse rx='18' ry='11' fill='{LIME}' {S} stroke-width='4' opacity='0.9'/><circle cx='-5' cy='-2' r='3' fill='{INK}'/>"
           f"<path d='M18 0 Q28 -6 34 2' {S} stroke-width='3' fill='none'/>")
FISH = (f"<path d='M-30 0 Q0 -26 26 0 Q0 26 -30 0 Z M26 0 L46 -16 L46 16 Z' fill='#5BE7FF' {S} stroke-width='4'/><circle cx='-14' cy='-4' r='4' fill='{INK}'/>")
TRILO = (f"<g stroke='{INK}' stroke-width='4' stroke-linejoin='round'>"
         f"<path d='M-34 0 Q-34 -26 0 -28 Q34 -26 34 0 L30 30 Q0 50 -30 30 Z' fill='#C9A26B'/>"
         f"<path d='M-34 0 Q0 -14 34 0' fill='none'/>"
         f"<path d='M-12 -26 L-12 40 M12 -26 L12 40' fill='none' stroke-width='3'/>"
         f"<path d='M-31 12 L31 12 M-30 24 L30 24' fill='none' stroke-width='3'/>"
         f"<path d='M-14 -28 Q-30 -60 -46 -62 M14 -28 Q30 -60 46 -62' fill='none' stroke-width='3'/></g>"
         f"<circle cx='-20' cy='-12' r='6' fill='#F4F1FF' {S} stroke-width='2'/><circle cx='20' cy='-12' r='6' fill='#F4F1FF' {S} stroke-width='2'/>")
SHELL = (f"<path d='M0 0 m-30 0 a30 30 0 1 1 60 0 a22 22 0 1 1 -44 0 a14 14 0 1 1 28 0' fill='#FFB0C8' {S} stroke-width='4'/>")
JELLY = (f"<path d='M-30 0 Q-30 -36 0 -36 Q30 -36 30 0 Z' fill='#D9B8FF' {S} stroke-width='4' opacity='0.9'/>"
         f"<path d='M-20 0 Q-26 20 -18 40 M0 0 Q6 22 0 44 M20 0 Q14 22 22 40' {S} stroke-width='3' fill='none'/>")
DINO = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round' fill='#4E7A5A'>"
        f"<path d='M-110 0 Q-60 -70 30 -60 Q70 -60 90 -130 Q100 -190 140 -190 Q160 -180 150 -170 Q120 -170 118 -120 Q110 -40 70 0 Z'/>"
        f"<path d='M-110 0 Q-170 -10 -230 20 Q-170 -30 -110 -30 Z'/>"
        f"<rect x='-70' y='-10' width='26' height='70' rx='8'/><rect x='-20' y='-10' width='26' height='70' rx='8'/>"
        f"<rect x='30' y='-10' width='26' height='70' rx='8'/><circle cx='138' cy='-180' r='4' fill='{INK}'/></g>")
TREX = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round' fill='#C9503A'>"
        f"<path d='M-90 -40 Q-20 -90 40 -70 L80 -110 Q120 -120 130 -96 L120 -76 L90 -76 Q70 -40 40 -20 L30 40 L10 40 L4 0 Q-20 4 -40 0 L-46 40 L-66 40 L-66 -4 Q-110 -10 -170 -30 Q-120 -40 -90 -40 Z'/>"
        f"<path d='M56 -50 L70 -36' stroke-width='5'/></g><circle cx='108' cy='-100' r='4' fill='{INK}'/>")
VOLCANO_SMOKE = (f"<g opacity='0.7'><circle cx='120' cy='560' r='70' fill='#5A4A58'/><circle cx='220' cy='520' r='90' fill='#4A3E4E'/>"
                 f"<circle cx='360' cy='560' r='80' fill='#5A4A58'/><circle cx='460' cy='520' r='70' fill='#4A3E4E'/></g>")
BONES = (f"<g stroke='{INK}' stroke-width='4' fill='#F4F1FF'><path d='M-80 0 Q0 -30 80 0' fill='none' stroke='#F4F1FF' stroke-width='10'/>"
         + "".join(f"<rect x='{x}' y='-30' width='8' height='34' rx='4' transform='rotate({(x)/6} {x} 0)'/>" for x in range(-60, 70, 20))
         + "<ellipse cx='100' cy='6' rx='26' ry='16'/></g>")
PYRAMID = (f"<path d='M-110 0 L0 -120 L110 0 Z' fill='#E8C27A' {S} stroke-width='6' stroke-linejoin='round'/>"
           f"<path d='M0 -120 L30 0' {S} stroke-width='4'/>")
CASTLE = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round' fill='#8E8AA0'>"
          f"<rect x='-75' y='-100' width='150' height='100'/>"
          f"<rect x='-95' y='-140' width='40' height='140'/><rect x='55' y='-140' width='40' height='140'/>"
          + "".join(f"<rect x='{-95 + i*12}' y='-152' width='7' height='12'/>" for i in range(3))
          + "".join(f"<rect x='{55 + i*12}' y='-152' width='7' height='12'/>" for i in range(3))
          + f"<path d='M-18 0 L-18 -40 Q0 -60 18 -40 L18 0 Z' fill='#2A2633'/></g>")
ROCKET = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<path d='M0 -110 Q34 -70 30 20 L-30 20 Q-34 -70 0 -110 Z' fill='#F4F1FF'/>"
          f"<path d='M-30 -10 L-56 40 L-30 30 Z M30 -10 L56 40 L30 30 Z' fill='{RED}'/>"
          f"<circle cy='-46' r='14' fill='#7FB3FF'/></g>"
          f"<path d='M-20 24 Q0 110 20 24 Z' fill='#FFB547'/><path d='M-10 24 Q0 70 10 24 Z' fill='#FFE9A8'/>")
PHONE = (f"<rect x='-50' y='-90' width='100' height='180' rx='16' fill='{INK}'/>"
         f"<rect x='-40' y='-76' width='80' height='150' rx='6' fill='#7FD1FF'/><circle cy='-30' r='14' fill='{GOLD}'/>"
         f"<rect x='-26' y='0' width='52' height='10' rx='5' fill='#F4F1FF'/><rect x='-26' y='20' width='36' height='10' rx='5' fill='#F4F1FF'/>")
SEAT = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
        f"<rect x='-70' y='-130' width='140' height='120' rx='26' fill='#C9503A'/>"
        f"<rect x='-90' y='-30' width='180' height='40' rx='16' fill='#E0644A'/>"
        f"<rect x='-100' y='-80' width='30' height='90' rx='12' fill='#A83E2C'/><rect x='70' y='-80' width='30' height='90' rx='12' fill='#A83E2C'/>"
        f"<path d='M-20 10 L-20 50 M20 10 L20 50' stroke-width='8'/><rect x='-50' y='46' width='100' height='12' rx='6' fill='#5A5870'/></g>")
POPCORN = (f"<path d='M-22 -10 L22 -10 L16 34 L-16 34 Z' fill='#F4F1FF' {S} stroke-width='4'/>"
           f"<path d='M-14 -10 L-10 34 M0 -10 L0 34 M14 -10 L10 34' stroke='{RED}' stroke-width='5'/>"
           + "".join(f"<circle cx='{x}' cy='{y}' r='9' fill='#FFF2C0' {S} stroke-width='3'/>" for x, y in [(-14, -16), (0, -22), (14, -16), (-6, -28), (8, -30)]))
PLATE = (f"<ellipse rx='46' ry='14' fill='#F4F1FF' {S} stroke-width='4'/><ellipse cy='-4' rx='26' ry='8' fill='#FFB547' {S} stroke-width='3'/>")
EGG = f"<ellipse rx='46' ry='14' fill='#F4F1FF' {S} stroke-width='4'/><circle cy='-4' r='12' fill='{GOLD}' {S} stroke-width='3'/>"


def clock(r=150, col="#F4F1FF", label=True):
    ticks = "".join(f"<rect x='-4' y='{-r+10}' width='8' height='{22 if a % 90 == 0 else 14}' fill='{INK}' transform='rotate({a})'/>" for a in range(0, 360, 15))
    return (f"<circle r='{r+16}' fill='{GOLD}' opacity='0.18'/><circle r='{r}' fill='{col}' {S} stroke-width='10'/>" + ticks +
            (f"<text x='0' y='{-r+70}' text-anchor='middle' {FONT} font-size='34' fill='{INK}'>24</text>" if label else ""))


HAND_H = f"<rect x='-7' y='-80' width='14' height='88' rx='7' fill='{INK}'/>"
HAND_M = f"<rect x='-4' y='-120' width='8' height='128' rx='4' fill='{RED}'/>"
HUB = f"<circle r='12' fill='{INK}'/>"
RING = f"<circle r='175' fill='none' stroke='{GOLD}' stroke-width='6' stroke-dasharray='10 14' opacity='0.8'/>"


def clock_set(prefix, x, y, k=1.0, spin_m=720, spin_h=60, **kw):
    return [O(prefix + "f", x, y, clock(), scale=k, **kw),
            O(prefix + "h", x, y, HAND_H, scale=k, anim={"spin": spin_h}, **kw),
            O(prefix + "m", x, y, HAND_M, scale=k, anim={"spin": spin_m}, **kw),
            O(prefix + "c", x, y, HUB, scale=k, **kw)]


def ttl(at, until, text, small=None, color=GOLD, size=70, top=170, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def marker(at, until, text, label=None, sub=None, color=GOLD, size=84):
    d = {"type": "marker", "at": at, "until": until, "text": text, "color": color, "size": size}
    if label:
        d["label"] = label
    if sub:
        d["sub"] = sub
    return d


def microbes(prefix, n):
    return [O(f"{prefix}{i}", 70 + (i * 83) % 400, 470 + (i * 61) % 300, MICROBE, scale=0.8 + (i % 3) * 0.25,
              anim={"drift": [((i % 3) - 1) * 6, -4], "bob": 7, "sway": 12, "period": 1.4 + (i % 4) * 0.3}) for i in range(n)]


scenes = []
# 1 hook: Earth spins inside a giant clock ring
HOOK_OBJS = [O("ring1", 270, 560, RING, anim={"spin": 30}),
             O("e1", 270, 560, EARTH, anim={"spin": 40, "pulse": 0.03, "period": 2})]
scenes.append({"bg": "earth_orbit", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.2,
               "fx": ["stars", {"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.12}],
               "objects": HOOK_OBJS})
# 2 front row seat: you float in a cinema seat in orbit with popcorn
scenes.append({"start": "You get a front row seat", "bg": "space", "camera": "pan_right", "transition": "whip",
               "fx": ["stars"],
               "objects": [O("seat2", 200, 700, SEAT, scale=1.0, anim={"bob": 8, "period": 2.4}),
                           O("pop2", 290, 640, POPCORN, front=True, anim={"bob": 8, "period": 2.4}),
                           O("e2", 430, 360, EARTH, scale=0.55, anim={"spin": 20})],
               "actors": [hero(200, 690, 1.1, face="happy", look=0.6,
                               keys=[{"at": "front row seat+0.3", "face": "happy", "pose": "cheer", "dur": 0.2},
                                     {"at": "every second", "pose": "sit", "dur": 0.3}])]})
# 3 every second = 50,000 years: giant clock, hand flying
scenes.append({"start": "every second on the clock", "bg": "void", "camera": "push", "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 160, "period": 1.0, "color": GOLD}],
               "objects": clock_set("c3", 270, 600, 1.15, spin_m=900, spin_h=75)})
# 4 the rule: closeup, determined eyes
scenes.append({"start": "and there's just one rule", "bg": "night_city", "camera": "closeup", "focus": "hero", "zoom": 2.4, "transition": "cut",
               "fx": ["stars", {"type": "pulse", "x": 270, "y": 560, "r": 90, "period": 1.4, "color": RED}],
               "objects": [O("seat4", 270, 760, SEAT, scale=1.2, anim={"bob": 5, "period": 2.4})],
               "actors": [hero(270, 748, 1.3, face="determined",
                               keys=[{"at": "Don't blink", "face": "focused", "look": 0.2, "dur": 0.15, "sfx": "click"}])]})
# 5 midnight: molten Earth, meteors raining
scenes.append({"start": "Midnight", "bg": "space", "camera": "zoom_in", "cx": 270, "cy": 580, "zoom": 1.3, "transition": "flash",
               "fx": ["stars", {"type": "embers", "n": 30, "speed": 1.2, "color": LAVA}],
               "objects": [O("le5", 270, 600, LAVA_EARTH, scale=1.2, anim={"spin": 12, "pulse": 0.04, "period": 1.2})] +
                          [O(f"mt5{i}", 80 + i * 110, 300 + (i % 2) * 80, METEOR, scale=0.7, rot=0,
                             anim={"drift": [60, 110]}) for i in range(4)]})
# 6 Theia hits: impact flash, Moon forms
scenes.append({"start": "Ten minutes in", "bg": "earth_orbit", "camera": "drift", "transition": "cut",
               "fx": ["stars"],
               "objects": [O("le6", 300, 640, LAVA_EARTH, anim={"spin": 10}),
                           O("th6", 40, 360, THEIA, keys=[{"at": "a planet the size of Mars", "x": 200, "y": 540, "dur": 1.6, "ease": "in"},
                                                          {"at": "hit us", "opacity": 0, "scale": 1.6, "dur": 0.25}]),
                           O("db6", 300, 640, DEBRIS, opacity=0, anim={"spin": 50},
                             keys=[{"at": "hit us", "opacity": 1, "scale": 1.3, "dur": 0.4, "ease": "out"},
                                   {"at": "became our Moon", "opacity": 0, "scale": 0.6, "dur": 0.6}]),
                           O("mn6", 140, 380, MOON, opacity=0, scale=0.4,
                             keys=[{"at": "became our Moon", "opacity": 1, "scale": 1.0, "dur": 0.6, "ease": "back", "sfx": "chime"}],
                             anim={"bob": 6, "period": 2})]})
# 7 five a.m.: microbes in a warm sea
scenes.append({"start": "Around five in the morning", "bg": "underwater", "camera": "pan_left", "transition": "zoom",
               "fx": [{"type": "bubbles", "n": 24, "speed": 0.8}],
               "objects": microbes("mc7", 12)})
# 8 waiting: breakfast, lunch, dinner in the seat
scenes.append({"start": "And then you wait", "bg": "lab", "camera": "static", "transition": "cut",
               "fx": [{"type": "dust", "n": 16, "speed": 0.4, "color": GOLD}],
               "objects": [O("seat8", 180, 800, SEAT, scale=1.15)] + clock_set("c8", 400, 470, 0.5, spin_m=1080, spin_h=90) +
                          [O("egg8", 300, 720, EGG, opacity=0, front=True, keys=[{"at": "Breakfast", "opacity": 1, "dur": 0.15, "sfx": "pop"}, {"at": "lunch", "opacity": 0, "dur": 0.1}]),
                           O("pl8", 300, 720, PLATE, opacity=0, front=True, keys=[{"at": "lunch", "opacity": 1, "dur": 0.15, "sfx": "pop"}, {"at": "dinner", "opacity": 0, "dur": 0.1}]),
                           O("pl8b", 300, 720, PLATE + f"<ellipse cy='-8' rx='16' ry='8' fill='{RED}'/>", opacity=0, front=True, keys=[{"at": "dinner", "opacity": 1, "dur": 0.15, "sfx": "pop"}])],
               "actors": [hero(180, 788, 1.2, face="neutral",
                               keys=[{"at": "lunch", "face": "bored", "dur": 0.3},
                                     {"at": "still nothing you could pet", "pose": "slump", "face": "bored", "dur": 0.4}])]})
# 9 eight p.m.: snowball Earth
scenes.append({"start": "Eight at night", "bg": "snow", "camera": "pan_left", "transition": "whip",
               "fx": [{"type": "snow", "n": 70, "speed": 1.4}],
               "props": f"<path d='M0 700 L120 640 L240 690 L360 630 L540 680 L540 960 L0 960 Z' fill='#E8F2FF' {S} stroke-width='6'/>",
               "objects": [O("se9", 270, 470, f"<circle r='120' fill='#E8F2FF' {S} stroke-width='7'/><path d='M-120 0 Q0 22 120 0' stroke='#7FB3FF' stroke-width='14' fill='none' opacity='0.8'/>",
                             scale=0.9, anim={"spin": 12, "bob": 4, "period": 3})]})
# 10 nine p.m.: Cambrian ocean full of animals
scenes.append({"start": "Nine at night", "bg": "underwater", "camera": "pan_right", "transition": "cut",
               "fx": [{"type": "bubbles", "n": 18, "speed": 1.0}, {"type": "rays", "x": 270, "y": 300, "spin": 4, "opacity": 0.1}],
               "objects": [O("tr10", 150, 790, TRILO, scale=1.3, anim={"drift": [18, 0], "bob": 3, "period": 0.6}),
                           O("tr10b", 380, 800, TRILO, scale=0.9, anim={"drift": [-12, 0], "bob": 3, "period": 0.5}),
                           O("jf10", 380, 500, JELLY, scale=1.4, anim={"bob": 20, "period": 2.2}),
                           O("sh10", 260, 780, SHELL, scale=0.8),
                           O("fi10", -40, 610, FISH, scale=1.2, anim={"drift": [90, 0], "sway": 6, "period": 0.5})]})
# 11 eyes getting tired: closeup, drowsy
scenes.append({"start": "Your eyes are getting tired", "bg": "space", "camera": "closeup", "focus": "hero", "zoom": 2.2, "transition": "cut",
               "fx": ["stars"],
               "objects": [O("seat11", 270, 760, SEAT, scale=1.2, anim={"bob": 5, "period": 2.4})],
               "actors": [hero(270, 748, 1.3, face="tired" if False else "bored", look=-0.3,
                               keys=[{"at": "but not yet", "face": "determined", "look": 0.3, "dur": 0.12, "sfx": "click"}])]})
# 12 dinosaurs stomp in
scenes.append({"start": "A quarter to eleven", "bg": "desert", "camera": "static", "transition": "whip",
               "fx": [{"type": "dust", "n": 20, "speed": 0.6, "color": "#E8C27A"}],
               "objects": [O("dn12", 620, 760, DINO, scale=0.9, flip=True, anim={"drift": [-70, 0], "bob": 5, "period": 0.7}),
                           O("tx12", 820, 790, TREX, scale=0.9, anim={"drift": [-85, 0], "bob": 6, "period": 0.5})]})
# 13 they rule for an hour: wide, many dinos, clock ticks
scenes.append({"start": "they rule for almost", "bg": "day_park", "camera": "pull", "transition": "cut",
               "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.6}],
               "objects": [O("dn13", 140, 790, DINO, scale=0.6, anim={"bob": 4, "period": 0.8}),
                           O("tx13", 400, 800, TREX, scale=0.7, anim={"bob": 5, "period": 0.6})] + clock_set("c13", 400, 470, 0.45, spin_m=600, spin_h=50)})
# 14 asteroid incoming
scenes.append({"start": "Twenty to midnight", "bg": "sky", "camera": "drift", "transition": "flash",
               "fx": [{"type": "speedlines", "dir": "left", "speed": 1.8}, {"type": "alarm", "period": 0.8}],
               "objects": [O("ast14", 420, 360, BIG_ROCK, scale=0.8, anim={"spin": 0},
                             keys=[{"at": "ten kilometers wide", "x": 300, "y": 500, "scale": 1.1, "dur": 1.2, "ease": "in"},
                                   {"at": "slams into Mexico", "x": 200, "y": 760, "scale": 1.5, "dur": 0.5, "ease": "in"}])]})
# 15 the giant dinosaurs are gone: dusty dusk, bones
scenes.append({"start": "and the giant dinosaurs are gone", "bg": "dusk", "camera": "push", "transition": "cut",
               "props": VOLCANO_SMOKE,
               "fx": [{"type": "embers", "n": 26, "speed": 0.7, "color": LAVA}, {"type": "dust", "n": 20, "speed": 0.3}],
               "objects": [O("bn15", 260, 790, BONES, scale=1.4)]})
# 16 you almost blinked: closeup shocked
scenes.append({"start": "You almost blinked", "bg": "sky", "camera": "closeup", "focus": "hero", "zoom": 2.3, "transition": "cut",
               "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5}],
               "objects": [O("seat16", 270, 760, SEAT, scale=1.2, anim={"bob": 5, "period": 2.4})],
               "actors": [hero(270, 748, 1.3, face="shocked", look=0.2)]})
# 17 humans walk out
scenes.append({"start": "Six seconds to midnight", "bg": "day_park", "camera": "pan_right", "transition": "zoom",
               "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}],
               "actors": [{"id": "x1", "char": "extra", "shirt": "#C9A26B", "x": -40, "y": 815, "scale": 0.9,
                           "keys": [{"at": "the first humans", "x": 200, "dur": 2.4, "cycle": "walk"}, {"at": "Eyes wide open now", "cycle": None, "pose": "wave", "face": "happy"}]},
                          {"id": "x2", "char": "extra", "shirt": "#8E6A4A", "x": -120, "y": 820, "scale": 0.8,
                           "keys": [{"at": "the first humans", "x": 110, "dur": 2.4, "cycle": "walk"}, {"at": "Eyes wide open now", "cycle": None, "pose": "idle"}]}]})
# 18 eyes wide open: extreme closeup
scenes.append({"start": "Eyes wide open now", "bg": "night_city", "camera": "closeup", "focus": "hero", "zoom": 2.9, "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 80, "period": 0.9, "color": GOLD}],
               "objects": [O("seat18", 270, 760, SEAT, scale=1.2)],
               "actors": [hero(270, 748, 1.3, face="focused", look=0.4)]})
# 19 pyramids, castles, rockets, phones pop in
POPS = [("pyr", 130, 560, PYRAMID, "The pyramids"), ("cas", 400, 560, CASTLE, "castles"),
        ("rkt", 140, 760, ROCKET, "rockets"), ("phn", 400, 740, PHONE, "phones")]
scenes.append({"start": "The pyramids", "bg": "city_day", "camera": "push", "transition": "cut",
               "fx": [{"type": "rays", "x": 270, "y": 640, "spin": 10, "opacity": 0.14}],
               "objects": [O(f"{n}19", x, y, svg, scale=0.2, opacity=0, anim={"bob": 5, "period": 1.2},
                             keys=[{"at": a, "opacity": 1, "scale": 0.9, "dur": 0.2, "ease": "back"}]) for n, x, y, svg, a in POPS] +
                          [O("ppl19", 270, 650, "".join(f"<circle cx='{dx}' cy='0' r='14' fill='{c}' {S} stroke-width='4'/>" for dx, c in [(-60, '#5A6BD5'), (-20, '#FF9AD5'), (20, '#C8FF4D'), (60, '#FFB547')]),
                             opacity=0, keys=[{"at": "everyone you have ever met", "opacity": 1, "scale": 1.3, "dur": 0.25, "ease": "back"}])]})
# 20 last tenth of a second: clock at 11:59:59.9
scenes.append({"start": "all of it fits", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.4, "transition": "cut",
               "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 20, "opacity": 0.16, "color": GOLD}],
               "objects": [O("c20f", 270, 600, clock(), scale=1.1),
                           O("c20h", 270, 600, HAND_H, scale=1.1, rot=-2),
                           O("c20m", 270, 600, HAND_M, scale=1.1, rot=-6, keys=[{"at": "tenth of a second", "rot": -0.5, "dur": 1.5, "ease": "linear"}]),
                           O("c20c", 270, 600, HUB, scale=1.1)]})
# 21 one blink: hero closeup, nose twitch
scenes.append({"start": "About the length of one blink", "bg": "space", "camera": "push", "transition": "cut",
               "fx": ["stars"],
               "objects": [O("seat21", 270, 760, SEAT, scale=1.2, anim={"bob": 5, "period": 2.4}),
                           O("e21", 430, 330, EARTH, scale=0.45, anim={"spin": 30})],
               "actors": [hero(270, 748, 1.3, face="focused",
                               keys=[{"at": "And right then", "face": "worried", "look": -0.2, "dur": 0.2},
                                     {"at": "you sneeze", "pose": "facepalm", "face": "shocked", "dur": 0.1, "sfx": "boing"}])]})
# 22 sneeze -> loop back to the opening Earth-in-a-clock shot
scenes.append({"start": "you sneeze+0.35", "bg": "earth_orbit", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.2, "transition": "flash",
               "fx": ["stars", {"type": "rays", "x": 270, "y": 560, "spin": 8, "opacity": 0.12}],
               "objects": [O("ring22", 270, 560, RING, anim={"spin": 30}),
                           O("e22", 270, 560, EARTH, anim={"spin": 40})]})

hud = [
    ttl(0.05, "You get a front row seat", "WAS ONE DAY?", small="WHAT IF EARTH'S HISTORY", color=GOLD, size=72, top=150),
    ttl("about fifty thousand years", "and there's just one rule", "50,000 YEARS", small="EVERY SECOND =", color=LIME, size=78),
    ttl("Don't blink", "Midnight", "DON'T BLINK.", small="ONE RULE", color=RED, size=90),
    marker("Midnight", "Ten minutes in", "12:00 AM", label="EARTH IS BORN", color=LAVA),
    marker("Around five in the morning", "And then you wait", "5:00 AM", label="FIRST LIFE", color=LIME),
    marker("Eight at night", "Nine at night", "8:00 PM", label="SNOWBALL EARTH", color=CYAN),
    marker("A quarter to eleven", "they rule for almost", "10:45 PM", label="DINOSAURS", color=GOLD),
    ttl("ten kilometers wide", "and the giant dinosaurs", "10 KM ROCK", small="11:40 PM", color=RED, size=84),
    marker("Six seconds to midnight", "Eyes wide open now", "11:59:54", label="FIRST HUMANS", color=GOLD, size=76),
    ttl("the last tenth of a second", "About the length", "0.1 SECONDS", small="ALL OF HUMAN HISTORY", color=GOLD, size=84),
]

ep.update({
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/fate.mp3", "at": "Nine at night"},
              {"track": "music/now-or-never.mp3", "at": "Twenty to midnight"}],
    "music_db_below_voice": 20,
    "thumbnail": "slams into Mexico+0.3",
    "accent": GOLD,
    "highlights": {"fifty thousand years": "green", "tenth of a second": "amber", "don't blink": "red"},
    "shakes": [{"at": "hit us", "amp": 16, "dur": 0.5}, {"at": "slams into Mexico+0.4", "amp": 22, "dur": 0.7},
               {"at": "you sneeze", "amp": 12, "dur": 0.35, "sfx": ""}],
    "flashes": [{"at": "hit us", "dur": 0.15, "color": "#FFE9A8"}, {"at": "slams into Mexico+0.4", "dur": 0.2, "color": "#fff"}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
