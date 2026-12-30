import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"
S = f"stroke='{INK}'"


def O(id, x, y, svg, **kw):
    d = {"id": id, "x": x, "y": y, "svg": svg}
    d.update(kw)
    return d


def A(id, char, x, y, scale=1.0, **kw):
    d = {"id": id, "char": char, "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


# ---------- props ----------
CLOCK_FACE = (f"<circle r='170' fill='#F4F1FF' {S} stroke-width='10'/>"
              f"<circle r='150' fill='none' stroke='#D8D4E8' stroke-width='4'/>"
              + "".join(f"<rect x='-5' y='-150' width='10' height='{28 if i % 3 == 0 else 14}' fill='{INK}' transform='rotate({i*30})'/>" for i in range(12))
              + f"<circle r='14' fill='{INK}'/>")
MIN_HAND = f"<rect x='-6' y='-135' width='12' height='145' rx='6' fill='#FF6B6B' {S} stroke-width='3'/>"
HOUR_HAND = f"<rect x='-8' y='-90' width='16' height='100' rx='8' fill='{INK}'/>"
SMALL_CLOCK = (f"<circle r='48' fill='#F4F1FF' {S} stroke-width='6'/>"
               + "".join(f"<rect x='-2' y='-42' width='4' height='9' fill='{INK}' transform='rotate({i*30})'/>" for i in range(12)))
SMALL_MIN = f"<rect x='-3' y='-38' width='6' height='42' rx='3' fill='#FF6B6B'/>"

KITCHEN = (f"<rect x='40' y='640' width='300' height='18' rx='6' fill='#6B4A3A' {S} stroke-width='5'/>"
           f"<rect x='70' y='658' width='14' height='155' fill='#6B4A3A' {S} stroke-width='4'/><rect x='296' y='658' width='14' height='155' fill='#6B4A3A' {S} stroke-width='4'/>"
           f"<rect x='360' y='520' width='150' height='290' rx='10' fill='#D8D4E8' {S} stroke-width='6'/>"
           f"<path d='M360 620 L510 620' stroke='{INK}' stroke-width='5'/><rect x='372' y='560' width='10' height='40' rx='4' fill='{INK}'/><rect x='372' y='640' width='10' height='60' rx='4' fill='{INK}'/>")
PLATE = f"<ellipse rx='40' ry='10' fill='#F4F1FF' {S} stroke-width='4'/>"
SANDWICH = (f"<path d='M-34 0 L34 0 L28 -12 L-28 -12 Z' fill='#F2C46B' {S} stroke-width='4'/>"
            f"<rect x='-32' y='-18' width='64' height='6' fill='#5BBF6A'/><path d='M-34 -18 L34 -18 L28 -30 L-28 -30 Z' fill='#F2C46B' {S} stroke-width='4'/>")
PHONE = (f"<rect x='-26' y='-46' width='52' height='92' rx='10' fill='{INK}'/><rect x='-20' y='-38' width='40' height='72' rx='4' fill='#7FD1FF'/>")
BIG_PHONE = (f"<rect x='-150' y='-260' width='300' height='520' rx='40' fill='{INK}'/>"
             f"<rect x='-130' y='-225' width='260' height='450' rx='18' fill='#2A2638'/>"
             f"<circle cx='-90' cy='-160' r='26' fill='#FFB547' {S} stroke-width='4'/>"
             f"<text x='-50' y='-150' {FONT} font-size='30' fill='#F4F1FF'>MIA</text>")
BUBBLE = (f"<rect x='-115' y='-40' width='230' height='80' rx='26' fill='#5BE7FF' {S} stroke-width='5'/>"
          f"<text x='0' y='10' text-anchor='middle' {FONT} font-size='21' fill='{INK}'>See you after school!</text>")
MIRROR = (f"<rect x='300' y='420' width='170' height='380' rx='14' fill='#BFF6FF' {S} stroke-width='7'/>"
          f"<path d='M330 460 L380 520 M340 560 L420 650' stroke='#FFFFFF' stroke-width='8' opacity='0.7'/>")
TAPE = (f"<rect x='-22' y='-300' width='44' height='300' fill='#FFD27A' {S} stroke-width='5'/>"
        + "".join(f"<path d='M-22 {-y} L{-6 if y % 50 else 4} {-y}' stroke='{INK}' stroke-width='3'/>" for y in range(20, 300, 25)))
ARROW = f"<path d='M0 0 L-34 -18 L-34 18 Z' fill='#C8FF4D' {S} stroke-width='4'/>"

FRIDGE = (f"<rect x='-120' y='-230' width='240' height='460' rx='18' fill='#F4F1FF' {S} stroke-width='8'/>"
          f"<rect x='-100' y='-210' width='200' height='420' rx='8' fill='#BFF6FF'/>"
          + "".join(f"<rect x='-100' y='{y}' width='200' height='8' fill='#D8D4E8' {S} stroke-width='3'/>" for y in (-110, -10, 90))
          + f"<path d='M120 -230 L190 -200 L190 200 L120 230 Z' fill='#D8D4E8' {S} stroke-width='7' stroke-linejoin='round'/>")
APPLE = f"<circle r='22' fill='#FF6B6B' {S} stroke-width='4'/><path d='M0 -22 L4 -34' stroke='{INK}' stroke-width='4'/>"
MILK = f"<path d='M-18 30 L-18 -18 L0 -34 L18 -18 L18 30 Z' fill='#F4F1FF' {S} stroke-width='4' stroke-linejoin='round'/><rect x='-18' y='-4' width='36' height='16' fill='#5BE7FF'/>"
CARROT = f"<path d='M-30 0 L30 -8 L30 8 Z' fill='#FFB547' {S} stroke-width='4' stroke-linejoin='round'/><path d='M30 0 L44 -12 M30 0 L46 4' stroke='#5BBF6A' stroke-width='5'/>"
BREAD = f"<path d='M-34 14 L-34 -6 Q-34 -26 0 -26 Q34 -26 34 -6 L34 14 Z' fill='#F2C46B' {S} stroke-width='4'/>"
CAKE = (f"<rect x='-70' y='-40' width='140' height='70' rx='8' fill='#FF9EC7' {S} stroke-width='6'/>"
        f"<path d='M-70 -20 Q-52 0 -35 -20 Q-17 0 0 -20 Q17 0 35 -20 Q52 0 70 -20' fill='none' stroke='#F4F1FF' stroke-width='8'/>"
        + "".join(f"<rect x='{x}' y='-74' width='10' height='34' fill='#5BE7FF' {S} stroke-width='3'/><path d='M{x+5} -78 Q{x+12} -88 {x+5} -96 Q{x-2} -88 {x+5} -78' fill='#FFD27A'/>" for x in (-45, -5, 35))
        + f"<ellipse cy='32' rx='90' ry='14' fill='#F4F1FF' {S} stroke-width='4'/>")

CAR = (f"<path d='M-130 0 L-130 -40 Q-120 -60 -80 -62 L-50 -100 L60 -100 L95 -62 Q130 -58 135 -30 L135 0 Z' fill='#FF6B6B' {S} stroke-width='7' stroke-linejoin='round'/>"
       f"<path d='M-38 -92 L-10 -92 L-10 -64 L-60 -64 Z M2 -92 L52 -92 L80 -64 L2 -64 Z' fill='#BFF6FF' {S} stroke-width='4'/>"
       f"<circle cx='-80' cy='2' r='28' fill='{INK}'/><circle cx='-80' cy='2' r='12' fill='#D8D4E8'/>"
       f"<circle cx='85' cy='2' r='28' fill='{INK}'/><circle cx='85' cy='2' r='12' fill='#D8D4E8'/>"
       f"<circle cx='-24' cy='-78' r='12' fill='#F4F1FF' {S} stroke-width='3'/>")
ROAD = (f"<rect x='-20' y='812' width='580' height='160' fill='#5E5A70' {S} stroke-width='6'/>"
        + "".join(f"<rect x='{x}' y='880' width='60' height='10' fill='#FFD27A'/>" for x in range(0, 560, 120)))
LICENCE = (f"<rect x='-90' y='-56' width='180' height='112' rx='12' fill='#C8FF4D' {S} stroke-width='6'/>"
           f"<rect x='-74' y='-38' width='56' height='70' rx='6' fill='#F4F1FF' {S} stroke-width='4'/>"
           + "".join(f"<rect x='-6' y='{y}' width='70' height='9' rx='4' fill='{INK}' opacity='0.6'/>" for y in (-30, -12, 6, 24)))
BEDROOM = (f"<rect x='40' y='700' width='170' height='70' rx='12' fill='#7FD1FF' {S} stroke-width='6'/>"
           f"<rect x='40' y='670' width='60' height='40' rx='10' fill='#F4F1FF' {S} stroke-width='5'/>")

GUMS = (f"<path d='M-230 -40 Q0 -140 230 -40 L230 60 Q0 -20 -230 60 Z' fill='#FF9EC7' {S} stroke-width='8' stroke-linejoin='round'/>")
TOOTH = (f"<path d='M-26 -40 Q-30 20 -18 40 Q-10 46 -4 30 Q0 22 4 30 Q10 46 18 40 Q30 20 26 -40 Q0 -54 -26 -40 Z' fill='#F4F1FF' {S} stroke-width='5' stroke-linejoin='round'/>")
SPARK = f"<path d='M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5 Z' fill='#FFD27A'/>"

HEART = (f"<path d='M0 70 C-120 -10 -130 -110 -60 -120 C-25 -124 -5 -100 0 -80 C5 -100 25 -124 60 -120 C130 -110 120 -10 0 70 Z' fill='#FF6B6B' {S} stroke-width='9' stroke-linejoin='round'/>"
         f"<path d='M-60 -90 Q-90 -80 -88 -50' fill='none' stroke='#FFFFFF' stroke-width='9' stroke-linecap='round' opacity='0.7'/>")
ECG = f"<path d='M-260 0 L-120 0 L-100 -40 L-80 60 L-60 -90 L-40 30 L-20 0 L100 0 L120 -40 L140 60 L160 -90 L180 30 L200 0 L260 0' fill='none' stroke='#C8FF4D' stroke-width='6' stroke-linejoin='round'/>"

BELL = (f"<path d='M-60 30 Q-60 -60 0 -70 Q60 -60 60 30 L76 46 L-76 46 Z' fill='#FFD27A' {S} stroke-width='7' stroke-linejoin='round'/>"
        f"<circle cy='58' r='14' fill='#FFB547' {S} stroke-width='5'/><rect x='-10' y='-96' width='20' height='28' fill='{INK}'/>")
HOUSE_FRONT = (f"<rect x='250' y='420' width='300' height='395' fill='#E8D7B9' {S} stroke-width='7'/>"
               f"<path d='M230 430 L400 320 L570 430 Z' fill='#C9503A' {S} stroke-width='7' stroke-linejoin='round'/>"
               f"<rect x='300' y='560' width='130' height='255' rx='6' fill='#6B4A3A' {S} stroke-width='6'/>"
               f"<rect x='300' y='805' width='160' height='14' fill='#9A98A8' {S} stroke-width='4'/>")
CANE = f"<path d='M0 -6 L0 130 M0 -6 Q0 -26 -18 -26' fill='none' stroke='#6B4A3A' stroke-width='9' stroke-linecap='round'/>"
EMPTY_PLATE = (f"<ellipse rx='70' ry='16' fill='#F4F1FF' {S} stroke-width='5'/>"
               + "".join(f"<circle cx='{x}' cy='{y}' r='4' fill='#FF9EC7'/>" for x, y in ((-20, -4), (10, 2), (30, -6))))
TABLE2 = (f"<rect x='60' y='650' width='260' height='18' rx='6' fill='#6B4A3A' {S} stroke-width='5'/>"
          f"<rect x='90' y='668' width='14' height='145' fill='#6B4A3A'/><rect x='276' y='668' width='14' height='145' fill='#6B4A3A'/>")
CHAIR = (f"<rect x='-40' y='-10' width='80' height='14' rx='4' fill='#C9503A' {S} stroke-width='5'/>"
         f"<rect x='28' y='-110' width='14' height='104' fill='#C9503A' {S} stroke-width='4'/>"
         f"<rect x='-36' y='4' width='10' height='70' fill='#C9503A'/><rect x='28' y='4' width='10' height='70' fill='#C9503A'/>")
HILL = (f"<path d='M-40 960 L-40 760 Q120 680 300 700 Q460 715 600 790 L600 960 Z' fill='#3E7A4E' {S} stroke-width='7'/>"
        f"<path d='M420 712 L420 640 M400 660 L420 640 L440 660' stroke='#2A4A32' stroke-width='10' stroke-linecap='round'/>"
        f"<rect x='440' y='700' width='70' height='60' fill='#E8D7B9' {S} stroke-width='5'/><path d='M432 704 L475 670 L518 704 Z' fill='#C9503A' {S} stroke-width='5'/>")
SUN = f"<circle r='80' fill='#FFB547' opacity='0.95'/><circle r='110' fill='#FFB547' opacity='0.25'/>"

scenes = []

# 1 hook: giant clock, minute hand racing
def clock_scene(start=None):
    sc = {"bg": "void", "camera": "push",
          "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 8, "opacity": 0.14, "color": "#FFD27A"},
                 {"type": "pulse", "x": 270, "y": 600, "r": 200, "period": 1.0, "color": "#FF6B6B"}],
          "objects": [O("cf", 270, 600, CLOCK_FACE),
                      O("hh", 270, 600, HOUR_HAND, anim={"spin": 30}),
                      O("mh", 270, 600, MIN_HAND, anim={"spin": 360})]}
    if start:
        sc.update({"start": start, "transition": "zoom"})
        for o in sc["objects"]:
            o["id"] += "2"
    return sc


