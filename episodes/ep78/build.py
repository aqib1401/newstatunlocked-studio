import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"

# ---------- props ----------
SUN = "<circle r='70' fill='#FFF0C2'/><circle r='120' fill='#FFF0C2' opacity='.22'/><circle r='170' fill='#FFF0C2' opacity='.1'/>"
SUNSET = "<circle r='150' fill='#FFB547' opacity='.18'/><circle r='105' fill='#FF8E3C' opacity='.3'/><circle r='72' fill='#FFC23D' stroke='#E06A2C' stroke-width='5'/>"
CLOUD = "<g fill='#F4F1FF' opacity='.9'><circle cx='-30' r='26'/><circle cx='0' cy='-12' r='32'/><circle cx='34' r='24'/><rect x='-56' y='0' width='114' height='22' rx='11'/></g>"
PLANE = (f"<path d='M-90 0 Q-90 -14 -70 -14 L80 -14 Q100 -14 106 0 Q100 14 80 14 L-70 14 Q-90 14 -90 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>"
         f"<path d='M-10 0 L-40 50 L-20 50 L30 0 Z' fill='#C9D2EE' stroke='{INK}' stroke-width='3'/><path d='M-80 -10 L-96 -44 L-80 -44 L-60 -12 Z' fill='#C9D2EE' stroke='{INK}' stroke-width='3'/>"
         + "".join(f"<circle cx='{x}' cy='-3' r='3.5' fill='#7FD1FF'/>" for x in range(-60, 80, 14))
         + f"<path d='M86 -10 L98 -10 L102 -3 L88 -3 Z' fill='#2B2840'/>")
GLOBE = ("<circle r='120' fill='#2F6FD6'/>"
         "<path d='M-70 -62 Q-40 -92 -8 -72 Q10 -42 -20 -22 Q-52 -10 -72 -32 Z' fill='#3FAE6A'/>"
         "<path d='M18 -22 Q60 -42 82 -2 Q72 40 40 52 Q18 32 24 0 Z' fill='#3FAE6A'/>"
         "<path d='M-62 28 Q-32 18 -20 50 Q-30 82 -60 72 Z' fill='#3FAE6A'/>"
         "<circle r='120' fill='none' stroke='#F2C48D' stroke-width='4'/>")
SHADE = "<path d='M0 -120 A120 120 0 0 1 0 120 A70 120 0 0 0 0 -120 Z' fill='#05040F' opacity='.32'/>"
LAT = "<path d='M-72 -96 Q0 -80 72 -96' stroke='#FFD27A' stroke-width='5' fill='none' stroke-dasharray='10 7'/>"
ORBIT = "<ellipse rx='175' ry='60' fill='none' stroke='#C8FF4D' stroke-width='5' stroke-dasharray='14 10'/>"
DOT = f"<circle r='11' fill='#C8FF4D' stroke='{INK}' stroke-width='3'/>"
HOUSE = (f"<path d='M20 560 L130 470 L240 560 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
         f"<rect x='40' y='560' width='180' height='250' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
         f"<rect x='150' y='690' width='50' height='120' fill='#8A5A3A' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='60' y='600' width='60' height='50' fill='#7FD1FF' stroke='{INK}' stroke-width='5'/>"
         f"<rect x='130' y='800' width='110' height='16' fill='#C9C4D8' stroke='{INK}' stroke-width='4'/>")
SANDBOX = (f"<rect x='250' y='744' width='230' height='60' rx='8' fill='#F2C94C' stroke='{INK}' stroke-width='6'/>"
           f"<rect x='250' y='734' width='230' height='16' rx='6' fill='#8A5A3A' stroke='{INK}' stroke-width='5'/>"
           f"<path d='M300 744 L310 724 L322 744 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='3'/>")
