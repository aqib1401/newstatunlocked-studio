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


# ---------- props ----------
def watch_face(glow="#C8FF4D", label="YEAR ????"):
    ticks = "".join(f"<rect x='-5' y='-128' width='10' height='22' rx='3' fill='{INK}' transform='rotate({a})'/>" for a in range(0, 360, 30))
    return (f"<rect x='-70' y='-260' width='140' height='520' rx='30' fill='#3A3350' {S} stroke-width='8'/>"
            f"<circle r='190' fill='{glow}' opacity='0.14'/>"
            f"<circle r='160' fill='#2A2440' {S} stroke-width='10'/>"
            f"<circle r='140' fill='#F4F1FF' {S} stroke-width='6'/>" + ticks +
            f"<rect x='-62' y='40' width='124' height='40' rx='8' fill='{INK}'/>"
            f"<text x='0' y='70' text-anchor='middle' {FONT} font-size='26' fill='{glow}'>{label}</text>"
            f"<rect x='150' y='-24' width='30' height='48' rx='8' fill='#9A98A8' {S} stroke-width='5'/>")


WATCH = watch_face()
WATCH_DEAD = watch_face("#3A3350", "-- --")
HANDS = (f"<rect x='-6' y='-118' width='12' height='122' rx='6' fill='#FF6B6B' {S} stroke-width='3'/>"
         f"<rect x='-7' y='-80' width='14' height='84' rx='7' fill='{INK}' transform='rotate(120)'/>"
         f"<circle r='12' fill='{INK}'/>")
BUBBLE = "<circle r='120' fill='#7FD1FF' opacity='0.16' stroke='#BFE3FF' stroke-width='5'/><path d='M-70 -70 Q-40 -100 0 -104' stroke='#F4F1FF' stroke-width='8' fill='none' stroke-linecap='round' opacity='0.8'/>"

PYRAMID = (f"<path d='M-200 0 L0 -260 L200 0 Z' fill='#E8B860' {S} stroke-width='7' stroke-linejoin='round'/>"
           f"<path d='M0 -260 L200 0 L60 0 Z' fill='#C98B2A' opacity='0.7'/>"
           + "".join(f"<path d='M{-200+k*30} {-k*39} L{200-k*30} {-k*39}' stroke='#A8742A' stroke-width='3'/>" for k in range(1, 7))
           + f"<path d='M-60 -180 L60 -180' stroke='{INK}' stroke-width='0'/>")
# unfinished top: draw a flat top by covering with sky-coloured nothing; instead show scaffold blocks
BLOCK = f"<rect x='-34' y='-26' width='68' height='52' rx='4' fill='#E8C878' {S} stroke-width='5'/><path d='M-20 -10 L20 -10 M-26 8 L10 8' stroke='#C9A44A' stroke-width='3'/>"
ROPE = f"<path d='M0 0 L-90 -10' stroke='#6B4A3A' stroke-width='5'/>"
PALM = (f"<path d='M0 0 Q6 -80 -4 -160' stroke='#8C6A4A' stroke-width='14' fill='none'/>"
        + "".join(f"<path d='M-4 -160 Q{dx/2} {-190} {dx} {-150+abs(dx)/4}' stroke='#3E9B57' stroke-width='14' fill='none' stroke-linecap='round'/>" for dx in (-80, -40, 40, 80)))

CLEO = (f"<circle r='34' fill='#C98B5A' {S} stroke-width='5'/>"
        f"<path d='M-40 -6 Q-44 40 -26 46 L-24 0 M40 -6 Q44 40 26 46 L24 0' fill='{INK}' {S} stroke-width='4'/>"
        f"<path d='M-36 -14 Q0 -54 36 -14 Z' fill='{INK}'/><path d='M-30 -22 L30 -22' stroke='#FFD27A' stroke-width='7'/>"
        f"<circle cx='0' cy='-30' r='7' fill='#FFD27A' {S} stroke-width='3'/>")
ROCKET = (f"<path d='M0 -60 Q24 -30 21 30 L-21 30 Q-24 -30 0 -60 Z' fill='#F4F1FF' {S} stroke-width='5'/>"
          f"<circle cy='-14' r='9' fill='#7FD1FF' {S} stroke-width='4'/>"
          f"<path d='M-21 30 L-36 52 L-15 40 M21 30 L36 52 L15 40' fill='#FF6B6B' {S} stroke-width='4'/>"
          "<path d='M-9 42 Q0 76 9 42 Z' fill='#FFB547'/>")
