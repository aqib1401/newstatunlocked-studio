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


def hero(x, y, scale=1.0, **kw):
    d = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


# ---------- props ----------
ICONS = {
    "fridge": f"<rect x='-14' y='-22' width='28' height='44' rx='4' fill='#F4F1FF' {S} stroke-width='3'/><path d='M-14 -4 L14 -4' {S} stroke-width='3'/><circle cx='-5' cy='-13' r='2.5' fill='{INK}'/><circle cx='5' cy='-13' r='2.5' fill='{INK}'/><path d='M-6 8 Q0 15 6 8' {S} stroke-width='3' fill='none'/>",
    "school": f"<rect x='-20' y='-6' width='40' height='24' fill='#FFB547' {S} stroke-width='3'/><path d='M-24 -6 L0 -22 L24 -6 Z' fill='#C9503A' {S} stroke-width='3'/><rect x='-5' y='6' width='10' height='12' fill='{INK}'/>",
    "test": f"<rect x='-15' y='-20' width='30' height='40' rx='3' fill='#F4F1FF' {S} stroke-width='3'/><text x='0' y='9' text-anchor='middle' {FONT} font-size='24' fill='#FF6B6B'>?</text>",
    "star": "<path d='M0 -18 L5 -6 L18 -6 L8 2 L12 15 L0 7 L-12 15 L-8 2 L-18 -6 L-5 -6 Z' fill='#FFD27A'/>",
    "fish": f"<path d='M-16 0 Q0 -14 14 0 Q0 14 -16 0 Z M14 0 L24 -9 L24 9 Z' fill='#5BE7FF' {S} stroke-width='3'/>",
    "phone": f"<rect x='-11' y='-20' width='22' height='40' rx='4' fill='{INK}'/><rect x='-8' y='-15' width='16' height='28' fill='#7FD1FF'/>",
    "none": "",
}
BCOL = ["#B98CFF", "#7FD1FF", "#FF9AD5", "#C8FF4D", "#FFD27A"]


def bubble(r=40, col="#B98CFF", icon="star"):
    k = r / 40
    return (f"<circle r='{r*1.25}' fill='{col}' opacity='0.18'/><circle r='{r}' fill='{col}' opacity='0.55' {S} stroke-width='{max(2, 5*k):.1f}'/>"
            f"<path d='M{-r*0.55} {-r*0.3} Q{-r*0.45} {-r*0.6} {-r*0.15} {-r*0.7}' stroke='#FFFFFF' stroke-width='{4*k:.1f}' fill='none' stroke-linecap='round' opacity='0.9'/>"
            f"<g transform='scale({k*1.1:.2f})'>{ICONS[icon]}</g>")


def bubbles(prefix, n, x0, y0, spread, rise, at=0, r=(18, 34), icons=("star", "fridge", "school", "test", "fish")):
    out = []
    for i in range(n):
        x = x0 + ((i * 97) % spread) - spread / 2
        y = y0 - (i * 53) % 160
        rr = r[0] + (i * 7) % (r[1] - r[0] + 1)
        out.append(O(f"{prefix}{i}", x, y, bubble(rr, BCOL[i % 5], icons[i % len(icons)]),
                     anim={"drift": [((i % 3) - 1) * 4, -rise], "bob": 6, "period": 1.6 + (i % 4) * 0.3}))
    return out


BED = (f"<rect x='110' y='700' width='330' height='50' rx='10' fill='#F4F1FF' {S} stroke-width='6'/>"
       f"<rect x='100' y='740' width='350' height='40' rx='8' fill='#6B4A3A' {S} stroke-width='6'/>"
       f"<rect x='96' y='640' width='26' height='150' rx='8' fill='#6B4A3A' {S} stroke-width='6'/>"
       f"<rect x='130' y='684' width='80' height='30' rx='14' fill='#FFFFFF' {S} stroke-width='5'/>")