scenes.append(clock_scene())
# 2 lunch: twelve, sandwich, phone buzzes
scenes.append({"start": "It starts at lunch", "bg": "warm_interior", "camera": "push", "transition": "cut", "props": KITCHEN,
               "fx": [{"type": "dust", "n": 14, "speed": 0.4}],
               "objects": [O("pl", 200, 634, PLATE), O("sw", 200, 626, SANDWICH),
                           O("ph", 290, 618, PHONE, scale=0.55, rot=90, anim={"sway": 8, "period": 0.12},
                             keys=[{"at": "texts you", "scale": 0.7, "dur": 0.2, "ease": "back", "sfx": "ding"}]),
                           O("wc", 430, 470, SMALL_CLOCK), O("wm", 430, 470, SMALL_MIN, anim={"spin": 40})],
               "actors": [A("hero", "hero", 130, 812, 1.0, pose="sit", face="happy", look=0.3,
                            keys=[{"at": "texts you", "face": "happy", "look": 0.8, "dur": 0.2}])]})
# 3 the text
scenes.append({"start": "See you after school", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.15, "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 520, "r": 180, "period": 1.2, "color": "#5BE7FF"}],
               "objects": [O("bp", 270, 600, BIG_PHONE, anim={"bob": 4, "period": 1.6}),
                           O("bb", 270, 520, BUBBLE, scale=0.2, opacity=0,
                             keys=[{"at": "See you after school", "scale": 1.0, "opacity": 1, "dur": 0.3, "ease": "back", "sfx": "pop"}])]})
