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


def actor(id, char, x, y, scale=1.0, **kw):
    d = {"id": id, "char": char, "x": x, "y": y, "scale": scale, "pose": "idle", "face": "neutral"}
    d.update(kw)
    return d


# ---------- props ----------
def speaker(k=1.0, col="#FFD27A"):
    return (f"<g transform='scale({k})'><path d='M-14 -10 L0 -10 L22 -30 L22 30 L0 10 L-14 10 Z' fill='{col}' {S} stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M32 -16 Q42 0 32 16 M42 -26 Q58 0 42 26' fill='none' stroke='{col}' stroke-width='5' stroke-linecap='round'/></g>")


def thought(text, w=260, col="#FFFFFF", fs=30, tc=INK):
    h = 84
    return (f"<rect x='{-w/2}' y='{-h/2}' width='{w}' height='{h}' rx='40' fill='{col}' {S} stroke-width='6'/>"
            f"<circle cx='{-w/2+40}' cy='{h/2+16}' r='12' fill='{col}' {S} stroke-width='5'/><circle cx='{-w/2+22}' cy='{h/2+38}' r='7' fill='{col}' {S} stroke-width='4'/>"
            f"<text x='0' y='{fs*0.36:.0f}' text-anchor='middle' {FONT} font-size='{fs}' fill='{tc}'>{text}</text>")


BIGHEAD = (f"<circle r='150' fill='#3D7BF0' opacity='0.15'/>"
           f"<circle r='120' fill='#F4F1FF' {S} stroke-width='10'/>"
           f"<ellipse cx='-40' cy='-10' rx='14' ry='20' fill='{INK}'/><ellipse cx='40' cy='-10' rx='14' ry='20' fill='{INK}'/>"
           f"<ellipse cx='0' cy='55' rx='34' ry='22' fill='{INK}'/><ellipse cx='0' cy='64' rx='18' ry='8' fill='#FF6B6B'/>"
           f"<g transform='translate(0 -170) rotate(-90)'>{speaker(2.0)}</g>")

TABLE = (f"<rect x='60' y='690' width='420' height='18' rx='6' fill='#6B4A3A' {S} stroke-width='6'/>"
         f"<rect x='90' y='706' width='16' height='110' fill='#6B4A3A' {S} stroke-width='5'/><rect x='434' y='706' width='16' height='110' fill='#6B4A3A' {S} stroke-width='5'/>"
         f"<ellipse cx='200' cy='684' rx='40' ry='9' fill='#F4F1FF' {S} stroke-width='4'/><ellipse cx='340' cy='684' rx='40' ry='9' fill='#F4F1FF' {S} stroke-width='4'/>")
WINDOW_DAY = (f"<rect x='330' y='420' width='130' height='150' rx='8' fill='#BDE7FF' {S} stroke-width='7'/>"
              f"<path d='M395 420 L395 570 M330 495 L460 495' {S} stroke-width='6'/><circle cx='360' cy='450' r='16' fill='#FFE9A8'/>")
HAIR = (f"<path d='M-46 4 L-60 -40 L-34 -26 L-36 -76 L-12 -40 L0 -96 L14 -40 L38 -80 L34 -26 L62 -46 L46 6 Q0 -30 -46 4 Z' "
        f"fill='#C8FF4D' {S} stroke-width='5' stroke-linejoin='round'/>")
TOASTER = (f"<rect x='-60' y='-40' width='120' height='70' rx='18' fill='#B8B4C8' {S} stroke-width='6'/>"
           f"<rect x='-40' y='-46' width='26' height='10' rx='3' fill='{INK}'/><rect x='14' y='-46' width='26' height='10' rx='3' fill='{INK}'/>"
           f"<rect x='62' y='-10' width='14' height='22' rx='4' fill='{INK}'/>")
