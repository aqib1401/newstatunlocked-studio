import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"

# Two dark dots: all that is left of you (the backs of your eyes).
DOTS = (f"<circle cx='-16' cy='0' r='7' fill='{INK}' stroke='#9AA3C4' stroke-width='2'/>"
        f"<circle cx='16' cy='0' r='7' fill='{INK}' stroke='#9AA3C4' stroke-width='2'/>")
BIG_DOTS = (f"<circle cx='-38' cy='0' r='17' fill='{INK}' stroke='#BFE3FF' stroke-width='3'/>"
            f"<circle cx='38' cy='0' r='17' fill='{INK}' stroke='#BFE3FF' stroke-width='3'/>")
BLACKOUT = "<rect x='-40' y='-40' width='620' height='1040' fill='#05040A'/>"


def side_eye(op=1.0, retina="#2A1630"):
    """A side-view eyeball: cornea and lens on the left, retina at the back (right)."""
    return (f"<g opacity='{op}'>"
            f"<circle r='150' fill='#F4F1FF' stroke='{INK}' stroke-width='9'/>"
            f"<path d='M110 -100 A150 150 0 0 1 110 100' stroke='{retina}' stroke-width='26' fill='none'/>"
            f"<ellipse cx='-118' cy='0' rx='22' ry='58' fill='#7FD1FF' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-150 -62 Q-176 0 -150 62' stroke='{INK}' stroke-width='6' fill='#BFE3FF' opacity='.8'/>"
            f"<path d='M150 0 L230 20' stroke='#FF9EC4' stroke-width='16' stroke-linecap='round'/>"
            "</g>")


RAY = "<rect x='-34' y='-5' width='68' height='10' rx='5' fill='#FFD27A'/><circle cx='34' cy='0' r='8' fill='#FFF3A8'/>"


def ray_objs(pfx, stop, through_at=None):
    """Light dashes flying into the eye. They stop at the retina, or fly straight through."""
    out = []
    for k, (y, d) in enumerate([(470, 0.0), (520, 0.35), (560, 0.7), (600, 0.2), (650, 0.55)]):
        o = {"id": f"{pfx}{k}", "x": -60, "y": y, "svg": RAY,
             "anim": {"drift": [260, (560 - y) * 0.35], "period": 1.4}}
        if stop:
            o["anim"] = {"flicker": 0.3}
            o["keys"] = [{"at": stop + f"+{d:.2f}", "x": 350, "y": 560 + (y - 560) * 0.25, "dur": 0.9, "ease": "out"},
                         {"at": stop + f"+{d + 0.95:.2f}", "opacity": 0, "scale": 0.3, "dur": 0.2}]
        else:
            o["anim"] = {"flicker": 0.2}
            o["keys"] = [{"at": f"An invisible eye+{d * 2:.2f}", "x": 640, "dur": 1.8, "ease": "linear"}]
        out.append(o)
    return out


BRAIN_GREY = (f"<path d='M-70 12 Q-90 -40 -45 -60 Q-20 -90 12 -70 Q50 -90 72 -50 Q100 -12 70 26 Q64 58 26 54 Q0 70 -26 54 Q-70 58 -70 12 Z' "
              f"fill='#9AA3C4' stroke='{INK}' stroke-width='6'/>"
              f"<path d='M-44 -26 Q-20 -44 0 -26 Q20 -6 40 -26 M-50 12 Q-26 0 -6 16 Q20 32 44 10' fill='none' stroke='#6E7696' stroke-width='5'/>")
COOKIE = (f"<circle r='30' fill='#D9A066' stroke='{INK}' stroke-width='5'/>"
          f"<circle cx='-10' cy='-8' r='5' fill='#5A3A22'/><circle cx='9' cy='-12' r='4' fill='#5A3A22'/>"
          f"<circle cx='12' cy='10' r='5' fill='#5A3A22'/><circle cx='-8' cy='13' r='4' fill='#5A3A22'/>")