SAND = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#F2C94C' stroke='{INK}' stroke-width='2'/>" for x, y, r in [(0, 0, 14), (-30, -20, 10), (28, -26, 12), (-50, 4, 8), (52, 0, 9), (8, -46, 8)])
RUNWAY = (f"<path d='M200 960 L240 300 L300 300 L340 960 Z' fill='#3A3550' stroke='{INK}' stroke-width='5'/>"
          + "".join(f"<rect x='{266 - (y - 300) * 0.004}' y='{y}' width='{8 + (y - 300) * 0.02}' height='{14 + (y - 300) * 0.05}' fill='#F4F1FF'/>" for y in range(320, 940, 70)))
JET_TOP = (f"<path d='M0 -110 Q12 -100 12 -60 L12 60 L0 100 L-12 60 L-12 -60 Q-12 -100 0 -110 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
           f"<path d='M-12 -10 L-90 30 L-90 44 L-12 24 Z M12 -10 L90 30 L90 44 L12 24 Z' fill='#C9D2EE' stroke='{INK}' stroke-width='4'/>"
           f"<path d='M-8 70 L-36 96 L-8 90 Z M8 70 L36 96 L8 90 Z' fill='#C9D2EE' stroke='{INK}' stroke-width='3'/>")
GOGGLE_WIND = "".join(f"<path d='M{-120 + i * 8} {-40 + i * 22} L{120 - i * 5} {-40 + i * 22}' stroke='#F4F1FF' stroke-width='5' stroke-linecap='round' opacity='.5'/>" for i in range(5))
TEAR = "<path d='M0 -10 Q8 0 5 7 Q0 11 -5 7 Q-8 0 0 -10 Z' fill='#7FD1FF' stroke='#3F86C6' stroke-width='2'/>"
ALT = (f"<rect x='-20' y='-260' width='40' height='520' rx='18' fill='#2B2840' stroke='#7FD1FF' stroke-width='5'/>"
       + "".join(f"<path d='M20 {-240 + i * 48} L44 {-240 + i * 48}' stroke='#7FD1FF' stroke-width='4'/><text x='52' y='{-232 + i * 48}' {FONT} font-size='22' fill='#7FD1FF'>{10 - i} KM</text>" for i in range(11)))
LUNG = (f"<path d='M-14 -120 L-14 -60 Q-40 -100 -90 -70 Q-140 -20 -130 70 Q-120 120 -60 110 Q-20 100 -16 40 Z' fill='#3A3350' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M14 -120 L14 -60 Q40 -100 90 -70 Q140 -20 130 70 Q120 120 60 110 Q20 100 16 40 Z' fill='#3A3350' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M-128 60 Q-120 118 -60 110 Q-20 102 -16 50 Z' fill='#7FD1FF'/><path d='M128 60 Q120 118 60 110 Q20 102 16 50 Z' fill='#7FD1FF'/>"
        f"<path d='M-14 -120 L-14 -60 Q-40 -100 -90 -70 Q-140 -20 -130 70 Q-120 120 -60 110 Q-20 100 -16 40 Z' fill='none' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<path d='M14 -120 L14 -60 Q40 -100 90 -70 Q140 -20 130 70 Q120 120 60 110 Q20 100 16 40 Z' fill='none' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
        f"<rect x='-16' y='-170' width='32' height='60' rx='12' fill='#C9C4D8' stroke='{INK}' stroke-width='6'/>")
FROST = "".join(f"<path d='M0 -{r} L0 {r} M-{r} 0 L{r} 0 M-{r*0.7:.0f} -{r*0.7:.0f} L{r*0.7:.0f} {r*0.7:.0f} M{r*0.7:.0f} -{r*0.7:.0f} L-{r*0.7:.0f} {r*0.7:.0f}' stroke='#DDF3FF' stroke-width='4' stroke-linecap='round'/>" for r in [18])
SPIRAL = "<path d='M0 0 Q20 -20 30 0 Q30 40 -10 40 Q-50 30 -40 -10 Q-30 -60 20 -60' stroke='#FFD27A' stroke-width='6' fill='none' stroke-linecap='round'/>"
OCEAN = ("<rect x='0' y='620' width='540' height='340' fill='#2F6FD6'/>"
         + "".join(f"<path d='M{x} {y} q20 -12 40 0 t40 0' stroke='#9FD0FF' stroke-width='4' fill='none'/>" for x, y in [(30, 680), (220, 700), (400, 670), (110, 760), (330, 790), (60, 860), (260, 880), (440, 840)]))