TOAST = f"<path d='M-16 30 L-16 -18 Q-16 -34 0 -34 Q16 -34 16 -18 L16 30 Z' fill='#C98A4A' {S} stroke-width='5'/>"
BUS = (f"<rect x='-170' y='-80' width='340' height='130' rx='22' fill='#FFB547' {S} stroke-width='8'/>"
       + "".join(f"<rect x='{x}' y='-62' width='52' height='46' rx='6' fill='#BDE7FF' {S} stroke-width='5'/>" for x in (-150, -86, -22, 42))
       + f"<rect x='108' y='-62' width='44' height='90' rx='6' fill='#BDE7FF' {S} stroke-width='5'/>"
       + "".join(f"<circle cx='{x}' cy='{y}' r='11' fill='{INK}'/>" for x, y in ((-124, -36), (-60, -32), (4, -38), (68, -34)))
       + f"<path d='M-170 10 L170 10' {S} stroke-width='5'/>"
       + f"<circle cx='-100' cy='52' r='28' fill='{INK}'/><circle cx='-100' cy='52' r='11' fill='#B8B4C8'/>"
       + f"<circle cx='100' cy='52' r='28' fill='{INK}'/><circle cx='100' cy='52' r='11' fill='#B8B4C8'/>")
BRAIN = (f"<path d='M-110 30 Q-140 -40 -90 -80 Q-70 -130 -10 -120 Q30 -150 80 -110 Q140 -100 130 -30 Q160 20 110 60 Q90 100 30 90 Q-20 110 -60 80 Q-120 90 -110 30 Z' fill='#FF9AD5' {S} stroke-width='8' stroke-linejoin='round'/>"
         f"<path d='M-70 -60 Q-40 -30 -70 0 M-10 -100 Q10 -60 -20 -30 Q10 0 -10 40 M60 -80 Q40 -40 70 -10 Q50 20 80 50' {S} stroke-width='6' fill='none' stroke-linecap='round'/>")
SWITCH = (f"<rect x='-40' y='-60' width='80' height='120' rx='12' fill='#F4F1FF' {S} stroke-width='6'/>"
          f"<rect x='-16' y='-40' width='32' height='40' rx='6' fill='#C8FF4D' {S} stroke-width='5'/>"
          f"<text x='0' y='40' text-anchor='middle' {FONT} font-size='22' fill='{INK}'>ON</text>")
HALFPIE = (f"<circle r='120' fill='#1B1A3A' {S} stroke-width='8'/>"
           f"<path d='M0 0 L0 -120 A120 120 0 0 1 -9 119.7 Z' fill='#B98CFF' {S} stroke-width='6' transform='scale(-1 1)'/>")
CLOUD = (f"<path d='M-70 20 Q-90 -10 -60 -24 Q-50 -56 -14 -46 Q10 -70 40 -46 Q80 -50 76 -14 Q100 10 70 26 Z' fill='#FFFFFF' {S} stroke-width='5'/>")
DESKS = "".join(f"<rect x='{x}' y='700' width='110' height='14' rx='4' fill='#6B4A3A' {S} stroke-width='5'/><rect x='{x+48}' y='712' width='14' height='100' fill='#6B4A3A' {S} stroke-width='4'/>" for x in (40, 215, 390))
BOARD = f"<rect x='60' y='430' width='420' height='160' rx='8' fill='#2F5A46' {S} stroke-width='8'/><text x='270' y='525' text-anchor='middle' {FONT} font-size='40' fill='#F4F1FF' opacity='0.8'>2 + 2 = ?</text>"
DOOR = (f"<rect x='-90' y='-280' width='180' height='280' fill='#7FD1FF' {S} stroke-width='8'/>"
        f"<circle cx='60' cy='-140' r='10' fill='#FFD27A' {S} stroke-width='4'/>"
        f"<rect x='-50' y='-250' width='100' height='44' rx='6' fill='#F4F1FF' {S} stroke-width='5'/>"
        f"<text x='0' y='-218' text-anchor='middle' {FONT} font-size='26' fill='{INK}'>WC</text>")
BEAR = (f"<circle cx='-34' cy='-44' r='16' fill='#FFFFFF' {S} stroke-width='5'/><circle cx='34' cy='-44' r='16' fill='#FFFFFF' {S} stroke-width='5'/>"
        f"<circle r='50' fill='#FFFFFF' {S} stroke-width='6'/>"
        f"<circle cx='-18' cy='-8' r='6' fill='{INK}'/><circle cx='18' cy='-8' r='6' fill='{INK}'/>"
        f"<ellipse cx='0' cy='16' rx='18' ry='13' fill='#E8E4F4' {S} stroke-width='4'/><ellipse cx='0' cy='10' rx='7' ry='5' fill='{INK}'/>")