BLANKET = f"<path d='M200 702 L440 702 L440 752 L200 752 Z' fill='#5A6BD5' {S} stroke-width='6' stroke-linejoin='round' opacity='0.95'/>"
WINDOW_NIGHT = (f"<rect x='330' y='420' width='130' height='160' rx='8' fill='#1B1A3A' {S} stroke-width='7'/>"
                f"<path d='M395 420 L395 580 M330 500 L460 500' {S} stroke-width='6'/><circle cx='430' cy='455' r='18' fill='#FFE9A8'/>")
BRAIN = (f"<path d='M-110 30 Q-140 -40 -90 -80 Q-70 -130 -10 -120 Q30 -150 80 -110 Q140 -100 130 -30 Q160 20 110 60 Q90 100 30 90 Q-20 110 -60 80 Q-120 90 -110 30 Z' fill='#FF9AD5' {S} stroke-width='8' stroke-linejoin='round'/>"
         f"<path d='M-70 -60 Q-40 -30 -70 0 M-10 -100 Q10 -60 -20 -30 Q10 0 -10 40 M60 -80 Q40 -40 70 -10 Q50 20 80 50' {S} stroke-width='6' fill='none' stroke-linecap='round'/>")
PADLOCK = (f"<path d='M-34 -10 L-34 -40 Q-34 -76 0 -76 Q34 -76 34 -40 L34 -10' fill='none' {S} stroke-width='12'/>"
           f"<path d='M-34 -10 L-34 -40 Q-34 -76 0 -76 Q34 -76 34 -40 L34 -10' fill='none' stroke='#FFD27A' stroke-width='6'/>"
           f"<rect x='-50' y='-14' width='100' height='80' rx='12' fill='#FFD27A' {S} stroke-width='7'/><circle cy='18' r='10' fill='{INK}'/><rect x='-4' y='18' width='8' height='24' fill='{INK}'/>")
FRIDGE = (f"<rect x='-90' y='-210' width='180' height='420' rx='22' fill='#F4F1FF' {S} stroke-width='9'/>"
          f"<path d='M-90 -60 L90 -60' {S} stroke-width='8'/><rect x='58' y='-170' width='12' height='70' rx='6' fill='#9A98A8' {S} stroke-width='4'/>"
          f"<rect x='58' y='-30' width='12' height='90' rx='6' fill='#9A98A8' {S} stroke-width='4'/>"
          f"<circle cx='-34' cy='-130' r='16' fill='#FFFFFF' {S} stroke-width='6'/><circle cx='34' cy='-130' r='16' fill='#FFFFFF' {S} stroke-width='6'/>"
          f"<circle cx='-30' cy='-126' r='7' fill='{INK}'/><circle cx='38' cy='-126' r='7' fill='{INK}'/>")
FRIDGE_MOUTH = f"<ellipse rx='42' ry='24' fill='{INK}'/><ellipse cy='10' rx='22' ry='9' fill='#FF6B6B'/>"
SCHOOL = (f"<rect x='-150' y='-90' width='300' height='90' fill='#FFB547' {S} stroke-width='7'/>"
          f"<path d='M-170 -90 L0 -170 L170 -90 Z' fill='#C9503A' {S} stroke-width='7' stroke-linejoin='round'/>"
          f"<rect x='-22' y='-56' width='44' height='56' fill='#6B4A3A' {S} stroke-width='5'/>"
          + "".join(f"<rect x='{x}' y='-72' width='34' height='28' fill='#7FD1FF' {S} stroke-width='4'/>" for x in (-130, -84, 50, 96))
          + f"<rect x='-4' y='-230' width='8' height='64' fill='{INK}'/><path d='M4 -230 L50 -216 L4 -202 Z' fill='#FF6B6B' {S} stroke-width='4'/>")
DESK = (f"<rect x='60' y='640' width='420' height='22' rx='6' fill='#6B4A3A' {S} stroke-width='6'/>"
        f"<rect x='90' y='660' width='18' height='150' fill='#6B4A3A' {S} stroke-width='5'/><rect x='432' y='660' width='18' height='150' fill='#6B4A3A' {S} stroke-width='5'/>")