CHEWED = (f"<path d='M-34 -8 Q-30 -34 0 -32 Q18 -30 22 -16 Q8 -8 18 6 Q30 14 20 28 Q0 38 -24 26 Q-40 14 -34 -8 Z' fill='#D9A066' stroke='{INK}' stroke-width='5'/>"
          f"<circle cx='-14' cy='-10' r='5' fill='#5A3A22'/><circle cx='-6' cy='14' r='5' fill='#5A3A22'/>"
          f"<circle cx='34' cy='-28' r='7' fill='#D9A066' stroke='{INK}' stroke-width='3'/><circle cx='42' cy='4' r='5' fill='#D9A066' stroke='{INK}' stroke-width='3'/>")
GHOST_BODY = ("<g fill='none' stroke='#BFE3FF' stroke-width='4' stroke-dasharray='10 10' opacity='.35'>"
              "<circle cx='0' cy='-230' r='52'/><path d='M0 -178 L0 60 M0 -120 L-80 -10 M0 -120 L80 -10 M0 60 L-60 220 M0 60 L60 220'/></g>")
KITCHEN = (f"<rect x='0' y='620' width='540' height='26' fill='#C9C4D8' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='0' y='646' width='540' height='170' fill='#7A6A9A' stroke='{INK}' stroke-width='5'/>"
           + "".join(f"<rect x='{x}' y='668' width='110' height='120' rx='6' fill='#8C7BB0' stroke='{INK}' stroke-width='4'/>"
                     f"<rect x='{x+45}' y='690' width='20' height='8' rx='4' fill='{INK}'/>" for x in (20, 150, 280, 410))
           + f"<rect x='60' y='420' width='170' height='120' rx='8' fill='#BFE3FF' stroke='{INK}' stroke-width='6'/>"
           f"<path d='M145 420 L145 540 M60 480 L230 480' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='360' y='560' width='90' height='60' rx='8' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>")
DOG = (f"<g stroke='{INK}' stroke-width='5'>"
       f"<ellipse cx='0' cy='0' rx='60' ry='32' fill='#D9A066'/>"
       f"<rect x='-48' y='14' width='14' height='40' rx='6' fill='#D9A066'/><rect x='30' y='14' width='14' height='40' rx='6' fill='#D9A066'/>"
       f"<circle cx='62' cy='-30' r='30' fill='#D9A066'/>"
       f"<ellipse cx='50' cy='-56' rx='12' ry='22' fill='#8A5A3A' transform='rotate(-20 50 -56)'/>"
       f"<circle cx='72' cy='-36' r='5' fill='{INK}' stroke='none'/><circle cx='90' cy='-24' r='7' fill='{INK}' stroke='none'/>"
       f"<path d='M66 -12 L96 -14' stroke='{INK}' stroke-width='4'/></g>")


def dog(col):
    return DOG.replace("#D9A066", col)


DOG_HEAD = (f"<g stroke='{INK}' stroke-width='8'>"
            f"<ellipse cx='-40' cy='-120' rx='50' ry='100' fill='#8A5A3A' transform='rotate(18 -40 -120)'/>"
            f"<circle cx='0' cy='0' r='150' fill='#D9A066'/>"
            f"<ellipse cx='110' cy='60' rx='120' ry='80' fill='#E9C98A'/>"
            f"<circle cx='-20' cy='-40' r='16' fill='{INK}' stroke='none'/>"
            f"<ellipse cx='210' cy='30' rx='36' ry='28' fill='{INK}'/>"
            f"<path d='M120 120 Q170 130 210 100' fill='none'/></g>")
SCENT = "".join(f"<path d='M{-150 - k*60} {-60 + k*50} q30 -30 60 0 t60 0 t60 0' stroke='#C8FF4D' stroke-width='7' fill='none' stroke-linecap='round' opacity='.7'/>"
                for k in range(3))
STREET = (f"<rect x='-20' y='790' width='580' height='60' fill='#3A3350'/>"
          + "".join(f"<rect x='{x}' y='815' width='50' height='8' rx='4' fill='#F4F1FF' opacity='.6'/>" for x in range(0, 560, 100))
          + f"<rect x='-20' y='770' width='580' height='22' fill='#9AA3C4' stroke='{INK}' stroke-width='4'/>")
SPLASHES = "".join(f"<path d='M{x} {y} l-8 -10 M{x} {y} l8 -10 M{x} {y} l0 -13' stroke='#BFE3FF' stroke-width='3' stroke-linecap='round'/>"
                   for x, y in [(-50, -250), (-20, -286), (20, -284), (50, -252), (-62, -118), (62, -118), (-20, -150), (24, -150), (-70, -40), (70, -36)])