BUS_IN = ("".join(f"<rect x='{x}' y='440' width='110' height='100' rx='10' fill='#BDE7FF' {S} stroke-width='6'/>" for x in (30, 160, 290, 420))
          + f"<rect x='0' y='560' width='540' height='14' fill='#B8B4C8' {S} stroke-width='4'/>"
          + "".join(f"<rect x='{x}' y='640' width='120' height='110' rx='14' fill='#5A6BD5' {S} stroke-width='6'/>" for x in (20, 210, 400))
          + f"<path d='M0 420 L540 420' stroke='#FFD27A' stroke-width='8'/>")
EARTH_DOTS = "".join(f"<circle cx='{x}' cy='{y}' r='5' fill='#FFD27A' opacity='0.9'/>" for x, y in
                     ((80, 830), (140, 800), (200, 784), (260, 776), (320, 778), (380, 786), (440, 800), (500, 822), (110, 860), (230, 830), (350, 836), (470, 860)))


def bear_bubble(k):
    return (f"<circle r='70' fill='#7FD1FF' opacity='0.35' {S} stroke-width='5'/><g transform='scale({k})'>{BEAR}</g>")


scenes = []
# 1 hook: giant head with a speaker blasting thoughts
HOOK_OBJS = lambda p: [O(p + "h", 270, 610, BIGHEAD, anim={"bob": 8, "period": 1.6, "sway": 2})] + [
    O(p + f"t{i}", [130, 410, 150, 400][i], [820, 800, 700, 690][i], thought(w, 150 + len(w) * 12, fs=28), scale=0.7,
      anim={"drift": [(-1) ** i * 10, -45], "bob": 6, "period": 1.3 + i * 0.2}) for i, w in enumerate(["HMM", "OOPS", "WAIT...", "UGH"])]