PAPER = (f"<rect x='-70' y='-90' width='140' height='180' rx='6' fill='#F4F1FF' {S} stroke-width='6'/>"
         f"<text x='0' y='-48' text-anchor='middle' {FONT} font-size='26' fill='{INK}'>TEST</text>"
         + "".join(f"<path d='M-48 {y} L48 {y}' stroke='#B8B4C8' stroke-width='5'/>" for y in (-20, 6, 32, 58))
         + f"<text x='40' y='70' text-anchor='middle' {FONT} font-size='60' fill='#FF6B6B'>?</text>")
HOUSE = (f"<rect x='-90' y='-120' width='180' height='120' fill='#F4E3C8' {S} stroke-width='6'/>"
         f"<path d='M-110 -116 L0 -200 L110 -116 Z' fill='#C9503A' {S} stroke-width='6' stroke-linejoin='round'/>"
         f"<rect x='-22' y='-74' width='44' height='74' fill='#6B4A3A' {S} stroke-width='5'/><circle cx='12' cy='-36' r='4' fill='#FFD27A'/>"
         f"<rect x='-72' y='-96' width='36' height='32' fill='#FFE9A8' {S} stroke-width='4'/><rect x='38' y='-96' width='36' height='32' fill='#FFE9A8' {S} stroke-width='4'/>")
CHART = (f"<path d='M70 640 L470 640' stroke='#F4F1FF' stroke-width='5' opacity='0.7'/>"
         f"<path d='M70 560 Q110 700 150 600 Q190 700 230 590 Q270 700 310 580 Q350 700 390 570 Q430 700 470 560' fill='none' stroke='#B98CFF' stroke-width='9' stroke-linecap='round'/>"
         f"<text x='70' y='690' text-anchor='middle' {FONT} font-size='22' fill='#F4F1FF'>11 PM</text>"
         f"<text x='470' y='690' text-anchor='middle' {FONT} font-size='22' fill='#F4F1FF'>7 AM</text>")
CLOCK = (f"<circle r='130' fill='#F4F1FF' {S} stroke-width='10'/>"
         + "".join(f"<rect x='-4' y='-120' width='8' height='22' fill='{INK}' transform='rotate({a})'/>" for a in range(0, 360, 30))
         + f"<circle r='12' fill='{INK}'/>")
HAND_H = f"<rect x='-6' y='-70' width='12' height='76' rx='6' fill='{INK}'/>"
HAND_M = f"<rect x='-4' y='-108' width='8' height='114' rx='4' fill='#FF6B6B'/>"
CHAINS = "".join(f"<rect x='{x}' y='680' width='14' height='90' rx='7' fill='#FFD27A' {S} stroke-width='4' opacity='0.9'/>" for x in (230, 300, 370))
WALL = (f"<rect x='330' y='420' width='210' height='400' fill='#8C88A8' {S} stroke-width='8'/>"
        + "".join(f"<path d='M330 {y} L540 {y}' {S} stroke-width='4'/>" for y in range(470, 820, 50))
        + "".join(f"<path d='M{x} {y} L{x} {y+50}' {S} stroke-width='4'/>" for y in range(420, 820, 100) for x in (390, 480))
        + "".join(f"<path d='M{x} {y} L{x} {y+50}' {S} stroke-width='4'/>" for y in range(470, 820, 100) for x in (435, 520)))
PILLOW = f"<rect x='-60' y='-30' width='120' height='60' rx='26' fill='#FFFFFF' {S} stroke-width='6'/>"
SPEECH = (f"<path d='M-110 -60 L110 -60 Q130 -60 130 -40 L130 30 Q130 50 110 50 L-20 50 L-50 80 L-44 50 L-110 50 Q-130 50 -130 30 L-130 -40 Q-130 -60 -110 -60 Z' fill='#FFFFFF' {S} stroke-width='6'/>"
          f"<text x='0' y='8' text-anchor='middle' {FONT} font-size='34' fill='{INK}'>I'M A PENGUIN</text>")