PYR_ICON = f"<path d='M-46 30 L0 -36 L46 30 Z' fill='#E8B860' {S} stroke-width='5' stroke-linejoin='round'/>"
TIMELINE = (f"<path d='M50 600 L490 600' stroke='#F4F1FF' stroke-width='8' stroke-linecap='round'/>"
            f"<path d='M70 600 L295 600' stroke='#FFB547' stroke-width='14' stroke-linecap='round' opacity='0.9'/>"
            f"<path d='M295 600 L470 600' stroke='#C8FF4D' stroke-width='14' stroke-linecap='round' opacity='0.9'/>"
            + "".join(f"<circle cx='{x}' cy='600' r='12' fill='#F4F1FF' {S} stroke-width='5'/>" for x in (70, 295, 470))
            + f"<text x='70' y='660' text-anchor='middle' {FONT} font-size='22' fill='#FFB547'>2560 BC</text>"
            f"<text x='295' y='660' text-anchor='middle' {FONT} font-size='22' fill='#F4F1FF'>30 BC</text>"
            f"<text x='470' y='660' text-anchor='middle' {FONT} font-size='22' fill='#C8FF4D'>1969</text>")

TREX = (f"<path d='M70 -150 Q200 -190 320 -230 Q220 -150 90 -90 Z' fill='#4E9B5A' {S} stroke-width='7' stroke-linejoin='round'/>"
        f"<ellipse cx='20' cy='-130' rx='110' ry='66' fill='#5BBF6A' {S} stroke-width='7'/>"
        f"<path d='M40 -80 L60 -10 L20 0 L90 0 L100 -20 L90 -90 Z' fill='#4E9B5A' {S} stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-40 -90 L-50 -10 L-80 0 L-20 0 L-10 -20 L0 -90 Z' fill='#5BBF6A' {S} stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-70 -170 Q-100 -200 -120 -210 L-70 -130 Z' fill='#5BBF6A' {S} stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-110 -250 L-230 -240 Q-250 -230 -240 -200 L-160 -196 L-230 -180 Q-236 -160 -210 -160 L-110 -170 Q-80 -200 -110 -250 Z' fill='#5BBF6A' {S} stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-226 -197 L-218 -188 L-208 -197 L-198 -188 L-188 -197 L-178 -188 L-168 -197' stroke='#F4F1FF' stroke-width='4' fill='none'/>"
        f"<circle cx='-150' cy='-226' r='8' fill='{INK}'/><circle cx='-147' cy='-229' r='3' fill='#F4F1FF'/>"
        f"<path d='M-60 -110 L-84 -94 M-84 -94 L-90 -84' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
        + "".join(f"<path d='M{x} -190 L{x+10} -212 L{x+20} -190' fill='#3E8B4A' {S} stroke-width='4'/>" for x in (-40, 0, 40, 80)))
BUSH = (f"<circle cx='-60' cy='0' r='60' fill='#2F7A45' {S} stroke-width='6'/><circle cx='20' cy='-30' r='72' fill='#3E9B57' {S} stroke-width='6'/>"
        f"<circle cx='90' cy='10' r='54' fill='#2F7A45' {S} stroke-width='6'/><rect x='-130' y='10' width='280' height='60' fill='#2F7A45'/>")


def earth(r=110, lava=False, fast=False):
    if lava:
        cracks = "".join(f"<path d='{d}' stroke='#FFD27A' stroke-width='7' fill='none' stroke-linecap='round'/>" for d in (
            f"M{-r*0.7} {-r*0.2} Q{-r*0.2} {-r*0.4} {r*0.2} {-r*0.1} T{r*0.75} {-r*0.3}",
            f"M{-r*0.5} {r*0.4} Q0 {r*0.2} {r*0.5} {r*0.5}",
            f"M{-r*0.1} {-r*0.8} Q{r*0.1} {-r*0.5} {-r*0.2} {-r*0.3}"))
        return (f"<circle r='{r*1.35}' fill='#FF6B3A' opacity='0.18'/><circle r='{r}' fill='#5A2A2A' {S} stroke-width='7'/>"
                f"<circle r='{r*0.96}' fill='#E0503A' opacity='0.55'/>" + cracks)
    return (f"<circle r='{r}' fill='#4F9BFF' {S} stroke-width='7'/>"
            f"<path d='M{-r*0.6} {-r*0.4} Q{-r*0.2} {-r*0.75} {r*0.15} {-r*0.45} Q{r*0.05} {-r*0.1} {-r*0.3} {-r*0.05} Z' fill='#5BBF6A' {S} stroke-width='5'/>"
            f"<path d='M{r*0.2} {r*0.05} Q{r*0.7} {-r*0.05} {r*0.6} {r*0.45} Q{r*0.25} {r*0.7} {r*0.1} {r*0.35} Z' fill='#5BBF6A' {S} stroke-width='5'/>"
            f"<path d='M{-r*0.7} {r*0.3} Q{-r*0.4} {r*0.2} {-r*0.3} {r*0.55} Q{-r*0.6} {r*0.6} {-r*0.7} {r*0.3} Z' fill='#5BBF6A' {S} stroke-width='5'/>")


