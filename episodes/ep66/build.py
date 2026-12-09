import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
GLOW = "#FFD27A"
SUNC = "#FFB547"
CYAN = "#9BF6FF"
LIME = "#C8FF4D"
RED = "#FF6B6B"
SEA = "#3F8FD2"
LAND = "#6CC46A"
VEN = "#E8C27A"

# --- props -----------------------------------------------------------------
SUN = (f"<g><circle r='150' fill='{SUNC}' opacity='0.16'/><circle r='118' fill='{SUNC}' opacity='0.22'/>"
       f"<circle r='88' fill='{SUNC}' stroke='{INK}' stroke-width='7'/>"
       f"<path d='M-40 -30 Q-50 0 -36 30' stroke='#fff' stroke-width='9' fill='none' opacity='0.4' stroke-linecap='round'/></g>")
HILL_FRONT = (f"<path d='M-20 960 L-20 760 Q120 690 260 740 Q390 790 560 720 L560 960 Z' fill='#3A2C55' stroke='{INK}' stroke-width='6'/>")


def cal(day, col):
    return (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'><rect x='-120' y='-130' width='240' height='260' rx='22' fill='#F4F1FF'/>"
            f"<rect x='-120' y='-130' width='240' height='70' rx='22' fill='{col}'/><rect x='-120' y='-80' width='240' height='20' fill='{col}' stroke='none'/>"
            f"<path d='M-60 -150 L-60 -110 M60 -150 L60 -110' stroke-width='10' stroke-linecap='round'/></g>"
            f"<text x='0' y='60' text-anchor='middle' font-size='96' font-weight='900' fill='{INK}' font-family='Inter'>{day}</text>")


def clock(hand_rot=0):
    return (f"<g stroke='{INK}' stroke-width='7'><circle r='80' fill='#F4F1FF'/>"
            + "".join(f"<path d='M0 -70 L0 -58' transform='rotate({a})' stroke-width='6'/>" for a in range(0, 360, 30))
            + f"<path d='M0 0 L0 -46' stroke-width='8' stroke-linecap='round'/><circle r='7' fill='{INK}'/></g>")


CLOCK_HAND = f"<path d='M0 0 L0 -62' stroke='{RED}' stroke-width='6' stroke-linecap='round'/>"
HEAT = "".join(f"<path d='M{x} 700 q10 -20 0 -40 q-10 -20 0 -40' stroke='#FFE3A0' stroke-width='5' fill='none' opacity='0.5'/>" for x in (90, 200, 320, 430))
PAVE = (f"<path d='M-20 812 L560 812 L560 960 L-20 960 Z' fill='#E46F5E' opacity='0.55'/>"
        f"<path d='M-20 812 L560 812' stroke='{SUNC}' stroke-width='8'/>")
WINDOW = (f"<g stroke='{INK}' stroke-width='7'><rect x='300' y='440' width='170' height='210' fill='#FFE7A0'/>"
          f"<path d='M385 440 L385 650 M300 545 L470 545' stroke-width='6'/></g>"
          f"<circle cx='420' cy='490' r='30' fill='{SUNC}' stroke='{INK}' stroke-width='5'/>")
TABLE = f"<rect x='60' y='690' width='240' height='16' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/><rect x='170' y='706' width='20' height='110' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/>"
PUDDLE = f"<ellipse rx='150' ry='38' fill='{SEA}' stroke='{INK}' stroke-width='6'/>"
ICE = (f"<g><ellipse rx='150' ry='38' fill='#DFF7FF' stroke='{INK}' stroke-width='6'/>"
       f"<path d='M-90 -6 L-30 10 L10 -14 L70 8 M-40 18 L0 -2' stroke='#7FB8D8' stroke-width='5' fill='none'/></g>")
FLOWER = (f"<g stroke='{INK}' stroke-width='5'><path d='M0 0 L0 -90' stroke='#4E7A5A' stroke-width='7'/>"
          f"<circle cx='0' cy='-100' r='22' fill='#FF9EC4'/><circle cx='0' cy='-100' r='9' fill='{GLOW}'/></g>")