# 4 the clock ticks
scenes.append({"start": "Then the kitchen clock", "bg": "warm_interior", "camera": "zoom_in", "cx": 400, "cy": 500, "zoom": 2.2,
               "transition": "zoom", "props": KITCHEN,
               "fx": [{"type": "glitch"}],
               "objects": [O("wc2", 430, 470, SMALL_CLOCK, anim={"sway": 4, "period": 0.2}),
                           O("wm2", 430, 470, SMALL_MIN, anim={"spin": 30},
                             keys=[{"at": "ticks", "rot": 360, "dur": 0.5, "ease": "out", "sfx": "tick"}])]})
# 5 thirteen: growth spurt in the mirror
scenes.append({"start": "You just grew", "bg": "cool_interior", "camera": "drift", "transition": "flash", "props": MIRROR + BEDROOM,
               "fx": [{"type": "dust", "n": 16}],
               "objects": [O("tp", 250, 812, TAPE, scale=0.95),
                           O("ar", 230, 600, ARROW, keys=[{"at": "You just grew", "y": 560, "dur": 0.8, "ease": "out"}], anim={"bob": 3, "period": 0.5})],
               "actors": [A("hero", "hero", 170, 812, 1.0, pose="stand", face="shocked",
                            keys=[{"at": "grew", "scale": 1.15, "dur": 0.6, "ease": "back", "sfx": "boing"},
                                  {"at": "suddenly shorts", "pose": "facepalm", "face": "worried", "dur": 0.2}]),
                          A("mirror", "hero", 390, 790, 0.75, pose="stand", face="shocked", flip=True, opacity=0.55, shadow=False,
                            keys=[{"at": "grew", "scale": 0.86, "dur": 0.6, "ease": "back"},
                                  {"at": "suddenly shorts", "pose": "facepalm", "face": "worried", "dur": 0.2}])]})