DOOR = (f"<rect x='-90' y='-260' width='180' height='260' fill='#6B4A3A' {S} stroke-width='8'/>"
        f"<rect x='-66' y='-236' width='132' height='96' rx='6' fill='none' {S} stroke-width='5'/><rect x='-66' y='-120' width='132' height='96' rx='6' fill='none' {S} stroke-width='5'/>"
        f"<circle cx='58' cy='-130' r='10' fill='#FFD27A' {S} stroke-width='4'/>")
LOCK_ON = f"<rect x='-18' y='-14' width='36' height='28' rx='5' fill='#5BE7FF' {S} stroke-width='4'/><text x='0' y='-24' text-anchor='middle' {FONT} font-size='22' fill='#5BE7FF'>LOCKED?</text>"
MELT_CLOCK = (f"<path d='M-60 -50 Q0 -80 60 -50 Q80 0 60 40 Q40 90 10 120 Q0 80 -20 60 Q-70 40 -60 -50 Z' fill='#FFD27A' {S} stroke-width='6'/>"
              f"<path d='M0 -10 L0 -45 M0 -10 L28 6' {S} stroke-width='6' stroke-linecap='round'/>")
SIGN = (f"<rect x='-90' y='-36' width='180' height='72' rx='8' fill='#F4F1FF' {S} stroke-width='6'/>"
        f"<text x='0' y='14' text-anchor='middle' {FONT} font-size='38' fill='{INK}'>EXIT</text>")
SIGN2 = (f"<rect x='-90' y='-36' width='180' height='72' rx='8' fill='#F4F1FF' {S} stroke-width='6'/>"
         f"<text x='0' y='14' text-anchor='middle' {FONT} font-size='38' fill='#B98CFF'>EXTI?</text>")


def phone(text, col="#F4F1FF"):
    return (f"<rect x='-110' y='-200' width='220' height='400' rx='30' fill='{INK}'/>"
            f"<rect x='-96' y='-172' width='192' height='344' rx='10' fill='#1B1A3A'/>"
            f"<text x='0' y='10' text-anchor='middle' {FONT} font-size='66' fill='{col}'>{text}</text>"
            f"<text x='0' y='60' text-anchor='middle' {FONT} font-size='20' fill='#9A98A8'>FRIDAY</text>")


scenes = []
# 1 hook: dream bubbles stream out of a tiny sleeper into space
SLEEPER = hero(300, 730, 0.5, rot=-90, shadow=False, face="happy")
HOOK = dict(bg="space", fx=["stars", {"type": "pulse", "x": 230, "y": 790, "r": 60, "period": 1.6, "color": "#B98CFF"}])
scenes.append({**HOOK, "camera": "tilt_up", "from_y": 640, "to_y": 520, "zoom": 1.25,
               "objects": bubbles("b1", 9, 260, 700, 320, 40),
               "actors": [SLEEPER]})
# 2 tonight: in bed, a bubble locks in place
scenes.append({"start": "From tonight on", "bg": "warm_interior", "camera": "push", "transition": "cut",
               "props": WINDOW_NIGHT + BED, "front_props": BLANKET, "fx": [{"type": "dust", "n": 14, "speed": 0.3, "color": "#B98CFF"}],
               "objects": [O("b2", 250, 560, bubble(46, "#B98CFF", "star"), anim={"bob": 8, "period": 1.8}),
                           O("lk2", 250, 560, PADLOCK, scale=0.3, opacity=0, front=True,
                             keys=[{"at": "every dream sticks", "opacity": 1, "scale": 0.45, "dur": 0.3, "ease": "back", "sfx": "click"}])],
               "actors": [hero(400, 712, 0.95, rot=-90, shadow=False, face="happy")]})