FROST = f"<circle r='26' fill='#DFF7FF' opacity='0.85'/>"

CONT = ("M-90 -70 Q-60 -110 -20 -95 Q10 -80 -10 -45 Q-30 -20 -60 -30 Q-100 -35 -90 -70 Z "
        "M30 -40 Q70 -60 100 -30 Q120 10 90 40 Q60 70 40 40 Q20 10 30 -40 Z "
        "M-80 30 Q-50 20 -40 50 Q-35 90 -70 100 Q-100 80 -80 30 Z")
GLOBE = (f"<g stroke='{INK}' stroke-linejoin='round'><circle r='150' fill='{SEA}' stroke-width='8'/>"
         f"<path d='{CONT}' fill='{LAND}' stroke-width='5'/>"
         f"<path d='M0 -150 A150 150 0 0 0 0 150 Z' fill='#0B0A24' opacity='0.72' stroke='none'/>"
         f"<circle r='150' fill='none' stroke-width='8'/></g>")
ARROW = (f"<path d='M-70 0 L50 0 M30 -20 L55 0 L30 20' stroke='#F4F1FF' stroke-width='10' fill='none' stroke-linecap='round' stroke-linejoin='round'/>")
HOT = f"<text x='0' y='0' text-anchor='middle' font-size='44' font-weight='900' fill='{SUNC}' stroke='{INK}' stroke-width='6' paint-order='stroke' font-family='Inter'>HOT</text>"
COLD = f"<text x='0' y='0' text-anchor='middle' font-size='44' font-weight='900' fill='{CYAN}' stroke='{INK}' stroke-width='6' paint-order='stroke' font-family='Inter'>COLD</text>"


def bed(col):
    return (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><rect x='-90' y='-20' width='180' height='40' rx='10' fill='{col}'/>"
            f"<rect x='-80' y='-40' width='50' height='24' rx='8' fill='#F4F1FF'/><path d='M-90 20 L-90 40 M90 20 L90 40'/></g>")


ZZ = f"<text x='0' y='0' font-size='54' font-weight='900' fill='{CYAN}' stroke='{INK}' stroke-width='6' paint-order='stroke' font-family='Inter'>Zz</text>"
MOONI = f"<g><circle r='60' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/><circle cx='22' cy='-14' r='54' fill='#141230'/></g>"
CURT_L = f"<rect x='-90' y='-150' width='90' height='300' fill='#3A2C55' stroke='{INK}' stroke-width='6'/>"
CURT_R = f"<rect x='0' y='-150' width='90' height='300' fill='#3A2C55' stroke='{INK}' stroke-width='6'/>"
BIGWIN = (f"<g stroke='{INK}' stroke-width='8'><rect x='120' y='330' width='300' height='330' fill='#BFE8FF'/>"
          f"<path d='M270 330 L270 660 M120 495 L420 495' stroke-width='6'/></g>"
          f"<rect x='100' y='310' width='340' height='16' rx='6' fill='#6B4A3A' stroke='{INK}' stroke-width='5'/>")
VENUS = (f"<g stroke='{INK}' stroke-linejoin='round'><circle r='120' fill='{VEN}' stroke-width='8'/>"
         f"<path d='M-110 -40 Q0 -70 110 -40 M-118 10 Q0 -20 118 10 M-100 60 Q0 30 100 60' stroke='#C99A4A' stroke-width='12' fill='none' opacity='0.8'/>"
         f"<circle r='120' fill='none' stroke-width='8'/></g>")
ORBIT = f"<ellipse cx='270' cy='560' rx='220' ry='120' fill='none' stroke='{CYAN}' stroke-width='4' stroke-dasharray='12 10' opacity='0.6'/>"
CAKE = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'><rect x='-110' y='-30' width='220' height='110' rx='14' fill='#FF9EC4'/>"
        f"<path d='M-110 0 Q-80 20 -55 0 Q-27 20 0 0 Q27 20 55 0 Q80 20 110 0' fill='none' stroke='#F4F1FF' stroke-width='12'/>"
        f"<rect x='-130' y='78' width='260' height='16' rx='8' fill='#F4F1FF'/>"
        f"<rect x='-8' y='-90' width='16' height='60' fill='{CYAN}'/></g>")