# 6 the fridge empties
scenes.append({"start": "You're starving", "bg": "void", "camera": "push", "transition": "cut",
               "fx": [{"type": "rays", "x": 270, "y": 620, "spin": 5, "opacity": 0.12, "color": "#BFF6FF"}],
               "objects": [O("fr", 240, 640, FRIDGE),
                           O("f1", 220, 560, APPLE, keys=[{"at": "So you empty", "x": 80, "y": 300, "rot": 200, "scale": 1.6, "dur": 0.5, "arc": 60, "opacity": 0}]),
                           O("f2", 260, 650, MILK, keys=[{"at": "empty the fridge", "x": 470, "y": 320, "rot": -160, "scale": 1.6, "dur": 0.5, "arc": 60, "opacity": 0}]),
                           O("f3", 230, 740, CARROT, keys=[{"at": "fridge", "x": 60, "y": 420, "rot": 300, "scale": 1.6, "dur": 0.5, "arc": 40, "opacity": 0}]),
                           O("f4", 250, 470, BREAD, keys=[{"at": "Then the cupboard", "x": 450, "y": 260, "rot": 200, "scale": 1.6, "dur": 0.5, "arc": 50, "opacity": 0}]),
                           O("ck", 240, 1100, CAKE, scale=1.3, front=True,
                             keys=[{"at": "Then Mom's", "y": 700, "dur": 0.35, "ease": "back", "sfx": "pop"},
                                   {"at": "end:birthday cake", "scale": 0.1, "opacity": 0, "dur": 0.3, "ease": "in", "sfx": "swish"}])]})