SPRAY = "".join(f"<circle cx='{-i * 26}' cy='{-((i * 37) % 30)}' r='{9 - i}' fill='#DDF3FF' opacity='.85'/>" for i in range(7))
GULL = (f"<path d='M-46 0 Q-24 -30 0 -4 Q24 -30 46 0' stroke='{INK}' stroke-width='9' fill='none' stroke-linecap='round'/>"
        f"<path d='M-46 0 Q-24 -30 0 -4 Q24 -30 46 0' stroke='#F4F1FF' stroke-width='4' fill='none' stroke-linecap='round'/>"
        f"<ellipse cx='0' cy='2' rx='12' ry='8' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/><path d='M10 2 L20 4 L10 6 Z' fill='#FFB547'/>")
WINDSHIELD = (f"<path d='M-200 60 Q-180 -90 0 -110 Q180 -90 200 60 Z' fill='#7FD1FF' fill-opacity='.35' stroke='{INK}' stroke-width='10'/>"
              f"<path d='M0 -110 L0 60' stroke='{INK}' stroke-width='10'/>")
CRACK = ("<path d='M-90 -40 L-60 -20 L-80 10 M-60 -20 L-30 -34 L-10 -10 M-60 -20 L-50 20 L-70 50 M-30 -34 L-20 -70 M-10 -10 L20 0'"
         " stroke='#F4F1FF' stroke-width='5' fill='none' stroke-linecap='round'/>")
PINES = "".join(f"<path d='M{x} {y} l-{w} {w*2.2:.0f} l{w*2} 0 Z' fill='#1C2A3A' stroke='{INK}' stroke-width='3'/>" for x, y, w in [(30, 700, 30), (90, 690, 36), (160, 720, 26), (380, 700, 34), (450, 685, 38), (515, 715, 28)])
ARROW = f"<path d='M-60 0 L40 0 M20 -20 L44 0 L20 20' stroke='#C8FF4D' stroke-width='10' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
ARROW_L = f"<g transform='scale(-1,1)'>{ARROW.replace('#C8FF4D', '#FFD27A')}</g>"


# ---------- helpers ----------
def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def flyer(x, y, scale=1.15, face="happy", **kw):
    # Superman pose: arms forward, body horizontal, facing right
    kw.setdefault("rot", 80)
    return hero(x, y, scale, pose="reach_up", face=face, shadow=False, **kw)


def clouds(sid, n, y0=420, speed=300, dur=8):
    out = []
    for i in range(n):
        x = 100 + i * 190
        out.append({"id": f"{sid}{i}", "x": x, "y": y0 + (i % 2) * 260, "scale": 1.2 + 0.3 * (i % 2), "svg": CLOUD,
                    "anim": {"drift": [-speed, 0]}})
    return out