EARTH = earth()
LAVA = earth(lava=True)
MOON = (f"<circle r='100' fill='#CFCBDA' {S} stroke-width='7'/>"
        f"<circle cx='-30' cy='-30' r='20' fill='#A8A3B8' {S} stroke-width='4'/><circle cx='36' cy='20' r='26' fill='#A8A3B8' {S} stroke-width='4'/>"
        f"<circle cx='-20' cy='50' r='12' fill='#A8A3B8' {S} stroke-width='3'/>")
NAIL = (f"<path d='M-40 60 L-40 -20 Q-40 -60 0 -60 Q40 -60 40 -20 L40 60 Z' fill='#F2C3A8' {S} stroke-width='6'/>"
        f"<path d='M-28 30 L-28 -16 Q-28 -46 0 -46 Q28 -46 28 -16 L28 30 Z' fill='#FFE0E6' {S} stroke-width='4'/>")
CRACKED = ("<rect x='0' y='760' width='540' height='200' fill='#D9B98A'/>"
           + "".join(f"<path d='{d}' stroke='#9A7A4A' stroke-width='4' fill='none'/>" for d in (
               "M0 800 L80 790 L120 830 L200 812 L260 850 L340 820 L420 845 L540 815",
               "M60 860 L140 880 L180 930 M260 850 L300 900 L380 890 L460 930 M420 845 L470 880",
               "M120 830 L100 900 L30 920")))
SHELL = f"<path d='M-20 0 Q-20 -24 0 -26 Q20 -24 20 0 Z' fill='#F4F1FF' {S} stroke-width='4'/><path d='M-10 0 L-6 -20 M0 0 L0 -24 M10 0 L6 -20' stroke='#9A98A8' stroke-width='3'/>"
STEAM = "<path d='M0 0 Q-22 -50 0 -100 Q22 -150 0 -200' stroke='#F4F1FF' stroke-width='18' fill='none' stroke-linecap='round' opacity='0.75'/>"
HAZE = "<rect x='0' y='0' width='540' height='960' fill='#FFF6E0' opacity='0.28'/>"


def sun(r=60, col="#FFD27A", core="#FFF3B0"):
    rays = "".join(f"<path d='M0 -{r+12} L9 -{r+38} L-9 -{r+38} Z' fill='{col}' {S} stroke-width='4' transform='rotate({a})'/>" for a in range(0, 360, 30))
    return f"<circle r='{r*1.8}' fill='{col}' opacity='0.15'/>" + rays + f"<circle r='{r}' fill='{col}' {S} stroke-width='6'/><circle r='{r*0.6}' fill='{core}' opacity='0.8'/>"


SUN_YOUNG = sun(40, "#FFE9A8", "#FFFFFF")
SUN_RED = f"<circle r='230' fill='#FF6B3A' opacity='0.18'/><circle r='190' fill='#E0503A' {S} stroke-width='8'/><circle r='130' fill='#FF8F5A' opacity='0.6'/>"
PANEL_L = (f"<rect x='20' y='430' width='245' height='380' rx='16' fill='#3A1E24' {S} stroke-width='7'/>"
           f"<path d='M24 690 Q90 660 150 690 T262 680 L262 806 L24 806 Z' fill='#5A2A2A'/>"
           f"<path d='M24 700 Q90 670 150 700 T262 690' stroke='#FF8F3A' stroke-width='6' fill='none'/>"
           f"<text x='142' y='470' text-anchor='middle' {FONT} font-size='28' fill='#FFE9A8'>FIRST</text>")