# 3 night one: sit up with five dreams orbiting your head
scenes.append({"start": "Night one", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 1.7, "focus_y": 560, "transition": "cut",
               "props": WINDOW_NIGHT + BED, "front_props": BLANKET,
               "objects": [O(f"o3{i}", 250 + [-110, -60, 0, 60, 110][i], 470 + [30, -30, -50, -30, 30][i], bubble(30, BCOL[i], ["fridge", "school", "test", "fish", "star"][i]),
                             scale=0.2, keys=[{"at": "five of them", "scale": 1, "dur": 0.35, "ease": "back", "sfx": "pop" if i == 0 else ""}],
                             anim={"bob": 7, "period": 1.2 + i * 0.2}) for i in range(5)],
               "actors": [hero(250, 712, 1.0, pose="sit", face="shocked", look=0.2)]})
# 4 four to six dreams a night: the sleep-cycle chart
scenes.append({"start": "because you dream four", "bg": "void", "camera": "pan_right", "transition": "whip",
               "props": CHART, "fx": [{"type": "stars", "n": 30}],
               "objects": [O(f"c4{i}", 150 + i * 80, 560, bubble(24, BCOL[i], "star"), opacity=0,
                             keys=[{"at": f"because you dream four+{0.3 + i * 0.35:.2f}", "opacity": 1, "dur": 0.25, "ease": "back"}],
                             anim={"bob": 6, "period": 1.0 + i * 0.15}) for i in range(5)]})
# 5 the brain deletes them
scenes.append({"start": "and normally your brain", "bg": "lab", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.25, "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 120, "period": 1.2, "color": "#FF6B6B"}],
               "objects": [O("br5", 270, 600, BRAIN, scale=1.1, anim={"pulse": 0.03, "period": 0.8})]
               + [O(f"d5{i}", 150 + i * 60, 430, bubble(24, BCOL[i], "star"), anim={"drift": [0, -10], "bob": 4},
                    keys=[{"at": f"deletes+{0.2 + i * 0.25:.2f}", "opacity": 0, "scale": 1.8, "dur": 0.3, "sfx": "pop" if i % 2 == 0 else ""}]) for i in range(5)]})
# 6 not anymore: padlock slams onto a bubble
scenes.append({"start": "Not anymore", "bg": "void", "camera": "static", "transition": "flash",
               "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.18, "color": "#FFD27A"}],
               "objects": [O("b6", 270, 560, bubble(110, "#B98CFF", "star"), anim={"pulse": 0.04, "period": 0.9}),
                           O("lk6", 270, 200, PADLOCK, scale=1.2, front=True,
                             keys=[{"at": "Not anymore", "y": 600, "dur": 0.3, "ease": "in"}])]})
# 7 a fridge that talked
scenes.append({"start": "A fridge that talked", "bg": "cool_interior", "camera": "push", "transition": "cut",
               "fx": [{"type": "dust", "n": 12, "color": "#FF9AD5"}],
               "objects": [O("fr7", 270, 600, FRIDGE, anim={"sway": 3, "period": 0.6}),
                           O("mo7", 272, 530, FRIDGE_MOUTH, front=True, anim={"pulse": 0.35, "period": 0.3})]})
# 8 flying over your school
scenes.append({"start": "Flying over your school", "bg": "sky", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
               "fx": [{"type": "speedlines", "dir": "left", "speed": 1.4}, {"type": "clouds", "speed": 2.0, "opacity": 0.6}],
               "objects": [O("sc8", 600, 860, SCHOOL, scale=1.0, keys=[{"at": "Flying over", "x": 120, "dur": 3.0, "ease": "linear"}])],
               "actors": [hero(200, 520, 1.0, pose="dive", face="happy", rot=0, shadow=False,
                               keys=[{"at": "Flying over", "y": 500, "dur": 1.2}])]})
# 9 the test you never studied for, then crystal clear
scenes.append({"start": "A test you never", "bg": "cool_interior", "camera": "push", "transition": "cut",
               "props": DESK, "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 5, "opacity": 0.1}],
               "objects": [O("pp9", 360, 590, PAPER, scale=0.8, front=True, anim={"sway": 4, "period": 0.5})],
               "actors": [hero(200, 810, 1.15, pose="facepalm", face="worried",
                               keys=[{"at": "All of it", "pose": "shrug", "face": "shocked", "dur": 0.15}])]})