# 7 eighteen: driving test, nineteen by the time you've parked
scenes.append({"start": "One blink later", "bg": "city_day", "camera": "pan_right", "transition": "whip", "whip_dir": "left", "props": ROAD,
               "fx": [{"type": "speedlines", "dir": "left", "speed": 1.2}, {"type": "clouds", "speed": 1.0, "opacity": 0.5}],
               "objects": [O("car", -200, 812, CAR, anim={"bob": 2, "period": 0.25},
                             keys=[{"at": "One blink later", "x": 260, "dur": 1.6, "ease": "out"},
                                   {"at": "and by the time", "x": 300, "dur": 1.0, "ease": "inout"}]),
                           O("lic", 270, 560, LICENCE, scale=0.1, opacity=0, rot=-10,
                             keys=[{"at": "You pass", "scale": 1.0, "opacity": 1, "dur": 0.3, "ease": "back", "sfx": "ding"},
                                   {"at": "and by the time", "opacity": 0, "y": 500, "dur": 0.3}], anim={"bob": 5, "period": 1.0})]})
# 8 hair grows while you tie your shoes
scenes.append({"start": "Hair grows", "bg": "day_park", "camera": "push", "transition": "cut",
               "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.5}, {"type": "dust", "n": 12}],
               "objects": [O("tp2", 380, 815, TAPE, scale=1.0),
                           O("ar2", 360, 790, ARROW, keys=[{"at": "Hair grows", "y": 560, "dur": 3.2, "ease": "linear"}], anim={"bob": 2, "period": 0.4})],
               "actors": [A("hero", "hero", 200, 815, 1.3, pose="crouch", face="focused", look=0.5,
                            keys=[{"at": "hits your shoulders", "face": "shocked", "look": -0.3, "dur": 0.15}])]})