OUTLINE = ("<g fill='none' stroke='#E8F6FF' stroke-width='5' stroke-dasharray='4 9' stroke-linecap='round'>"
           "<circle cx='0' cy='-250' r='44'/><path d='M0 -206 L0 -60 M0 -170 L-66 -90 M0 -170 L66 -90 M0 -60 L-44 40 M0 -60 L44 40'/></g>"
           + SPLASHES)
SQUID = (f"<g stroke='#E8F6FF' stroke-width='4'>"
         f"<path d='M0 -200 Q60 -150 56 -20 Q50 60 0 80 Q-50 60 -56 -20 Q-60 -150 0 -200 Z' fill='#BFE3FF' fill-opacity='.18'/>"
         f"<path d='M-40 -170 L-90 -205 L-30 -140 M40 -170 L90 -205 L30 -140' fill='#BFE3FF' fill-opacity='.18'/>"
         + "".join(f"<path d='M{x} 78 Q{x + (k % 2) * 30 - 15} 150 {x + (k % 3) * 14 - 14} 220' fill='none' opacity='.6'/>" for k, x in enumerate(range(-36, 40, 12)))
         + "</g>"
         f"<ellipse cx='-26' cy='60' rx='18' ry='22' fill='{INK}' stroke='#FFD27A' stroke-width='3'/>"
         f"<ellipse cx='26' cy='60' rx='18' ry='22' fill='{INK}' stroke='#FFD27A' stroke-width='3'/>"
         f"<circle cx='-20' cy='52' r='5' fill='#F4F1FF'/><circle cx='32' cy='52' r='5' fill='#F4F1FF'/>")
SQUID_EYE = (f"<ellipse cx='0' cy='0' rx='120' ry='140' fill='{INK}' stroke='#FFD27A' stroke-width='6'/>"
             f"<circle cx='30' cy='-40' r='26' fill='#F4F1FF'/>")