PANEL_R = (f"<rect x='275' y='430' width='245' height='380' rx='16' fill='#2A1418' {S} stroke-width='7'/>"
           f"<path d='M279 720 L516 720 L516 806 L279 806 Z' fill='#3A2A2A'/>"
           f"<text x='397' y='470' text-anchor='middle' {FONT} font-size='28' fill='#FF8F5A'>LAST</text>")


def hero(x, y, scale=1.0, **kw):
    d = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


scenes = []
# 1 hook: giant watch, dial spinning through the years
scenes.append({"bg": "void", "camera": "pull",
               "fx": [{"type": "warp", "x": 270, "y": 560, "n": 60, "speed": 1.4, "color": "#C8FF4D"}],
               "objects": [O("w1", 270, 600, WATCH, scale=1.1, anim={"bob": 6, "period": 2.0}),
                           O("h1", 270, 600, HANDS, scale=1.1, front=True, anim={"spin": 420})]})
# 2 the bubble
scenes.append({"start": "A bubble keeps", "bg": "dusk", "camera": "push", "transition": "cut",
               "fx": [{"type": "pulse", "x": 250, "y": 690, "r": 90, "period": 1.2, "color": "#7FD1FF"}, {"type": "clouds", "speed": 0.6, "opacity": 0.4}],
               "actors": [hero(250, 815, 1.2, pose="hold", face="happy", look=0.3, shadow=False,
                               keys=[{"at": "start with something easy", "pose": "point", "face": "smug", "dur": 0.2}])],
               "objects": [O("bub", 250, 690, BUBBLE, scale=1.5, front=True, opacity=0, anim={"pulse": 0.04, "period": 1.0},
                             keys=[{"at": "A bubble keeps+0.1", "opacity": 1, "dur": 0.4, "ease": "back", "sfx": "pop"}])]})
# 3 Egypt
scenes.append({"start": "Egypt", "bg": "desert", "camera": "pan_right", "transition": "whip",
               "fx": [{"type": "dust", "n": 20, "speed": 0.5, "color": "#FFE9A8"}],
               "objects": [O("pyr", 300, 820, PYRAMID, scale=1.15), O("palm", 70, 830, PALM, scale=0.9, anim={"sway": 4, "period": 2.4}),
                           O("blk", 140, 800, BLOCK, keys=[{"at": "Thousands of workers", "x": 260, "dur": 5.0, "ease": "linear"}])],
               "actors": [{"id": f"wk{i}", "char": "extra", "shirt": c, "x": 230 + i * 50, "y": 830, "scale": 0.6, "pose": "walk_a", "face": "determined",
                           "keys": [{"at": "Thousands of workers", "x": 350 + i * 50, "dur": 5.0, "cycle": "walk"}]}
                          for i, c in enumerate(["#F4F1FF", "#E8C878", "#F4F1FF"])]})
# 4 Cleopatra timeline
scenes.append({"start": "Cleopatra lived", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.15, "transition": "zoom",
               "fx": ["stars"], "props": TIMELINE,
               "objects": [O("pi", 70, 530, PYR_ICON, anim={"bob": 5, "period": 1.6}),
                           O("cl", 295, 520, CLEO, scale=1.1, anim={"bob": 6, "period": 1.3}),
                           O("rk", 470, 510, ROCKET, scale=0.9, opacity=0, anim={"bob": 8, "period": 0.6},
                             keys=[{"at": "Moon landing", "opacity": 1, "y": 500, "dur": 0.3, "ease": "back"}])]})
# 5 snap home
scenes.append({"start": "Then your hour runs out", "bg": "warm_interior", "camera": "static", "transition": "flash",
               "fx": [{"type": "pulse", "x": 250, "y": 700, "r": 70, "period": 0.8, "color": "#C8FF4D"}],
               "props": f"<rect x='120' y='740' width='300' height='60' rx='10' fill='#5A6BD5' {S} stroke-width='6'/><rect x='120' y='720' width='80' height='26' rx='10' fill='#F4F1FF' {S} stroke-width='5'/>",
               "actors": [hero(260, 812, 1.1, pose="fall", face="shocked", lift=260,
                               keys=[{"at": "snap back home", "lift": 0, "pose": "crouch", "dur": 0.35, "ease": "in", "sfx": "thud"},
                                     {"at": "you get bolder", "pose": "cheer", "face": "determined", "dur": 0.25}])]})