# 9 wisdom teeth
scenes.append({"start": "And wisdom teeth", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.2, "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 160, "period": 1.1, "color": "#F4F1FF"}],
               "objects": [O("gum", 270, 620, GUMS)]
               + [O(f"t{i}", 270 + dx, 640, TOOTH, scale=0.1, opacity=0,
                    keys=[{"at": f"{w}", "y": 590 - abs(dx) * 0.25, "scale": 1.0, "opacity": 1, "dur": 0.25, "ease": "back"}],
                    anim={"bob": 3, "period": 0.6 + i * 0.1})
                  for i, (dx, w) in enumerate(((-160, "wisdom teeth+0.6"), (-60, "between seventeen"), (60, "four brand"), (160, "push through")))]
               + [O("sp", 400, 480, SPARK, anim={"spin": 90, "pulse": 0.3, "period": 0.5}),
                  O("sp2", 130, 500, SPARK, scale=0.7, anim={"spin": -90, "pulse": 0.3, "period": 0.6})]})
# 10 heartbeat
scenes.append({"start": "Your heart beats", "bg": "lab", "camera": "push", "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 220, "period": 0.5, "color": "#FF6B6B"}],
               "objects": [O("ecg", 270, 760, ECG, anim={"drift": [-60, 0]}),
                           O("ht", 270, 580, HEART, anim={"pulse": 0.08, "period": 0.8},
                             keys=[{"at": "Now a whole year", "scale": 1.15, "dur": 0.3}])]})
# 11 the school bell
scenes.append({"start": "Then the school bell", "bg": "cool_interior", "camera": "static", "transition": "flash",
               "fx": [{"type": "pulse", "x": 270, "y": 470, "r": 120, "period": 0.35, "color": "#FFD27A"}],
               "objects": [O("bell", 270, 470, BELL, scale=1.2, anim={"sway": 18, "period": 0.15}, keys=[{"at": "rings", "sfx": "ding"}])],
               "actors": [A("mia", "mia", 80, 812, 1.0, pose="run_a", face="happy",
                            keys=[{"at": "rings", "x": 600, "dur": 1.4, "cycle": "run"}])]})
# 12 Mia at your door
scenes.append({"start": "Mia runs to your door", "bg": "day_park", "camera": "reveal", "focus": "mia", "zoom": 2.0, "transition": "whip", "props": HOUSE_FRONT,
               "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5}],
               "actors": [A("mia", "mia", -60, 815, 1.0, pose="run_a", face="happy", look=0.5,
                            keys=[{"at": "Mia runs", "x": 170, "dur": 0.9, "cycle": "run"},
                                  {"at": "and politely asks", "cycle": None, "pose": "wave", "face": "happy", "dur": 0.2},
                                  {"at": "You are her friend", "face": "shocked", "pose": "stand", "dur": 0.15}]),
                          A("hero", "hero", 370, 815, 1.45, pose="idle", face="neutral", flip=True,
                            keys=[{"at": "You're fifty-seven", "face": "smug", "pose": "wave", "dur": 0.2},
                                  {"at": "You are her friend", "face": "happy", "pose": "shrug", "dur": 0.2}])]})
# 13 Mom gets home: older than Grandma, offered her chair
scenes.append({"start": "Twenty minutes later", "bg": "warm_interior", "camera": "pan_left", "transition": "cut", "props": TABLE2,
               "fx": [{"type": "dust", "n": 14, "speed": 0.4}],
               "objects": [O("ep", 190, 644, EMPTY_PLATE),
                           O("ch", 410, 812, CHAIR, keys=[{"at": "offers you her chair", "x": 330, "dur": 0.5, "ease": "out", "sfx": "swish"}]),
                           O("cane", 0, 0, CANE, keys=[{"at": 0, "attach": "hero.hand", "dx": 0, "dy": 0}])],
               "actors": [A("hero", "hero", 230, 812, 1.3, pose="tired", face="worried", rot=6),
                          A("mom", "mom", 600, 812, 1.25, pose="walk_a", face="happy", flip=True,
                            keys=[{"at": "Twenty minutes later", "x": 420, "dur": 1.2, "cycle": "walk"},
                                  {"at": "older than Grandma", "cycle": None, "pose": "stand", "face": "shocked", "dur": 0.15},
                                  {"at": "empty cake plate", "look": -0.8, "face": "bored", "dur": 0.3},
                                  {"at": "and offers you", "pose": "point", "face": "happy", "look": 0, "dur": 0.3}])]})