def mtitle(at, until, text, small=None, color="#FFD27A", size=74, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def marker(at, until, text, label=None, color="#C8FF4D"):
    d = {"type": "marker", "at": at, "until": until, "text": text, "color": color}
    if label:
        d["label"] = label
    return d


def opening_like(start=None, sunset=False, **kw):
    s = {"bg": "dusk" if sunset else "sky", "camera": "drift",
         "fx": [{"type": "speedlines", "dir": "left", "n": 12, "speed": 1.8}],
         "objects": clouds("c" + ("z" if sunset else "a"), 3, y0=470, speed=420),
         "actors": [flyer(110, 640, 1.2)]}
    if sunset:
        s["objects"] = [{"id": "sz", "x": 400, "y": 560, "scale": 1.2, "svg": SUNSET, "anim": {"pulse": 0.04, "period": 2.0}}] + s["objects"]
        s["fx"].append({"type": "rays", "x": 400, "y": 560, "spin": 6, "opacity": 0.16, "color": "#FFB547"})
    if start:
        s["start"] = start
    s.update(kw)
    return s


scenes = [
    # 1 you, flying flat out through the clouds
    opening_like(transition="none", cam_start={"zoom": 1.3, "cx": 220, "cy": 620},
                 cam=[{"at": 0, "zoom": 1.0, "cx": 270, "cy": 600, "dur": 2.0, "ease": "out"}]),
    # 2 teaser: the Sun standing still
    {"start": "Fast enough to make", "bg": "desert", "camera": "zoom_in", "cx": 270, "cy": 520, "zoom": 1.25, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "rays", "x": 270, "y": 520, "spin": 10, "opacity": 0.2, "color": "#FFD27A"}, {"type": "dust", "n": 16}],
     "objects": [{"id": "s2", "x": 270, "y": 520, "scale": 1.1, "svg": SUN, "anim": {"pulse": 0.05, "period": 1.2}}]},
    # 3 front step: jump, gone
    {"start": "Second one", "bg": "city_day", "props": HOUSE, "camera": "static", "transition": "cut",
     "fx": [{"type": "dust", "n": 10}],
     "actors": [hero(190, 812, 1.15, pose="crouch", face="determined", shadow=True,
                     keys=[{"at": "you jump", "pose": "jump", "dur": 0.12, "lift": 40},
                           {"at": "you jump+0.2", "pose": "reach_up", "rot": 80, "x": 700, "y": 600, "lift": 0, "dur": 0.35, "ease": "in", "sfx": "swish"}])],
     "objects": [{"id": "trail3", "x": 330, "y": 640, "opacity": 0, "svg": "<path d='M-200 0 L200 0' stroke='#F4F1FF' stroke-width='14' stroke-linecap='round'/>",
                  "keys": [{"at": "you jump+0.3", "opacity": 0.8, "dur": 0.1}, {"at": "already gone", "opacity": 0, "dur": 0.8}]}]},
    # 4 the whole city blurs past (tiny you)
    {"start": "Second ten", "bg": "city_day", "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "left", "n": 14, "speed": 2.2}],
     "actors": [flyer(-40, 560, 0.6, keys=[{"at": "Second ten", "x": 620, "dur": 2.2, "ease": "linear"}])]},
    # 5 closeup: eyes streaming in the wind
    {"start": "eyes streaming", "bg": "void", "camera": "static", "cam_start": {"zoom": 1.9, "cx": 300, "cy": 500}, "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "left", "n": 16, "speed": 2.6}],
     "objects": [{"id": "w5", "x": 270, "y": 520, "svg": GOGGLE_WIND, "anim": {"drift": [-260, 0], "flicker": 0.4}, "front": True},
                 {"id": "t5a", "x": 230, "y": 520, "svg": TEAR, "front": True, "anim": {"drift": [-180, 40]}},
                 {"id": "t5b", "x": 250, "y": 540, "svg": TEAR, "front": True, "anim": {"drift": [-220, 20]}}],
     "actors": [flyer(70, 660, 1.2, face="worried", keys=[{"at": "twice as fast", "face": "shocked", "dur": 0.12}])]},
    # 6 trying to land in the park
    {"start": "Minute one", "bg": "day_park", "props": SANDBOX, "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "left", "n": 8, "speed": 1.6}],
     "actors": [flyer(-30, 470, 0.9, face="determined", keys=[{"at": "land in the park", "x": 200, "y": 600, "dur": 1.6, "ease": "out"}])]},
    # 7 a jet needs 2 km of runway
    {"start": "A jet needs", "bg": "void", "props": RUNWAY, "camera": "tilt_up", "from_y": 760, "to_y": 480, "zoom": 1.2, "transition": "zoom",
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "j7", "x": 270, "y": 860, "scale": 1.0, "svg": JET_TOP,
                  "keys": [{"at": "A jet needs", "y": 440, "scale": 0.6, "dur": 3.0, "ease": "out"}]}]},
    # 8 you have a sandbox (crash)
    {"start": "You have a sandbox", "bg": "day_park", "props": SANDBOX, "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 18, "color": "#F2C94C"}],
     "objects": [{"id": "sd8", "x": 370, "y": 730, "opacity": 0, "scale": 0.5, "svg": SAND, "front": True,
                  "keys": [{"at": "a sandbox", "opacity": 1, "scale": 1.6, "dur": 0.3, "ease": "out"}]}],
     "actors": [flyer(120, 620, 1.0, face="shocked",
                      keys=[{"at": "You have", "x": 360, "y": 760, "rot": 100, "dur": 0.4, "ease": "in"},
                            {"at": "a sandbox", "pose": "sit", "rot": 0, "y": 770, "face": "bored", "dur": 0.2}])]},
    # 9 climb to ten kilometers
    {"start": "Minute ten", "bg": "void", "camera": "tilt_up", "from_y": 760, "to_y": 420, "zoom": 1.15, "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "warp", "x": 270, "y": 200, "n": 40, "speed": 1.4, "color": "#7FD1FF"}],
     "objects": [{"id": "alt9", "x": 110, "y": 560, "svg": ALT, "opacity": 0.9}],
     "actors": [hero(320, 900, 0.9, pose="reach_up", face="determined", shadow=False,
                     keys=[{"at": "Minute ten", "y": 420, "dur": 3.2, "ease": "out"}])]},
    # 10 the airliner, the pilot
    {"start": "where airliners fly", "bg": "sky", "camera": "static", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 2.0, "opacity": 0.6}],
     "cam": [{"at": "He does not wave back", "zoom": 2.4, "cx": 450, "cy": 520, "dur": 0.5, "ease": "out"}],
     "objects": [{"id": "pl10", "x": 280, "y": 520, "scale": 2.0, "svg": PLANE, "anim": {"bob": 4, "period": 1.6}}],
     "actors": [flyer(150, 660, 0.9, face="happy", keys=[{"at": "wave at a pilot", "pose": "wave", "rot": 0, "dur": 0.2}])]},
    # 11 minus fifty
    {"start": "Up here it's about", "bg": "snow", "camera": "drift", "transition": "cut",
     "fx": [{"type": "snow", "n": 60, "speed": 2.5}, {"type": "speedlines", "dir": "left", "n": 6, "speed": 1.2}],
     "objects": [{"id": "f11a", "x": 230, "y": 520, "svg": FROST, "front": True, "opacity": 0, "keys": [{"at": "minus fifty", "opacity": 1, "dur": 0.4}], "anim": {"spin": 40}},
                 {"id": "f11b", "x": 330, "y": 600, "svg": FROST, "front": True, "opacity": 0, "keys": [{"at": "minus fifty+0.3", "opacity": 1, "dur": 0.4}], "anim": {"spin": -40}}],
     "actors": [flyer(220, 640, 1.1, face="worried")]},
    # 12 a quarter of the air
    {"start": "every breath holds", "bg": "lab", "camera": "push", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 600, "r": 70, "period": 1.4, "color": "#7FD1FF"}, {"type": "bubbles", "n": 10, "color": "#7FD1FF"}],
     "objects": [{"id": "lg12", "x": 270, "y": 610, "scale": 1.5, "svg": LUNG, "anim": {"pulse": 0.05, "period": 1.6}}]},
    # 13 dizzy, dive back down
    {"start": "Within a minute", "bg": "sky", "camera": "drift", "transition": "cut",
     "fx": [{"type": "glitch"}, {"type": "clouds", "speed": 1.0, "opacity": 0.5}],
     "cam": [{"at": "your head starts to spin", "rot": 8, "dur": 0.8}, {"at": "your head starts to spin+0.8", "rot": -8, "dur": 0.8},
             {"at": "so you dive back down", "rot": 0, "dur": 0.3}],
     "objects": [{"id": "sp13", "x": 230, "y": 430, "svg": SPIRAL, "front": True, "anim": {"spin": 360}}],
     "actors": [hero(230, 640, 1.15, pose="tired", face="worried", rot=20, shadow=False,
                     keys=[{"at": "so you dive back down", "pose": "dive", "face": "determined", "rot": 150, "y": 1100, "dur": 0.9, "ease": "in", "sfx": "whoosh"}])]},
    # 14 skimming the ocean, the seagull
    {"start": "Hour six", "bg": "dusk", "props": OCEAN, "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "speedlines", "dir": "left", "n": 10, "speed": 2.0}],
     "objects": [{"id": "spr14", "x": 150, "y": 625, "svg": SPRAY, "anim": {"flicker": 0.5, "bob": 4, "period": 0.3}},
                 {"id": "gu14", "x": 620, "y": 520, "scale": 1.3, "svg": GULL, "anim": {"bob": 8, "period": 0.5},
                  "keys": [{"at": "every seagull", "x": 360, "y": 560, "scale": 2.2, "dur": 0.7, "ease": "in"}]}],
     "actors": [flyer(200, 600, 1.0, face="determined", keys=[{"at": "is a danger", "face": "shocked", "dur": 0.12}])]},
    # 15 cracked windshield
    {"start": "because at this speed", "bg": "night_city", "camera": "zoom_in", "zoom": 1.3, "cx": 270, "cy": 560, "transition": "flash",
     "fx": [{"type": "alarm", "period": 0.9, "color": "#FF6B6B"}],
     "objects": [{"id": "ws15", "x": 270, "y": 580, "scale": 1.1, "svg": WINDSHIELD},
                 {"id": "cr15", "x": 270, "y": 560, "scale": 0.4, "opacity": 0, "svg": CRACK, "front": True,
                  "keys": [{"at": "can crack", "opacity": 1, "scale": 1.6, "dur": 0.15, "ease": "out", "sfx": "glitch"}]}]},
    # 16 back on your front step
    {"start": "Hour forty", "bg": "city_day", "props": HOUSE, "camera": "push", "transition": "cut",
     "fx": [{"type": "dust", "n": 14}],
     "actors": [flyer(620, 500, 0.9, face="happy", flip=True,
                      keys=[{"at": "Hour forty", "x": 300, "y": 812, "rot": 0, "pose": "idle", "dur": 1.0, "ease": "out"},
                            {"at": "you're back on", "pose": "cheer", "dur": 0.15}])]},
    # 17 all the way around Earth (tiny dot orbiting)
    {"start": "You just flew", "bg": "earth_orbit", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 1.8, "transition": "zoom",
     "fx": ["stars"],
     "objects": [{"id": "g17", "x": 270, "y": 560, "scale": 1.3, "svg": GLOBE + SHADE, "anim": {"spin": 30}},
                 {"id": "o17", "x": 270, "y": 560, "svg": ORBIT, "anim": {"spin": -40}},
                 {"id": "d17", "x": 445, "y": 560, "svg": DOT, "front": True,
                  "keys": [{"at": "You just flew", "x": 270, "y": 620, "dur": 1.2, "ease": "linear"},
                           {"at": "You just flew+1.2", "x": 95, "y": 560, "dur": 1.2, "ease": "linear"},
                           {"at": "You just flew+2.4", "x": 270, "y": 500, "dur": 1.2, "ease": "linear"}]}]},
    # 18 sunset over Canada, heading west
    {"start": "So at sunset", "bg": "dusk", "props": PINES, "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "right", "n": 10, "speed": 1.8}, {"type": "rays", "x": 150, "y": 620, "spin": 5, "opacity": 0.16, "color": "#FFB547"}],
     "objects": [{"id": "s18", "x": 150, "y": 640, "scale": 1.0, "svg": SUNSET, "anim": {"drift": [0, 10]}}],
     "actors": [flyer(380, 520, 0.9, face="determined", flip=True, rot=-80)]},
    # 19 the Sun stops
    {"start": "and the Sun stops", "bg": "desert", "camera": "static", "cam_start": {"zoom": 1.6, "cx": 270, "cy": 560}, "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 540, "spin": 4, "opacity": 0.22, "color": "#FFB547"}, {"type": "pulse", "x": 270, "y": 540, "r": 90, "period": 1.2, "color": "#FFD27A"}],
     "objects": [{"id": "s19", "x": 270, "y": 600, "scale": 1.2, "svg": SUNSET, "anim": {"drift": [0, 40]},
                  "keys": [{"at": "stops moving", "stop_anim": True, "dur": 0.1}]}]},
    # 20 the ground spins as fast as you
    {"start": "Because up there", "bg": "space", "camera": "zoom_in", "cx": 270, "cy": 560, "zoom": 1.3, "transition": "cut",
     "fx": ["stars"],
     "objects": [{"id": "g20", "x": 270, "y": 600, "scale": 1.6, "svg": GLOBE + LAT, "anim": {"sway": 6, "period": 2.4}},
                 {"id": "a20a", "x": 300, "y": 400, "svg": ARROW, "front": True, "anim": {"pulse": 0.08, "period": 0.8}},
                 {"id": "a20b", "x": 240, "y": 360, "svg": ARROW_L, "front": True, "opacity": 0,
                  "keys": [{"at": "the same as you", "opacity": 1, "dur": 0.3}], "anim": {"pulse": 0.08, "period": 0.8}}]},
    # 21 loop: flying, forever sunset (echoes the opening)
    opening_like(start="As long as you keep", sunset=True, transition="whip", whip_dir="left"),
]