GLOW_DOTS = "".join(f"<circle cx='{x}' cy='{150 + abs(x)//6}' r='16' fill='#9BF6FF' stroke='{INK}' stroke-width='3'/>" for x in (-80, -40, 0, 40, 80))


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def mtitle(at, until, text, small=None, color="#FFD27A", size=78, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def walker(i, x0, x1, at, dur, shirt, y=812, flip=False):
    return {"id": f"w{i}", "char": "extra", "shirt": shirt, "x": x0, "y": y, "scale": 0.85, "flip": flip,
            "pose": "walk_a", "keys": [{"at": at, "x": x1, "dur": dur, "cycle": "walk", "ease": "linear"}]}


scenes = [
    # 1. You, in a glow, dissolving into sparks.
    {"bg": "void", "transition": "none",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.16, "color": "#BFE3FF"},
            {"type": "embers", "n": 40, "speed": 1.6, "color": "#BFE3FF"}],
     "cam_start": {"zoom": 1.3, "cx": 270, "cy": 600},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 540, "dur": 3.0, "ease": "out"}],
     "objects": [{"id": "dd0", "x": 270, "y": 492, "svg": DOTS, "opacity": 0,
                  "keys": [{"at": "Completely", "opacity": 1, "dur": 0.6}]}],
     "actors": [hero(270, 760, 1.3, pose="cheer", face="happy", shadow=False,
                     keys=[{"at": 0.3, "pose": "cheer", "lift": 10, "dur": 0.4},
                           {"at": "Completely", "opacity": 0.4, "dur": 0.5},
                           {"at": "perfectly gone", "opacity": 0.0, "dur": 0.5}])]},
    # 2. The world goes black.
    {"start": "The moment you vanish", "bg": "night_city", "camera": "drift", "transition": "cut",
     "fx": ["stars", {"type": "glitch"}],
     "objects": [{"id": "bo", "x": 0, "y": 0, "front": True, "svg": BLACKOUT, "opacity": 0,
                  "keys": [{"at": "goes black", "opacity": 1, "dur": 0.25}]},
                 {"id": "bo2", "x": 0, "y": 0, "front": True, "svg": BLACKOUT, "opacity": 0,
                  "keys": [{"at": "goes black", "opacity": 0.7, "dur": 0.25}]}]},
    # 3. Blind: dots of light pulse in the dark, out of reach.
    {"start": "You're not in a dark room", "bg": "void", "camera": "static", "transition": "none",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 60, "period": 1.2, "color": "#3A3350"}, {"type": "dust", "n": 14}],
     "props": "<rect x='-40' y='-40' width='620' height='1040' fill='#05040A' opacity='.75'/>",
     "objects": [{"id": "qq", "x": 270, "y": 560, "svg": f"<text x='0' y='30' text-anchor='middle' font-size='110' font-weight='900' fill='#3A3350'>?</text>",
                  "anim": {"bob": 10, "period": 1.6, "sway": 6}}]},
    # 4. To see, the eye must stop light: rays fly in and are caught by the retina.
    {"start": "Because to see", "bg": "void", "camera": "zoom_in", "zoom": 1.15, "cx": 290, "cy": 560, "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 4, "opacity": 0.1, "color": "#FFD27A"}],
     "objects": [{"id": "eye1", "x": 290, "y": 560, "svg": side_eye(), "anim": {"bob": 4, "period": 2.0}},
                 {"id": "br1", "x": 470, "y": 640, "scale": 0.6, "svg": BRAIN_GREY.replace("#9AA3C4", "#FF9EC4").replace("#6E7696", "#D45C8E"),
                  "anim": {"pulse": 0.06, "period": 0.6}}] + ray_objs("r", "Because to see")},
    # 5. An invisible eye: the light passes straight through; the brain stays grey.
    {"start": "An invisible eye", "bg": "lab", "camera": "pan_left", "transition": "cut",
     "objects": [{"id": "eye2", "x": 290, "y": 560, "svg": side_eye(0.22, "#9AA3C4")},
                 {"id": "br2", "x": 470, "y": 640, "scale": 0.6, "svg": BRAIN_GREY, "anim": {"sway": 3, "period": 2.0}}]
     + ray_objs("t", None)},
    # 6. The trick: two tiny dots appear in the dark.
    {"start": "So you learn the only trick", "bg": "void", "camera": "closeup", "focus_y": 520, "zoom": 1.6, "cx": 270, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 520, "r": 50, "period": 1.0, "color": "#BFE3FF"}],
     "props": "<rect x='-40' y='-40' width='620' height='1040' fill='#05040A' opacity='.6'/>",
     "objects": [{"id": "dd1", "x": 270, "y": 520, "svg": BIG_DOTS, "opacity": 0, "scale": 0.3,
                  "keys": [{"at": "You bring back", "opacity": 1, "scale": 1.0, "dur": 0.5, "ease": "back"}],
                  "anim": {"bob": 4, "period": 1.4}}]},
    # 7. The world switches back on: a busy street, two dots floating among people.
    {"start": "and the world switches", "bg": "city_day", "camera": "pan_right", "transition": "flash",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}],
     "props": STREET,
     "objects": [{"id": "dd2", "x": 250, "y": 540, "svg": DOTS, "anim": {"bob": 6, "period": 1.6}}],
     "actors": [walker(1, -60, 600, "and the world switches", 5.0, "#FF9EC4"),
                walker(2, 620, -80, "and the world switches+0.4", 5.5, "#6BCB77", flip=True)]},
    # 8. To everyone else: Mia leans in, squints at two floating dots.
    {"start": "To everyone else", "bg": "city_day", "camera": "closeup", "focus": "mia", "zoom": 1.8, "transition": "cut",
     "props": STREET,
     "objects": [{"id": "dd3", "x": 320, "y": 560, "svg": DOTS, "anim": {"bob": 5, "period": 1.3, "drift": [-6, 0]}}],
     "actors": [{"id": "mia", "char": "mia", "x": 190, "y": 812, "scale": 1.3, "pose": "idle", "face": "neutral", "look": 0.6,
                 "keys": [{"at": "To everyone else+0.3", "pose": "think", "face": "focused", "dur": 0.4},
                          {"at": "two little dark dots", "face": "shocked", "rot": 6, "dur": 0.2}]}]},
    # 9. Problem two: a cookie flies across the kitchen by itself.
    {"start": "Problem two", "bg": "warm_interior", "camera": "static", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "dust", "n": 16}],
     "props": KITCHEN,
     "objects": [{"id": "ck", "x": 405, "y": 548, "svg": COOKIE,
                  "keys": [{"at": "You grab a cookie", "y": 470, "dur": 0.4, "ease": "out"},
                           {"at": "fly across", "x": 120, "y": 430, "rot": -360, "dur": 1.4, "arc": 60, "ease": "inout"}],
                  "anim": {"bob": 6, "period": 0.5}}],
     "actors": [{"id": "mom", "char": "mom", "x": 150, "y": 812, "scale": 1.25, "pose": "idle", "face": "neutral", "look": 0.8,
                 "keys": [{"at": "your mom watches", "face": "shocked", "pose": "point", "dur": 0.15, "sfx": "boing"}]}]},
    # 10. The half-chewed cookie hanging inside an invisible body.
    {"start": "Then you eat it", "bg": "void", "camera": "reveal", "cx": 270, "cy": 520, "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 520, "spin": 6, "opacity": 0.12, "color": "#FFD27A"}, {"type": "dust", "n": 12}],
     "objects": [{"id": "gb", "x": 270, "y": 720, "svg": GHOST_BODY, "opacity": 0,
                  "keys": [{"at": "where your stomach", "opacity": 1, "dur": 0.6}]},
                 {"id": "dd4", "x": 270, "y": 480, "svg": DOTS, "anim": {"bob": 3, "period": 1.6}},
                 {"id": "cw", "x": 270, "y": 610, "scale": 1.6, "svg": CHEWED, "anim": {"bob": 6, "sway": 8, "period": 1.8}}]},
    # 11. Problem three: a giant dog nose sniffing scent trails.
    {"start": "Problem three", "bg": "day_park", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 14}],
     "objects": [{"id": "dh", "x": 160, "y": 560, "svg": DOG_HEAD, "anim": {"bob": 6, "period": 0.45}},
                 {"id": "sc", "x": 600, "y": 540, "svg": SCENT, "anim": {"drift": [-40, 0], "pulse": 0.08, "period": 0.8}}]},
    # 12. Every dog on the street turns and barks at nothing.
    {"start": "so every dog", "bg": "city_day", "camera": "pull", "transition": "cut",
     "fx": [{"type": "pulse", "x": 300, "y": 600, "r": 50, "period": 0.7, "color": "#FFB547"}],
     "props": STREET,
     "objects": [{"id": "d1", "x": 110, "y": 740, "svg": dog("#D9A066"), "anim": {"bob": 8, "period": 0.3}},
                 {"id": "d2", "x": 470, "y": 745, "scale": 0.9, "svg": f"<g transform='scale(-1 1)'>{dog('#F4F1FF')}</g>", "anim": {"bob": 8, "period": 0.34}},
                 {"id": "d3", "x": 250, "y": 760, "scale": 0.7, "svg": dog("#6E5A4A"), "anim": {"bob": 6, "period": 0.28}},
                 {"id": "dd5", "x": 300, "y": 560, "svg": DOTS, "anim": {"bob": 4, "period": 1.2}}]},
    # 13. Problem four: rain over the night city.
    {"start": "Problem four", "bg": "night_city", "camera": "tilt_down", "from_y": 380, "to_y": 620, "transition": "cut",
     "fx": [{"type": "rain", "n": 120, "speed": 1.4}, {"type": "clouds", "speed": 0.8, "opacity": 0.6, "y0": 120}],
     "props": STREET},
    # 14. A glittering outline of a person walking down the street.
    {"start": "and suddenly there's", "bg": "night_city", "camera": "closeup", "zoom": 1.5, "cx": 260, "focus_y": 640, "transition": "cut",
     "fx": [{"type": "rain", "n": 140, "speed": 1.5}],
     "props": STREET,
     "objects": [{"id": "ol", "x": 120, "y": 800, "front": True, "svg": OUTLINE, "anim": {"flicker": 0.25, "bob": 4, "period": 0.5},
                  "keys": [{"at": "and suddenly there's", "x": 380, "dur": 4.0, "ease": "linear"}]}]},
    # 15. Nature tried it: the deep ocean.
    {"start": "And here's the wild part", "bg": "underwater", "camera": "tilt_down", "from_y": 400, "to_y": 600, "transition": "zoom",
     "fx": [{"type": "bubbles", "n": 30}],
     "objects": [{"id": "sq0", "x": 300, "y": 520, "scale": 0.55, "svg": SQUID, "opacity": 0.8, "anim": {"bob": 12, "sway": 5, "period": 2.4, "drift": [-6, 0]}}]},
    # 16. Glass squid: see-through, except the eyes.
    {"start": "Glass squid", "bg": "underwater", "camera": "reveal", "cx": 270, "cy": 600, "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "bubbles", "n": 24}, {"type": "rays", "x": 270, "y": 200, "spin": 3, "opacity": 0.1, "color": "#9BF6FF"}],
     "objects": [{"id": "sq", "x": 270, "y": 560, "scale": 1.1, "svg": SQUID, "anim": {"bob": 10, "sway": 4, "period": 2.0}}]},
    # 17. Tiny lights under the eyes.
    {"start": "Some even hide", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 560, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 720, "r": 40, "period": 0.9, "color": "#9BF6FF"}, {"type": "bubbles", "n": 16}],
     "objects": [{"id": "se", "x": 270, "y": 520, "svg": SQUID_EYE, "anim": {"bob": 5, "period": 1.8}},
                 {"id": "gl", "x": 270, "y": 520, "svg": GLOW_DOTS, "opacity": 0,
                  "keys": [{"at": "under tiny lights", "opacity": 1, "dur": 0.4}], "anim": {"flicker": 0.4}}]},
    # 18. Loop: the same glowing void as the opening, just two dots left.
    {"start": "Because an eye", "bg": "void", "transition": "flash",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 10, "opacity": 0.16, "color": "#BFE3FF"},
            {"type": "embers", "n": 40, "speed": 1.6, "color": "#BFE3FF"}],
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 540},
     "cam": [{"at": "Because an eye", "zoom": 1.3, "cx": 270, "cy": 520, "dur": 3.0, "ease": "inout"}],
     "objects": [{"id": "dd9", "x": 270, "y": 492, "svg": DOTS, "anim": {"bob": 3, "period": 1.4}}]},
]