# 6 T. rex
scenes.append({"start": "Sixty-six million", "bg": "forest", "camera": "drift", "transition": "whip", "whip_dir": "left",
               "fx": [{"type": "dust", "n": 16, "speed": 0.5}],
               "actors": [hero(150, 820, 0.8, pose="crouch", face="shocked", look=0.6)],
               "objects": [O("rex", 760, 830, TREX, scale=1.05,
                             keys=[{"at": "The ground shakes", "x": 520, "dur": 1.2, "ease": "out"},
                                   {"at": "stomps past", "x": 300, "dur": 2.6, "ease": "linear"}],
                             anim={"bob": 6, "period": 0.5}),
                           O("bush", 140, 820, BUSH, scale=0.9, front=True, anim={"sway": 2, "period": 1.5})]})
# 7 372 days
scenes.append({"start": "Earth spins faster", "bg": "space", "camera": "push", "transition": "cut",
               "fx": ["stars", {"type": "rays", "x": 270, "y": 600, "spin": 10, "opacity": 0.1, "color": "#7FD1FF"}],
               "objects": [O("fe", 270, 620, EARTH, scale=1.5, anim={"spin": 240})]})
# 8 hungry for more: hero turns the dial on a rooftop
scenes.append({"start": "You come back hungry", "bg": "night_city", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "cut",
               "fx": ["stars", {"type": "pulse", "x": 250, "y": 690, "r": 50, "period": 0.7, "color": "#C8FF4D"}],
               "actors": [hero(250, 812, 1.3, pose="hold", face="smug", look=0.4)]})
# 9 lava Earth + huge young Moon
scenes.append({"start": "Four and a half billion", "bg": "space", "camera": "reveal", "cx": 270, "cy": 720, "zoom": 2.0, "transition": "flash",
               "fx": ["stars", {"type": "embers", "n": 26, "speed": 0.8, "color": "#FFB547"}],
               "objects": [O("lava", 270, 760, LAVA, scale=1.7, anim={"spin": 6, "pulse": 0.02, "period": 1.2}),
                           O("bigm", 300, 420, MOON, scale=1.6, anim={"bob": 6, "period": 3.0})]})
# 10 drifting away, fingernail speed
scenes.append({"start": "It's been drifting", "bg": "void", "camera": "pull", "transition": "cut",
               "fx": ["stars"],
               "objects": [O("de", 110, 700, EARTH, scale=0.7, anim={"spin": 20}),
                           O("dm", 210, 700, MOON, scale=0.3, keys=[{"at": "It's been drifting", "x": 450, "dur": 4.5, "ease": "linear"}]),
                           O("nail", 270, 520, NAIL, scale=1.0, opacity=0, anim={"bob": 4, "period": 1.0},
                             keys=[{"at": "fingernails", "opacity": 1, "dur": 0.3, "ease": "back"}])]})
# 11 flip the dial
scenes.append({"start": "So you flip the dial", "bg": "lab", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.3, "transition": "zoom",
               "fx": [{"type": "warp", "x": 270, "y": 560, "n": 70, "speed": 2.0, "color": "#FFB547"}],
               "objects": [O("w2", 270, 560, watch_face("#FFB547"), scale=1.0),
                           O("h2", 270, 560, HANDS, front=True, anim={"spin": -600})]})
# 12 boiling oceans, white sky
scenes.append({"start": "One billion years forward", "bg": "desert", "camera": "tilt_up", "from_y": 700, "to_y": 480, "zoom": 1.3, "transition": "flash",
               "fx": [{"type": "embers", "n": 30, "speed": 1.2, "color": "#FFF3B0"}],
               "props": CRACKED, "front_props": HAZE,
               "objects": [O(f"st{i}", 70 + i * 100, 790, STEAM, scale=1.2, anim={"sway": 10, "bob": 12, "period": 1.0 + i * 0.2}) for i in range(5)]})
# 13 you on the dry sea floor
scenes.append({"start": "You stand on a dry", "bg": "mars", "camera": "pan_left", "transition": "cut",
               "fx": [{"type": "dust", "n": 20, "speed": 0.8, "color": "#FFF3B0"}],
               "props": CRACKED, "front_props": HAZE,
               "actors": [hero(230, 812, 1.0, pose="idle", face="worried", look=-0.4, shadow=False)],
               "objects": [O("sh1", 380, 840, SHELL, scale=1.2), O("sh2", 90, 860, SHELL, scale=0.9, rot=20),
                           O("bub2", 230, 700, BUBBLE, scale=1.25, front=True, anim={"pulse": 0.04, "period": 0.9})]})