HOOK = dict(bg="void", fx=[{"type": "pulse", "x": 270, "y": 440, "r": 70, "period": 0.9, "color": "#FFD27A"}, {"type": "dust", "n": 16, "color": "#FFD27A"}])
scenes.append({**HOOK, "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.12, "objects": HOOK_OBJS("a")})
# 2 out loud like a speaker
scenes.append({"start": "Out loud, like a speaker", "bg": "city_day", "camera": "closeup", "focus": "hero", "zoom": 1.8, "focus_y": 600, "transition": "whip",
               "fx": [{"type": "clouds", "speed": 0.6, "opacity": 0.5}],
               "objects": [O("sp2", 0, 0, speaker(1.2), keys=[{"at": 0, "attach": "hero.head", "dx": 0, "dy": -95}], anim={"pulse": 0.15, "period": 0.35}, front=True)],
               "actors": [hero(250, 815, 1.2, face="shocked", pose="shrug")]})
# 3 breakfast: wide, then push to mom's hair
scenes.append({"start": "It starts at breakfast", "bg": "warm_interior", "camera": "static", "transition": "cut",
               "props": WINDOW_DAY + TABLE, "fx": [{"type": "dust", "n": 12, "speed": 0.3}],
               "cam_start": {"zoom": 1.0, "cx": 270, "cy": 560},
               "cam": [{"at": "You look at your mom's", "zoom": 1.7, "cx": 360, "cy": 560, "dur": 1.2, "ease": "inout"}],
               "objects": [O("hair3", 0, 0, HAIR, keys=[{"at": 0, "attach": "mom.head", "dx": 0, "dy": -18}], anim={"sway": 4, "period": 0.8}),
                           O("sp3", 0, 0, speaker(0.8), opacity=0, front=True,
                             keys=[{"at": 0, "attach": "hero.head", "dx": 0, "dy": -80}, {"at": "and the whole kitchen", "opacity": 1, "dur": 0.15}],
                             anim={"pulse": 0.2, "period": 0.3})],
               "actors": [hero(170, 812, 1.15, pose="sit", face="happy", look=0.6,
                               keys=[{"at": "You look at your mom's", "face": "smug"}]),
                          actor("mom", "mom", 370, 812, 1.2, flip=True, pose="hold", face="happy")]})
# 4 the thought on full blast
scenes.append({"start": "hmm", "bg": "lab", "camera": "static", "transition": "flash",
               "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 120, "period": 0.8, "color": "#C8FF4D"}],
               "objects": [O("hd4", 270, 640, HAIR, scale=2.6, anim={"sway": 6, "period": 0.5})]})
# 5 mom mumbles about toast (the clue)
scenes.append({"start": "Mom mumbles", "bg": "warm_interior", "camera": "drift", "transition": "cut",
               "props": WINDOW_DAY + TABLE,
               "objects": [O("hair5", 0, 0, HAIR, keys=[{"at": 0, "attach": "mom.head", "dx": 0, "dy": -18}]),
                           O("ts5", 410, 650, TOASTER, front=True),
                           O("tt5", 410, 640, TOAST, keys=[{"at": "about the toast", "y": 560, "dur": 0.3, "ease": "back", "arc": 40, "sfx": "boing"}]),
                           O("mb5", 330, 470, thought("...TOAST", 190, fs=26), opacity=0.0, scale=0.7,
                             keys=[{"at": "Mom mumbles", "opacity": 0.45, "dur": 0.3}], anim={"flicker": 0.4, "bob": 4, "period": 0.9})],
               "actors": [hero(150, 812, 1.15, pose="facepalm", face="worried"),
                          actor("mom", "mom", 330, 812, 1.15, flip=True, pose="think", face="sad")]})
# 6 bus across the city with the argument
scenes.append({"start": "On the bus", "bg": "city_day", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
               "fx": [{"type": "speedlines", "dir": "left", "n": 10, "speed": 1.0}, {"type": "clouds", "speed": 1.0, "opacity": 0.5}],
               "objects": [O("bus6", 120, 740, BUS, keys=[{"at": "On the bus", "x": 330, "dur": 4.0, "ease": "linear"}], anim={"bob": 3, "period": 0.4}),
                           O("ar6", 220, 520, thought("AND ANOTHER THING!", 330, fs=28), scale=0.9, front=True, opacity=0,
                             keys=[{"at": "practice an argument", "opacity": 1, "dur": 0.2, "ease": "back"}, {"at": "practice an argument", "x": 330, "dur": 3.0}],
                             anim={"bob": 5, "period": 0.8})]})
# 7 brain never switches off
scenes.append({"start": "And your brain never", "bg": "void", "camera": "push", "transition": "cut",
               "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 140, "period": 1.1, "color": "#FF9AD5"}, {"type": "stars", "n": 30}],
               "objects": [O("br7", 270, 560, BRAIN, scale=1.2, anim={"pulse": 0.04, "period": 0.6}),
                           O("sw7", 430, 720, SWITCH, scale=0.9, anim={"sway": 3, "period": 0.7})]})
# 8 mind wanders half the time: drifting clouds and a half pie
scenes.append({"start": "Your mind wanders", "bg": "sky", "camera": "pan_left", "transition": "zoom",
               "fx": [{"type": "clouds", "speed": 1.4, "opacity": 0.7}],
               "objects": [O("pie8", 270, 640, HALFPIE, scale=0.2, keys=[{"at": "Your mind wanders", "scale": 1.0, "dur": 0.5, "ease": "back"}], anim={"bob": 6, "period": 1.6})]
               + [O(f"cl8{i}", 80 + i * 140, 830 - i * 30, CLOUD, scale=0.7, anim={"drift": [-30, 0], "bob": 6, "period": 1.5 + i * 0.3}) for i in range(3)]})
# 9 school: classmates turn
scenes.append({"start": "so the speaker never stops", "bg": "cool_interior", "camera": "pan_right", "transition": "cut",
               "props": BOARD + DESKS,
               "objects": [O("sp9", 0, 0, speaker(0.8), front=True, keys=[{"at": 0, "attach": "hero.head", "dx": 0, "dy": -80}], anim={"pulse": 0.2, "period": 0.3})],
               "actors": [hero(270, 812, 1.1, pose="sit", face="worried"),
                          actor("e1", "extra", 95, 812, 1.0, pose="sit", face="shocked", shirt="#E46F8E",
                                keys=[{"at": "in the lunch line", "pose": "point", "dur": 0.15}]),
                          actor("e2", "extra", 445, 812, 1.0, flip=True, pose="sit", face="shocked", shirt="#C8FF4D",
                                keys=[{"at": "at school", "look": -1}])]})
# 10 even in the bathroom
scenes.append({"start": "even in the bathroom", "bg": "cool_interior", "camera": "static", "transition": "zoom",
               "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 90, "period": 0.6, "color": "#FFD27A"}],
               "objects": [O("dr10", 270, 815, DOOR, scale=1.15, anim={"sway": 1.5, "period": 0.2}),
                           O("sp10", 270, 330, speaker(1.6), front=True, anim={"pulse": 0.2, "period": 0.3})]})
# 11 ride home at dusk
scenes.append({"start": "So on the ride home", "bg": "dusk", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
               "fx": [{"type": "speedlines", "dir": "right", "n": 8, "speed": 0.9}],
               "objects": [O("bus11", 420, 760, BUS, scale=0.8, keys=[{"at": "So on the ride home", "x": 160, "dur": 3.5, "ease": "linear"}], anim={"bob": 3, "period": 0.4})]})
# 12 think about nothing: floating meditation in space
scenes.append({"start": "Think about nothing", "bg": "space", "camera": "zoom_in", "cx": 270, "cy": 600, "zoom": 1.25, "transition": "cut",
               "fx": ["stars", {"type": "rays", "x": 270, "y": 600, "spin": 5, "opacity": 0.12, "color": "#7FD1FF"}],
               "actors": [hero(270, 700, 1.1, pose="sit", face="focused", shadow=False, keys=[{"at": "Think about nothing", "lift": 30, "dur": 1.0}])]})
# 13 white bear trap, 1987
scenes.append({"start": "But scientists found", "bg": "snow", "camera": "reveal", "cx": 270, "cy": 640, "zoom": 2.0, "transition": "flash",
               "fx": [{"type": "snow", "n": 40}],
               "objects": [O("wb13", 270, 680, BEAR, scale=1.3, anim={"bob": 6, "period": 1.2})]
               + [O(f"wb13{i}", [110, 430, 150, 400][i], [560, 560, 760, 760][i], BEAR, scale=0.01,
                    keys=[{"at": f"keeps coming back+{i*0.25:.2f}", "scale": 0.7, "dur": 0.3, "ease": "back", "sfx": "pop" if i == 0 else ""}],
                    anim={"bob": 5, "period": 1 + i * 0.2}) for i in range(4)]})
# 14 inside the bus: white bear x3
scenes.append({"start": "Now the whole bus hears", "bg": "cool_interior", "camera": "push", "transition": "cut",
               "props": BUS_IN,
               "objects": [O(f"bb14{i}", 120 + i * 150, 380 + (i % 2) * 40, bear_bubble(0.6), scale=0.01, front=True,
                             keys=[{"at": f"white bear#{i+3}", "scale": 0.75, "dur": 0.2, "ease": "back"}], anim={"bob": 5, "period": 0.9}) for i in range(3)],
               "actors": [hero(270, 815, 1.1, pose="facepalm", face="worried"),
                          actor("e3", "extra", 90, 815, 1.0, pose="idle", face="shocked", shirt="#F28A3D"),
                          actor("e4", "extra", 450, 815, 1.0, flip=True, pose="idle", face="bored", shirt="#9B7BF0",
                                keys=[{"at": "white bear#4", "face": "shocked"}])]})
# 15 the bus is loud: thoughts burst out of every window
scenes.append({"start": "Then you notice", "bg": "night_city", "camera": "drift", "transition": "cut",
               "fx": [{"type": "alarm", "period": 0.9}, {"type": "pulse", "x": 270, "y": 640, "r": 100, "period": 0.5, "color": "#FF6B6B"}],
               "objects": [O("bus15", 270, 760, BUS, anim={"sway": 1.5, "period": 0.15})]
               + [O(f"lt{i}", 270, 680, thought(w, 120 + len(w) * 14, fs=24), scale=0.6, opacity=0, front=True,
                    keys=[{"at": f"Way too loud+{i*0.12:.2f}", "opacity": 1, "x": [110, 420, 160, 380, 270][i], "y": [440, 460, 560, 580, 380][i], "dur": 0.35, "ease": "out"}],
                    anim={"bob": 5, "period": 0.7 + i * 0.1}) for i, w in enumerate(["MY SOCKS!", "IS HE OK?", "PIZZA?", "DON'T LOOK", "HELP"])]})
# 16 Mom's lips never moved
scenes.append({"start": "That mumble from Mom", "bg": "warm_interior", "camera": "closeup", "focus": "mom", "zoom": 2.2, "focus_y": 600, "transition": "flash",
               "props": WINDOW_DAY + TABLE, "fx": [{"type": "glitch"}],
               "objects": [O("hair16", 0, 0, HAIR, keys=[{"at": 0, "attach": "mom.head", "dx": 0, "dy": -18}]),
                           O("mb16", 0, 0, thought("...TOAST", 190, fs=26), scale=0.5, front=True,
                             keys=[{"at": 0, "attach": "mom.head", "dx": 60, "dy": -70}], anim={"flicker": 0.3, "bob": 3, "period": 0.8})],
               "actors": [actor("mom", "mom", 330, 812, 1.15, flip=True, pose="think", face="neutral")]})
# 17 everyone at once: Earth lights up
scenes.append({"start": "It happened to everyone", "bg": "earth_orbit", "camera": "pull", "transition": "zoom",
               "props": EARTH_DOTS,
               "fx": ["stars"] + [{"type": "pulse", "x": x, "y": y, "r": 40, "period": 0.9 + i * 0.13, "color": "#FFD27A"} for i, (x, y) in enumerate(((140, 800), (270, 776), (400, 790), (480, 830)))]})
# 18 you were too busy hiding your own thoughts
scenes.append({"start": "and you were too busy", "bg": "city_day", "camera": "closeup", "focus": "hero", "zoom": 2.0, "focus_y": 580, "transition": "cut",
               "fx": [{"type": "clouds", "speed": 0.8, "opacity": 0.5}],
               "objects": [O("sp18", 0, 0, speaker(1.0), front=True, keys=[{"at": 0, "attach": "hero.head", "dx": 0, "dy": -90}], anim={"pulse": 0.2, "period": 0.3})],
               "actors": [hero(250, 815, 1.2, pose="facepalm", face="worried",
                               keys=[{"at": "to hear theirs", "pose": "shrug", "face": "shocked", "dur": 0.15}])]})
# 19 loop: back to the giant speaker head
scenes.append({**HOOK, "start": "Now the whole bus is panicking", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.12, "transition": "cut",
               "objects": HOOK_OBJS("z")})

ep.update({
    "music": [{"track": "music/surreptitious.mp3", "at": 0},
              {"track": "music/ominosity.mp3", "at": "Then you notice"}],
    "music_db_below_voice": 20,
    "thumbnail": "Way too loud+0.8",
    "accent": "#FFD27A",
    "show_ep": False,
    "highlights": {"everyone around you": "amber", "brave choice": "green", "never switches off": "red",
                   "almost half": "amber", "white bear": "green", "Way too loud": "red",
                   "Her lips never moved": "red", "everyone": "amber"},
    "hud": [
        {"type": "title", "at": 0.05, "until": "Out loud, like a speaker", "small": "WHAT IF EVERYONE COULD", "text": "HEAR YOUR THOUGHTS?", "color": "#FFD27A", "size": 54, "top": 150},
        {"type": "title", "at": "hmm", "until": "Mom mumbles", "small": "THE WHOLE KITCHEN HEARS", "text": "\u201cBRAVE CHOICE.\u201d", "color": "#C8FF4D", "size": 70, "sfx": "ding"},
        {"type": "title", "at": "almost half", "until": "so the speaker never stops", "small": "YOUR MIND WANDERS", "text": "47%", "sub": "OF EVERY WAKING HOUR", "color": "#B98CFF", "size": 110, "captions": True},
        {"type": "title", "at": "Think about nothing", "until": "But scientists found", "text": "THINK ABOUT NOTHING.", "color": "#7FD1FF", "size": 54},
        {"type": "title", "at": "1987", "until": "Now the whole bus hears", "small": "1987 EXPERIMENT", "text": "THE WHITE BEAR TRAP", "color": "#F4F1FF", "size": 54, "captions": True},
        {"type": "title", "at": "Her lips never moved", "until": "It happened to everyone", "text": "HER LIPS NEVER MOVED.", "color": "#FF6B6B", "size": 54, "sfx": "thud"},
        {"type": "title", "at": "It happened to everyone", "until": "and you were too busy", "small": "IT HAPPENED TO", "text": "EVERYONE", "color": "#FFD27A", "size": 84, "captions": True},
        {"type": "title", "at": "what if everyone could hear", "until": "end:your thoughts#2", "small": "WHAT IF EVERYONE COULD", "text": "HEAR YOUR THOUGHTS?", "color": "#FFD27A", "size": 54, "top": 150},
    ],
    "shakes": [{"at": "Way too loud", "amp": 14, "dur": 0.5}, {"at": "Her lips never moved", "amp": 10, "dur": 0.4, "sfx": ""}],
    "flashes": [{"at": "It happened to everyone", "dur": 0.15, "color": "#FFD27A"}],
    "sfx": [{"name": "glitch", "at": "Her lips never moved", "gain": 0.6}, {"name": "crowd", "at": "Way too loud", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