# 10 one week: thirty-five dreams stacking over the house
scenes.append({"start": "After one week", "bg": "night_city", "camera": "pull", "transition": "cut",
               "fx": ["stars"],
               "objects": [O("hs10", 270, 815, HOUSE, scale=1.0)]
               + [O(f"w{i}", 150 + (i % 6) * 48, 600 - (i // 6) * 46, bubble(22, BCOL[i % 5], "none"), opacity=0,
                    keys=[{"at": f"After one week+{0.1 + i * 0.07:.2f}", "opacity": 1, "dur": 0.15}],
                    anim={"bob": 4, "period": 1 + (i % 5) * 0.2}) for i in range(35)]})
# 11 one year: a mountain of dreams
MOUNT = "".join(f"<circle cx='{270 + (i*67)%380 - 190 + (i%2)*12}' cy='{830 - ((i*41)%(240 - abs((i*67)%380-190)))}' r='{14 + i%9}' fill='{BCOL[i%5]}' opacity='0.8' {S} stroke-width='3'/>" for i in range(140))
scenes.append({"start": "After one year", "bg": "dusk", "camera": "tilt_up", "from_y": 760, "to_y": 600, "zoom": 1.3, "transition": "zoom",
               "props": MOUNT, "fx": [{"type": "bubbles", "n": 20, "speed": 0.8, "color": "#B98CFF"}, {"type": "clouds", "speed": 0.5, "opacity": 0.4}],
               "actors": [hero(470, 815, 0.4, pose="point", face="shocked", flip=True)]})
# 12 two hours a night: a clock spins
scenes.append({"start": "You dream for about two", "bg": "void", "camera": "push", "transition": "cut",
               "fx": [{"type": "stars", "n": 30}, {"type": "pulse", "x": 270, "y": 580, "r": 140, "period": 1.5, "color": "#B98CFF"}],
               "objects": [O("ck12", 270, 600, CLOCK),
                           O("hh12", 270, 600, HAND_H, anim={"spin": 30}),
                           O("hm12", 270, 600, HAND_M, anim={"spin": 360})]})
# 13 six years of dreams: a whole dream world
WORLD = (f"<circle r='160' fill='#B98CFF' opacity='0.25'/><circle r='130' fill='#5A3A9A' {S} stroke-width='8'/>"
         + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{BCOL[(x+y)%5]}' opacity='0.85' {S} stroke-width='3'/>" for x, y, r in
                   ((-60, -50, 26), (30, -80, 20), (70, 10, 30), (-20, 40, 34), (-80, 40, 18), (40, 80, 16), (0, -10, 14), (90, -60, 12))))
scenes.append({"start": "so by the time you're old", "bg": "space", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 2.2, "transition": "cut",
               "fx": ["stars", {"type": "warp", "x": 270, "y": 560, "n": 40, "speed": 0.6, "color": "#B98CFF"}],
               "objects": [O("wd13", 270, 560, WORLD, anim={"spin": 8, "pulse": 0.03, "period": 2})]})
# 14 paralyzed on purpose: asleep, body locked, the dream self runs
scenes.append({"start": "And here's the part", "bg": "warm_interior", "camera": "drift", "transition": "flash",
               "props": WINDOW_NIGHT + BED, "front_props": BLANKET + CHAINS,
               "fx": [{"type": "pulse", "x": 300, "y": 720, "r": 80, "period": 1.3, "color": "#FFD27A"}],
               "objects": [O("b14", 250, 470, bubble(90, "#7FD1FF", "none"), anim={"bob": 6, "period": 1.6})],
               "actors": [hero(400, 712, 0.95, rot=-90, shadow=False, face="neutral"),
                          {"id": "dream", "char": "hero", "x": 200, "y": 520, "scale": 0.45, "pose": "run_a", "face": "happy", "shadow": False,
                           "keys": [{"at": "And here's the part", "x": 300, "dur": 3.5, "cycle": "run"}]}]})