# 14 the beep: one trip left, then dark
scenes.append({"start": "and your watch beeps", "bg": "void", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.2, "transition": "zoom",
               "fx": [{"type": "alarm", "period": 0.9}],
               "objects": [O("w3", 270, 600, watch_face("#FF6B6B", "1 LEFT"), scale=1.1, anim={"bob": 4, "period": 0.3},
                             keys=[{"at": "goes dark", "opacity": 0, "dur": 0.8}]),
                           O("w3d", 270, 600, WATCH_DEAD, scale=1.1, opacity=0, keys=[{"at": "goes dark", "opacity": 1, "dur": 0.8}]),
                           O("h3", 270, 600, HANDS, scale=1.1, rot=-60, front=True, anim={"sway": 6, "period": 0.3})]})
# 15 first sunrise vs last sunrise
scenes.append({"start": "You can watch", "bg": "space", "camera": "push", "transition": "flash",
               "fx": ["stars"], "props": PANEL_L + PANEL_R,
               "objects": [O("ys", 142, 700, SUN_YOUNG, scale=0.9, anim={"spin": 10},
                             keys=[{"at": "very first sunrise", "y": 610, "dur": 1.4, "ease": "out"}]),
                           O("rs", 397, 760, SUN_RED, scale=0.5, opacity=0.3, anim={"pulse": 0.04, "period": 1.6},
                             keys=[{"at": "the very last one", "y": 640, "opacity": 1, "dur": 1.4, "ease": "out"}])]})
# 16 loop: back to the giant watch
scenes.append({"start": "Which one do you pick", "bg": "void", "camera": "push", "transition": "cut",
               "fx": [{"type": "warp", "x": 270, "y": 560, "n": 60, "speed": 1.4, "color": "#C8FF4D"}],
               "objects": [O("w4", 270, 600, WATCH, scale=1.1, anim={"bob": 6, "period": 2.0}),
                           O("h4", 270, 600, HANDS, scale=1.1, front=True, anim={"spin": 420})]})

ep.update({
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "One billion years forward"},
              {"track": "music/find-you.mp3", "at": "You can watch"}],
    "music_db_below_voice": 20,
    "thumbnail": "stomps past",
    "accent": "#C8FF4D",
    "show_ep": False,
    "highlights": {"one hour": "green", "Cleopatra": "amber", "Moon landing": "green", "school bus": "amber",
                   "lava": "red", "fingernails": "green", "boiling": "red", "One trip left": "red"},
    "hud": [
        {"type": "title", "at": 0.05, "until": "A bubble keeps", "small": "ONE HOUR IN", "text": "ANY YEAR?", "color": "#C8FF4D", "top": 150},
        {"type": "title", "at": "Egypt", "until": "Cleopatra lived", "small": "EGYPT", "text": "4,500 YEARS AGO", "color": "#FFD27A", "size": 56, "captions": True},
        {"type": "title", "at": "Sixty-six million", "until": "Earth spins faster", "small": "BACK", "text": "66,000,000 YEARS", "color": "#C8FF4D", "size": 54, "captions": True},
        {"type": "title", "at": "three hundred and seventy-two", "until": "You come back", "small": "ONE YEAR =", "text": "372 DAYS", "color": "#7FD1FF", "size": 84},
        {"type": "title", "at": "about four centimeters", "until": "So you flip", "small": "THE MOON DRIFTS", "text": "3.8 CM A YEAR", "color": "#F4F1FF", "size": 62, "captions": True},
        {"type": "title", "at": "One trip left", "until": "You can watch", "text": "1 TRIP LEFT", "color": "#FF6B6B", "size": 90, "sfx": "buzz"},
        {"type": "endcard", "at": "Which one do you pick", "text": "First sunrise or last sunrise?", "a": "FIRST", "b": "LAST"},
    ],
    "shakes": [{"at": "The ground shakes", "amp": 16, "dur": 0.6}, {"at": "stomps past", "amp": 10, "dur": 0.4},
               {"at": "and your watch beeps", "amp": 8, "dur": 0.3, "sfx": ""}],
    "flashes": [{"at": "One billion years forward", "dur": 0.2, "color": "#FFF6E0"}],
    "sfx": [{"name": "glitch", "at": "and your watch beeps", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