hud = [
    {"type": "title", "at": 0.05, "until": "The moment you vanish", "small": "WHAT IF YOU COULD", "text": "TURN INVISIBLE?", "color": "#BFE3FF", "size": 72, "top": 150},
    mtitle("You're blind", "Because to see", "BLIND.", color="#FF6B6B", size=120, captions=False, sfx="boom"),
    mtitle("your eyes have to stop light", "An invisible eye", "STOP LIGHT", small="TO SEE, YOUR EYES MUST", color="#FFD27A", size=80),
    {"type": "marker", "at": "Problem two", "until": "You grab a cookie", "label": "PROBLEM", "text": "2", "sub": "LUNCH"},
    mtitle("food stays visible", "Problem three", "VISIBLE", small="FOOD STAYS", sub="UNTIL IT'S DIGESTED", color="#FFB547", size=90),
    {"type": "marker", "at": "Problem three", "until": "You're invisible, but", "label": "PROBLEM", "text": "3", "sub": "DOGS"},
    {"type": "marker", "at": "Problem four", "until": "The first time it rains", "label": "PROBLEM", "text": "4", "sub": "RAIN"},
    mtitle("Glass squid", "Some even hide", "GLASS SQUID", small="SEE-THROUGH... EXCEPT THE EYES", color="#9BF6FF", size=80),
]

ep.update({
    "ep": 48,
    "voiceover": "voiceover.wav",
    "accent": "#BFE3FF",
    "show_ep": False,
    "thumbnail": "where your stomach should be",
    "highlights": {"the whole world goes black": "amber", "blind": "amber", "two little dark dots": "green",
                   "half-chewed cookie": "green", "glittering outline": "green", "except for their eyes": "green"},
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/now-or-never.mp3", "at": "The moment you vanish"},
              {"track": "music/find-you.mp3", "at": "Problem two"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "goes black", "amp": 14, "dur": 0.5},
               {"at": "barks at nothing", "amp": 10, "dur": 0.4, "sfx": ""}],
    "flashes": [{"at": "switches back on", "dur": 0.15, "color": "#fff"}],
    "sfx": [{"name": "glitch", "at": "goes black", "gain": 0.6},
            {"name": "chime", "at": "switches back on", "gain": 0.6}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