# 15 punch your pillow, run into a wall
scenes.append({"start": "so you wouldn't punch", "bg": "future_city", "camera": "static", "transition": "cut",
               "props": WALL, "fx": [{"type": "rain", "n": 30}],
               "objects": [O("pl15", 150, 720, PILLOW, keys=[{"at": "punch your pillow+0.2", "x": 90, "rot": -30, "y": 700, "dur": 0.2, "sfx": "thud"}])],
               "actors": [hero(160, 815, 1.05, pose="throw_back", face="determined",
                               keys=[{"at": "punch your pillow", "pose": "throw", "dur": 0.12},
                                     {"at": "or run into", "x": 290, "dur": 0.6, "cycle": "run", "face": "happy"},
                                     {"at": "a wall", "cycle": None, "pose": "fall", "face": "shocked", "x": 270, "rot": -12, "dur": 0.15, "sfx": "boing"}])]})
# 16 the two lives blur: your friend's penguin line
scenes.append({"start": "Then the two lives", "bg": "day_park", "camera": "pan_right", "transition": "zoom",
               "fx": [{"type": "glitch"}, {"type": "clouds", "speed": 0.6, "opacity": 0.4}],
               "objects": [O("sp16", 300, 520, SPEECH, scale=0.9, front=True, opacity=0,
                             keys=[{"at": "Did your friend", "opacity": 1, "dur": 0.25, "ease": "back"},
                                   {"at": "Or was it", "opacity": 0.35, "dur": 0.4}], anim={"flicker": 0.4})],
               "actors": [hero(150, 820, 1.1, pose="think", face="worried"),
                          {"id": "mia", "char": "mia", "x": 380, "y": 820, "scale": 1.1, "flip": True, "pose": "point", "face": "happy"}]})
# 17 did you lock the door?
scenes.append({"start": "Did you really lock", "bg": "night_city", "camera": "zoom_in", "cx": 270, "cy": 640, "zoom": 1.35, "transition": "cut",
               "fx": [{"type": "pulse", "x": 300, "y": 680, "r": 50, "period": 1.0, "color": "#5BE7FF"}],
               "objects": [O("dr17", 270, 815, DOOR, scale=1.1),
                           O("lk17", 330, 650, LOCK_ON, front=True, anim={"flicker": 0.8, "period": 0.35})],
               "actors": [hero(120, 815, 1.0, pose="shrug", face="worried",
                               keys=[{"at": "You can't tell", "pose": "facepalm", "dur": 0.2}])]})
# 18 the dreamer's trick: clocks and words change
scenes.append({"start": "So you learn the trick", "bg": "sky", "camera": "pull", "transition": "whip", "whip_dir": "right",
               "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}, {"type": "dust", "n": 14, "color": "#FFD27A"}],
               "objects": [O("mc18", 160, 520, MELT_CLOCK, anim={"sway": 10, "bob": 10, "period": 2.0}),
                           O("sg18", 360, 640, SIGN, anim={"bob": 6, "period": 1.4},
                             keys=[{"at": "when you look away", "opacity": 0, "dur": 0.1}]),
                           O("sg18b", 360, 640, SIGN2, opacity=0, anim={"bob": 6, "period": 1.4},
                             keys=[{"at": "when you look away", "opacity": 1, "dur": 0.1, "sfx": "glitch"}])]})
# 19 look at your phone, look away, look back
scenes.append({"start": "You look at your phone", "bg": "city_day", "camera": "push", "transition": "cut",
               "fx": [{"type": "clouds", "speed": 0.5, "opacity": 0.4}],
               "objects": [O("ph19", 340, 600, phone("7:42"), scale=0.45, front=True, anim={"bob": 3, "period": 1.0})],
               "actors": [hero(220, 815, 1.1, pose="hold", face="focused", look=0.6,
                               keys=[{"at": "You look away", "look": -1, "flip": True, "dur": 0.15},
                                     {"at": "You look back", "look": 0.6, "flip": False, "face": "shocked", "dur": 0.15}])]})