# 14 sunset on the hill: ninety-two, Mia still twelve
scenes.append({"start": "By sunset", "bg": "dusk", "camera": "pull", "transition": "cut", "props": HILL,
               "fx": [{"type": "clouds", "speed": 0.4, "opacity": 0.4}, {"type": "embers", "n": 14, "speed": 0.4, "color": "#FFD27A"}],
               "objects": [O("sun", 300, 480, SUN, keys=[{"at": "By sunset", "y": 640, "dur": 4.5, "ease": "linear"}], anim={"pulse": 0.04, "period": 2.0})],
               "actors": [A("hero", "hero", 230, 700, 0.85, pose="sit", face="happy", look=0.4),
                          A("mia", "mia", 310, 702, 0.7, pose="sit", face="happy", flip=True, look=0.3)]})
# 15 what does a whole life feel like?
scenes.append({"start": "She asks what", "bg": "dusk", "camera": "closeup", "focus": "hero", "zoom": 2.1, "transition": "cut", "props": HILL,
               "fx": [{"type": "embers", "n": 16, "speed": 0.4, "color": "#FFD27A"}],
               "actors": [A("hero", "hero", 230, 700, 1.0, pose="sit", face="neutral", look=0.4,
                            keys=[{"at": "You think about it", "face": "focused", "look": -0.5, "dur": 0.4},
                                  {"at": "a whole year", "face": "smug", "dur": 0.2}]),
                          A("mia", "mia", 320, 702, 0.8, pose="sit", face="happy", flip=True)]})
# 16 loop: the clock again
scenes.append(clock_scene("Mostly haircuts"))

ep.update({
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/a-memory-away.mp3", "at": "By sunset"}],
    "music_db_below_voice": 20,
    "thumbnail": "You are her friend",
    "accent": "#FFD27A",
    "show_ep": False,
    "highlights": {"one afternoon": "amber", "forty-five minutes": "green", "half a tonne": "amber", "nineteen": "green",
                   "wisdom teeth": "green", "hundred thousand": "amber", "fifty-seven": "red", "older than Grandma": "amber",
                   "ninety-two": "amber", "Mostly haircuts": "green"},
    "hud": [
        {"type": "title", "at": 0.05, "until": "It starts at lunch", "small": "WHAT IF YOU AGED", "text": "1 YEAR EVERY MINUTE?", "color": "#FFD27A", "size": 50, "top": 150},
        {"type": "marker", "at": "you're thirteen", "until": "You're starving", "label": "AGE", "text": "13", "color": "#C8FF4D"},
        {"type": "title", "at": "half a tonne", "until": "One blink later", "small": "A TEENAGER EATS", "text": "500+ KG A YEAR", "color": "#FFB547", "size": 64, "captions": True},
        {"type": "marker", "at": "you're nineteen", "until": "Hair grows", "label": "AGE", "text": "19", "color": "#C8FF4D"},
        {"type": "title", "at": "wisdom teeth", "until": "Your heart beats", "small": "ARRIVE AGE 17-25", "text": "WISDOM TEETH", "color": "#F4F1FF", "size": 64, "captions": True},
        {"type": "title", "at": "a hundred thousand", "until": "Then the school bell", "small": "YOUR HEART, EVERY DAY", "text": "100,000 BEATS", "color": "#FF6B6B", "size": 64, "captions": True},
        {"type": "title", "at": "You're fifty-seven", "until": "Twenty minutes later", "small": "MIA: 12", "text": "YOU: 57", "color": "#FF6B6B", "size": 84, "captions": True},
        {"type": "marker", "at": "you're ninety-two", "until": "She asks what", "label": "AGE", "text": "92", "color": "#FFB547"},
        {"type": "title", "at": "Mostly haircuts", "text": "MOSTLY HAIRCUTS.", "color": "#C8FF4D", "size": 60, "top": 170, "sfx": ""},
    ],
    "shakes": [{"at": "you're thirteen", "amp": 10, "dur": 0.4}, {"at": "Mom's birthday cake", "amp": 10, "dur": 0.4, "sfx": "thud"},
               {"at": "You're fifty-seven", "amp": 14, "dur": 0.5}],
    "flashes": [{"at": "you're thirteen", "dur": 0.12, "color": "#fff"}, {"at": "You're fifty-seven", "dur": 0.12, "color": "#fff"}],
    "sfx": [{"name": "heartbeat", "at": "Your heart beats", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