hud = [
    mtitle(0.05, "Fast enough to make", "FLY AT 1,000 KM/H?", small="WHAT IF YOU COULD", size=44, captions=False),
    marker("Second one", "you jump", "1", label="SECOND"),
    marker("Second ten", "eyes streaming", "10", label="SECONDS"),
    {"type": "compare", "at": "twice as fast", "until": "Minute one", "label": "WIND IN YOUR FACE",
     "a": ["Strongest tornado", "~480 km/h", 0.48], "b": ["You", "1,000 km/h", 1.0]},
    mtitle("two kilometers", "You have a sandbox", "2 KM", small="OF RUNWAY TO STOP", color="#C8FF4D", size=96),
    marker("Minute ten", "where airliners fly", "10", label="MINUTES"),
    mtitle("minus fifty", "every breath holds", "-50°C", color="#7FD1FF", size=110),
    mtitle("a quarter of the air", "Within a minute", "1/4", small="OF THE AIR", color="#7FD1FF", size=110),
    marker("Hour six", "every seagull", "6", label="HOURS"),
    marker("Hour forty", "you're back on", "40", label="HOURS"),
    mtitle("all the way around", "So at sunset", "40,000 KM", small="AROUND THE EARTH", color="#C8FF4D", size=80),
    mtitle("the Sun stops", "Because up there", "THE SUN STOPS", color="#7FD1FF", size=80, sfx="thud"),
    mtitle("the sunset never ends", 999, "ENDLESS SUNSET", color="#FFD27A", size=70),
]

ep.update({
    "voiceover": "voiceover.wav",
    "music": [{"track": "music/fate.mp3", "at": 0},
              {"track": "music/unknown.mp3", "at": "Up here it's about"},
              {"track": "music/daybreak.mp3", "at": "So at sunset"}],
    "music_db_below_voice": 20,
    "thumbnail": "the Sun stops",
    "accent": "#C8FF4D",
    "highlights": {"thousand kilometers": "green", "strongest tornado": "amber", "minus fifty": "amber", "never ends": "green"},
    "shakes": [{"at": "a sandbox", "amp": 14, "dur": 0.4, "sfx": "thud"},
               {"at": "can crack", "amp": 16, "dur": 0.45},
               {"at": "stops moving", "amp": 8, "dur": 0.35, "sfx": ""}],
    "flashes": [{"at": "and the Sun stops", "dur": 0.15, "color": "#FFF0C2"}],
    "hud": hud,
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