FLAME = f"<path d='M0 -128 Q14 -108 0 -92 Q-14 -108 0 -128 Z' fill='{SUNC}' stroke='{INK}' stroke-width='4'/>"


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def sun_obj(oid, x, y, s, **kw):
    o = {"id": oid, "x": x, "y": y, "scale": s, "svg": SUN, "anim": {"pulse": 0.03, "period": 1.6}}
    o.update(kw)
    return o


scenes = [
    # 1. The Sun crawling up over the hills (no hero). Title card.
    {"bg": "dusk", "camera": "zoom_in", "zoom": 1.12, "cx": 270, "cy": 620, "front_props": HILL_FRONT,
     "fx": [{"type": "rays", "x": 270, "y": 700, "spin": 4, "opacity": 0.14, "color": SUNC}, {"type": "dust", "n": 10}],
     "objects": [sun_obj("s1", 270, 790, 1.2, keys=[{"at": 0.1, "y": 640, "dur": 3.2, "ease": "linear"}])]},
    # 2. Monday morning: tiny you watch it rise.
    {"start": "You watch it", "bg": "day_park", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}],
     "objects": [sun_obj("s2", 380, 560, 0.7, keys=[{"at": "You watch it", "y": 470, "dur": 3.0, "ease": "linear"}]),
                 {"id": "c2", "x": 130, "y": 520, "scale": 0.55, "svg": cal("MON", RED), "anim": {"bob": 4, "period": 1.4}}],
     "actors": [hero(200, 815, 1.0, pose="idle", face="happy", look=0.7,
                     keys=[{"at": "Monday morning", "pose": "point", "dur": 0.15}])]},
    # 3. The calendar flips Mon -> Tue -> Wed, Sun stays put (no hero).
    {"start": "and it doesn't go down", "bg": "sky", "camera": "push", "transition": "whip",
     "fx": [{"type": "clouds", "speed": 2.2, "opacity": 0.6}],
     "objects": [sun_obj("s3", 400, 300, 0.6, anim={"spin": 10, "pulse": 0.04, "period": 1.2}),
                 {"id": "mon", "x": 250, "y": 560, "scale": 1.0, "svg": cal("MON", RED),
                  "keys": [{"at": "doesn't go down", "opacity": 0, "y": 600, "dur": 0.25}]},
                 {"id": "tue", "x": 250, "y": 560, "scale": 1.0, "opacity": 0, "svg": cal("TUE", SUNC),
                  "keys": [{"at": "doesn't go down", "opacity": 1, "dur": 0.2}, {"at": "until Wednesday", "opacity": 0, "y": 600, "dur": 0.25}]},
                 {"id": "wed", "x": 250, "y": 560, "scale": 1.0, "opacity": 0, "svg": cal("WED", LIME),
                  "keys": [{"at": "until Wednesday", "opacity": 1, "dur": 0.2, "sfx": "pop"}]}]},
    # 4. Fifty hours of daylight: giant Sun (no hero).
    {"start": "Fifty hours of daylight", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 600, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 10, "opacity": 0.2, "color": SUNC}, {"type": "embers", "n": 16}],
     "objects": [sun_obj("s4", 270, 600, 1.6)]},
    # 5. The ground soaks up heat for two days (no hero).
    {"start": "The ground soaks up", "bg": "desert", "camera": "pan_left", "transition": "cut", "props": "",
     "fx": [{"type": "embers", "n": 20, "color": "#FFE3A0"}, {"type": "dust", "n": 10, "color": "#E8A070"}],
     "objects": [{"id": "h5", "x": 0, "y": 0, "svg": HEAT, "anim": {"bob": 8, "period": 0.9}}]},
    # 6. Pavement too hot: you hop barefoot.
    {"start": "so by the second afternoon", "bg": "city_day", "camera": "drift", "transition": "cut", "props": PAVE,
     "fx": [{"type": "embers", "n": 18, "color": SUNC}],
     "actors": [hero(160, 812, 1.2, pose="idle", face="neutral",
                     keys=[{"at": "too hot", "pose": "jump", "face": "shocked", "lift": 40, "dur": 0.15},
                           {"at": "too hot+0.35", "lift": 0, "x": 230, "dur": 0.2},
                           {"at": "walk on barefoot", "pose": "jump", "lift": 45, "x": 300, "dur": 0.18},
                           {"at": "walk on barefoot+0.4", "lift": 0, "dur": 0.18},
                           {"at": "walk on barefoot+0.8", "lift": 40, "x": 360, "dur": 0.18}])]},
    # 7. Body clock: you yawn at lunch, the Sun still high.
    {"start": "Your body is wrecked", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 2.1, "transition": "cut",
     "props": WINDOW + TABLE,
     "fx": [{"type": "dust", "n": 12}],
     "objects": [{"id": "clk", "x": 400, "y": 360, "scale": 0.6, "svg": clock()},
                 {"id": "hand", "x": 400, "y": 360, "scale": 0.6, "svg": CLOCK_HAND, "anim": {"spin": 160}}],
     "actors": [hero(180, 812, 1.3, pose="sit", face="bored",
                     keys=[{"at": "yawning", "pose": "tired", "face": "sad", "dur": 0.3}])]},
    # 8. The Sun still climbing (no hero).
    {"start": "while the Sun is still climbing", "bg": "sky", "camera": "tilt_up", "from_y": 700, "to_y": 420, "zoom": 1.3, "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.4, "opacity": 0.55}],
     "objects": [sun_obj("s8", 270, 600, 0.9, keys=[{"at": "still climbing", "y": 420, "dur": 2.2, "ease": "linear"}])]},
    # 9. Night falls for fifty hours (no hero).
    {"start": "Then night falls", "bg": "snow", "camera": "drift", "transition": "flash",
     "fx": [{"type": "snow", "n": 40, "speed": 0.7}, "stars"],
     "objects": [{"id": "m9", "x": 410, "y": 450, "scale": 0.8, "svg": MOONI, "anim": {"bob": 5, "period": 2.4}}]},
    # 10. Gardens freeze, puddles turn to ice (no hero).
    {"start": "Gardens freeze", "bg": "forest", "camera": "push", "transition": "cut",
     "fx": [{"type": "snow", "n": 24, "speed": 0.5}],
     "objects": [{"id": "f1", "x": 120, "y": 820, "svg": FLOWER, "anim": {"sway": 4, "period": 1.6},
                  "keys": [{"at": "Gardens freeze", "rot": 25, "dur": 1.2, "ease": "out"}]},
                 {"id": "fr1", "x": 120, "y": 720, "scale": 0.1, "svg": FROST,
                  "keys": [{"at": "Gardens freeze+0.3", "scale": 1.2, "dur": 0.8}]},
                 {"id": "pd", "x": 320, "y": 790, "svg": PUDDLE, "anim": {"pulse": 0.02, "period": 1.0},
                  "keys": [{"at": "Puddles turn", "opacity": 0, "dur": 0.6}]},
                 {"id": "ice", "x": 320, "y": 790, "opacity": 0, "svg": ICE,
                  "keys": [{"at": "Puddles turn", "opacity": 1, "dur": 0.6, "sfx": "click"}]}]},
    # 11. Half-lit Earth: wind rushes from the cold side to the hot side (no hero).
    {"start": "Meanwhile, the sunny half", "bg": "space", "camera": "reveal", "cx": 270, "cy": 560, "zoom": 1.8, "transition": "zoom",
     "fx": ["stars", {"type": "speedlines", "dir": "right", "n": 18, "speed": 1.6}],
     "objects": [{"id": "g11", "x": 270, "y": 560, "svg": GLOBE, "anim": {"spin": 3}},
                 {"id": "hot", "x": 400, "y": 380, "svg": HOT, "anim": {"pulse": 0.08, "period": 0.8}},
                 {"id": "cold", "x": 140, "y": 380, "svg": COLD, "anim": {"pulse": 0.08, "period": 0.8}},
                 {"id": "a1", "x": 210, "y": 520, "svg": ARROW, "anim": {"drift": [40, 0]}, "keys": [{"at": "cold air rushes", "x": 230, "dur": 0.1}]},
                 {"id": "a2", "x": 190, "y": 620, "svg": ARROW, "anim": {"drift": [40, 0]}}]},
    # 12. Two sleeps every day, two every night (no hero).
    {"start": "So people adapt", "bg": "void", "camera": "static", "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 140, "period": 1.8, "color": CYAN}],
     "objects": [{"id": "su12", "x": 140, "y": 450, "scale": 0.55, "svg": SUN, "anim": {"spin": 12}},
                 {"id": "b1", "x": 360, "y": 410, "scale": 0.8, "opacity": 0, "svg": bed(SUNC), "keys": [{"at": "Two sleeps", "opacity": 1, "dur": 0.2, "sfx": "pop"}]},
                 {"id": "b2", "x": 360, "y": 500, "scale": 0.8, "opacity": 0, "svg": bed(SUNC), "keys": [{"at": "every daytime", "opacity": 1, "dur": 0.2}]},
                 {"id": "mo12", "x": 140, "y": 690, "scale": 0.7, "svg": MOONI, "anim": {"bob": 5, "period": 1.8}},
                 {"id": "b3", "x": 360, "y": 650, "scale": 0.8, "opacity": 0, "svg": bed(CYAN), "keys": [{"at": "two every night", "opacity": 1, "dur": 0.2, "sfx": "pop"}]},
                 {"id": "b4", "x": 360, "y": 740, "scale": 0.8, "opacity": 0, "svg": bed(CYAN), "keys": [{"at": "every night", "opacity": 1, "dur": 0.2}]}]},
    # 13. You sleeping in a sunbeam.
    {"start": "Sleeping in daylight", "bg": "cool_interior", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "dust", "n": 14}],
     "objects": [{"id": "z13", "x": 250, "y": 640, "svg": ZZ, "anim": {"bob": 10, "period": 1.2, "drift": [4, -6]}}],
     "actors": [hero(400, 790, 1.2, rot=-90, pose="idle", face="happy", shadow=False)]},
    # 14. Svalbard: the midnight Sun circles low over snowy mountains (no hero).
    {"start": "That part is already real", "bg": "snow", "camera": "pan_right", "transition": "whip",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 5, "opacity": 0.12, "color": SUNC}, {"type": "snow", "n": 12, "speed": 0.4}],
     "objects": [sun_obj("s14", 110, 600, 0.6, keys=[{"at": "Up north", "x": 270, "y": 540, "dur": 2.0, "ease": "linear"},
                                                    {"at": "doesn't set", "x": 430, "y": 600, "dur": 2.2, "ease": "linear"}])]},
    # 15. Thick blackout curtains slide shut (no hero).
    {"start": "so people sleep behind", "bg": "void", "camera": "push", "transition": "cut", "props": BIGWIN,
     "fx": [{"type": "rays", "x": 270, "y": 495, "spin": 6, "opacity": 0.15, "color": SUNC}],
     "objects": [{"id": "sw", "x": 330, "y": 420, "scale": 0.5, "svg": SUN, "anim": {"pulse": 0.05, "period": 1.0}},
                 {"id": "cl", "x": 120, "y": 495, "svg": CURT_L, "keys": [{"at": "thick blackout", "x": 270, "dur": 0.8, "ease": "out", "sfx": "swish"}]},
                 {"id": "cr", "x": 420, "y": 495, "svg": CURT_R, "keys": [{"at": "thick blackout", "x": 270, "dur": 0.8, "ease": "out"}]}]},
    # 16. Venus spinning very slowly (no hero).
    {"start": "And if a hundred hours", "bg": "space", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": ["stars", {"type": "rays", "x": 270, "y": 560, "spin": 3, "opacity": 0.1, "color": VEN}],
     "objects": [{"id": "v16", "x": 270, "y": 560, "scale": 1.3, "svg": VENUS, "anim": {"spin": 4, "bob": 4, "period": 2.6}}]},
    # 17. One spin vs one year: Venus on its orbit (no hero).
    {"start": "One spin there", "bg": "void", "camera": "pull", "transition": "cut", "props": ORBIT,
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 60, "period": 1.4, "color": SUNC}],
     "objects": [sun_obj("s17", 270, 560, 0.5),
                 {"id": "v17", "x": 50, "y": 560, "scale": 0.35, "svg": VENUS, "anim": {"spin": 2},
                  "keys": [{"at": "One spin there", "x": 270, "y": 680, "dur": 2.2, "ease": "linear"},
                           {"at": "trip around the Sun", "x": 490, "y": 560, "dur": 2.0, "ease": "linear"}]}]},
    # 18. A birthday on Venus: cake, confetti, you cheering.
    {"start": "So on Venus", "bg": "mars", "camera": "closeup", "focus": "hero", "zoom": 1.35, "transition": "cut",
     "fx": [{"type": "confetti", "n": 30}],
     "objects": [{"id": "cake", "x": 320, "y": 730, "scale": 0.8, "svg": CAKE},
                 {"id": "fl", "x": 320, "y": 730, "scale": 0.8, "svg": FLAME, "anim": {"flicker": 0.4, "sway": 6, "period": 0.5}}],
     "actors": [hero(150, 822, 1.2, pose="cheer", face="happy", look=0.5)]},
    # 19. Loop: the slow sunrise over the hills from the opening (no hero).
    {"start": "before the planet", "bg": "dusk", "camera": "zoom_in", "zoom": 1.12, "cx": 270, "cy": 620, "front_props": HILL_FRONT, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 700, "spin": 4, "opacity": 0.14, "color": SUNC}, {"type": "dust", "n": 10}],
     "objects": [sun_obj("s19", 270, 760, 1.2, keys=[{"at": "before the planet", "y": 800, "dur": 2.5, "ease": "linear"}])]},
]