# 20 the impossible time
scenes.append({"start": "and the time is", "bg": "future_city", "camera": "push", "transition": "flash",
               "fx": [{"type": "glitch"}, {"type": "rays", "x": 270, "y": 560, "spin": 14, "opacity": 0.2, "color": "#FF6B6B"}],
               "objects": [O("ph20", 270, 580, phone("25:61", "#FF6B6B"), scale=1.25, anim={"sway": 2, "period": 0.3})]})
# 21 loop: back to the opening shot, one new bubble with your phone in it
scenes.append({**HOOK, "start": "So you're dreaming right", "camera": "tilt_up", "from_y": 640, "to_y": 520, "zoom": 1.25, "transition": "cut",
               "objects": bubbles("b21", 9, 260, 700, 320, 40)
               + [O("pb21", 230, 760, bubble(44, "#FF6B6B", "phone"), keys=[{"at": "you'll never forget", "y": 600, "dur": 2.0}], anim={"bob": 6})],
               "actors": [SLEEPER]})

ep.update({
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/unknown.mp3", "at": "Then the two lives"}],
    "music_db_below_voice": 20,
    "thumbnail": "a number that doesn't+0.6",
    "accent": "#B98CFF",
    "show_ep": False,
    "highlights": {"five": "green", "four to six times": "green", "deletes": "red", "thirty-five dreams": "amber",
                   "nearly two thousand": "amber", "six years of dreams": "green", "paralyzed on purpose": "red",
                   "a number that doesn't exist": "red", "dreaming right now": "green"},
    "hud": [
        {"type": "title", "at": 0.05, "until": "From tonight on", "small": "WHAT IF YOU NEVER", "text": "FORGOT A DREAM?", "color": "#B98CFF", "size": 56, "top": 150},
        {"type": "marker", "at": "Night one", "until": "because you dream", "label": "NIGHT", "text": "1", "sub": "DREAMS REMEMBERED: 5", "color": "#B98CFF"},
        {"type": "title", "at": "because you dream four", "until": "and normally your brain", "small": "DREAMS PER NIGHT", "text": "4-6", "color": "#C8FF4D", "size": 110, "captions": True},
        {"type": "title", "at": "Not anymore", "until": "A fridge that talked", "text": "NOT ANYMORE.", "color": "#FFD27A", "size": 80, "sfx": "thud"},
        {"type": "marker", "at": "After one week", "until": "After one year", "label": "WEEK 1", "text": "35", "sub": "DREAMS", "color": "#FFD27A"},
        {"type": "marker", "at": "After one year", "until": "You dream for about", "label": "YEAR 1", "text": "~2,000", "sub": "DREAMS", "color": "#FFD27A"},
        {"type": "title", "at": "about two hours", "until": "so by the time", "small": "EVERY NIGHT", "text": "2 HOURS", "color": "#C8FF4D", "size": 90, "captions": True},
        {"type": "title", "at": "six years of dreams", "until": "And here's the part", "small": "A LIFETIME OF", "text": "6 YEARS OF DREAMS", "color": "#B98CFF", "size": 56, "captions": True},
        {"type": "note", "at": "paralyzed on purpose", "until": "Then the two lives", "label": "REAL SCIENCE", "text": "Dream sleep switches off your muscles."},
        {"type": "title", "at": "a number that doesn't", "until": "So you're dreaming right", "text": "25:61", "color": "#FF6B6B", "size": 120, "sfx": ""},
        {"type": "title", "at": "dreaming right now", "until": "end:forget either", "small": "SO YOU'RE", "text": "DREAMING RIGHT NOW", "color": "#B98CFF", "size": 50, "captions": True},
    ],
    "shakes": [{"at": "Not anymore", "amp": 14, "dur": 0.4}, {"at": "a wall", "amp": 10, "dur": 0.3, "sfx": ""},
               {"at": "a number that doesn't", "amp": 16, "dur": 0.5}],
    "flashes": [{"at": "a number that doesn't", "dur": 0.15, "color": "#FF6B6B"}],
    "sfx": [{"name": "glitch", "at": "a number that doesn't", "gain": 0.7}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