def ttl(at, until, text, small=None, color=GLOW, size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


hud = [
    {"type": "title", "at": 0.05, "until": "You watch it", "small": "WHAT IF EVERY DAY WAS", "text": "100 HOURS?", "color": SUNC, "size": 84, "top": 150},
    ttl("Fifty hours of daylight", "The ground soaks", "50 HOURS", small="OF DAYLIGHT", color=SUNC, size=100),
    ttl("twenty-four hours", "while the Sun", "24 HOURS", small="YOUR BODY CLOCK", color=LIME, size=96),
    ttl("and lasts fifty hours", "Gardens freeze", "50 HOURS", small="OF NIGHT", color=CYAN, size=100),
    ttl("Svalbard", "so people sleep", "4 MONTHS", small="SVALBARD · SUN NEVER SETS", color=GLOW, size=76, captions=False),
    {"type": "compare", "at": "One spin there", "until": "So on Venus", "label": "VENUS · EARTH DAYS",
     "a": ["One spin", "243 days", 1.0], "b": ["One year", "225 days", 0.93]},
]

ep.update({
    "ep": 66,
    "voiceover": "voiceover.wav",
    "accent": SUNC,
    "show_ep": False,
    "thumbnail": "Fifty hours of daylight+0.6",
    "highlights": {"hundred hours": "amber", "Wednesday": "green", "fifty hours": "amber", "twenty-four hours": "green",
                   "too hot": "amber", "Svalbard": "green", "four months": "amber", "Venus": "green", "birthday": "amber"},
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "Then night falls"},
              {"track": "music/destiny.mp3", "at": "And if a hundred hours"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "wind howls", "amp": 14, "dur": 0.5},
               {"at": "before the planet", "amp": 10, "dur": 0.4, "sfx": ""}],
    "flashes": [{"at": "Then night falls", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
