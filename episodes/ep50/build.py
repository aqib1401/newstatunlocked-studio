import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FLOAT = {"shadow": False}


def ball(r, fill, bands=(), spots=(), sw=None):
    sw = sw or max(3, r * 0.045)
    s = f"<circle r='{r}' fill='{fill}' stroke='{INK}' stroke-width='{sw:.0f}'/>"
    s += f"<clipPath id='c{r}{fill[1:]}'><circle r='{r}'/></clipPath><g clip-path='url(#c{r}{fill[1:]})'>"
    for y, h, c in bands:
        s += f"<rect x='{-r}' y='{r*y:.0f}' width='{2*r}' height='{r*h:.0f}' fill='{c}'/>"
    for x, y, rr, c in spots:
        s += f"<ellipse cx='{r*x:.0f}' cy='{r*y:.0f}' rx='{r*rr:.0f}' ry='{r*rr*0.6:.0f}' fill='{c}' stroke='{INK}' stroke-width='{max(2, sw*0.6):.0f}'/>"
    s += f"<path d='M{-r*0.55:.0f} {-r*0.55:.0f} A{r} {r} 0 0 1 {r*0.2:.0f} {-r*0.95:.0f}' stroke='#FFFFFF' stroke-width='{max(3, r*0.06):.0f}' fill='none' opacity='.35' stroke-linecap='round'/>"
    s += "</g>" + f"<circle r='{r}' fill='none' stroke='{INK}' stroke-width='{sw:.0f}'/>"
    return s


def mercury(r):
    return ball(r, "#A9A3B5", spots=[(-0.35, -0.3, 0.2, "#8E879C"), (0.3, 0.15, 0.26, "#8E879C"), (-0.1, 0.5, 0.14, "#8E879C"), (0.45, -0.45, 0.1, "#8E879C")])


def venus(r):
    return ball(r, "#F2D27A", bands=[(-0.6, 0.18, "#E8B95A"), (-0.15, 0.12, "#F7E3A8"), (0.25, 0.2, "#E8B95A"), (0.65, 0.1, "#F7E3A8")])


def earth(r):
    k = r / 150
    return (f"<circle r='{r}' fill='#2F6FD6' stroke='{INK}' stroke-width='{max(3, 7*k):.0f}'/>"
            f"<g transform='scale({k:.3f})'>"
            f"<path d='M-100 -80 q50 -40 90 -10 q20 50 -20 80 q-40 30 -70 -10 z' fill='#6BCB77' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M30 20 q60 -20 80 30 q-10 70 -60 90 q-40 -50 -20 -120 z' fill='#6BCB77' stroke='{INK}' stroke-width='5'/></g>")


def mars(r):
    return ball(r, "#D9653B", spots=[(-0.3, -0.2, 0.25, "#B44A2A"), (0.35, 0.3, 0.2, "#B44A2A")], bands=[(-1.0, 0.18, "#F4F1FF")])


def jupiter(r):
    return ball(r, "#E0B07A", bands=[(-0.8, 0.14, "#C98B52"), (-0.45, 0.16, "#F2D9B0"), (-0.15, 0.18, "#B5763A"), (0.2, 0.15, "#F2D9B0"), (0.5, 0.17, "#C98B52")],
                spots=[(0.3, 0.28, 0.24, "#D2483A")])


def saturn_body(r):
    return ball(r, "#EBCB86", bands=[(-0.6, 0.16, "#D9AE5E"), (-0.1, 0.14, "#F5E2B0"), (0.35, 0.16, "#D9AE5E")])


def saturn(r):
    back = f"<ellipse rx='{r*2.1:.0f}' ry='{r*0.55:.0f}' fill='none' stroke='#D9C08A' stroke-width='{r*0.28:.0f}' opacity='.9'/>"
    front = (f"<path d='M{-r*2.1:.0f} 0 A{r*2.1:.0f} {r*0.55:.0f} 0 0 0 {r*2.1:.0f} 0' fill='none' stroke='#E8D3A0' stroke-width='{r*0.28:.0f}'/>"
             f"<path d='M{-r*2.1:.0f} 0 A{r*2.1:.0f} {r*0.55:.0f} 0 0 0 {r*2.1:.0f} 0' fill='none' stroke='{INK}' stroke-width='3' opacity='.5'/>")
    return f"<g transform='rotate(-14)'>{back}{saturn_body(r)}{front}</g>"


def uranus(r):
    ring = f"<ellipse rx='{r*0.35:.0f}' ry='{r*1.7:.0f}' fill='none' stroke='#BFEFF5' stroke-width='5' opacity='.8'/>"
    return ring + ball(r, "#8FE3EA", bands=[(-1.0, 0.25, "#B6F0F4")])


def neptune(r):
    return ball(r, "#3E6FF0", bands=[(-0.4, 0.12, "#5B8BFF"), (0.3, 0.1, "#2E55C9")], spots=[(-0.25, 0.1, 0.18, "#1E3A8F")])


SUN = ("".join(f"<rect x='-8' y='-150' width='16' height='40' rx='8' fill='#FFD27A' transform='rotate({i*30})'/>" for i in range(12))
       + f"<circle r='95' fill='#FFD27A' stroke='{INK}' stroke-width='6'/><circle r='70' fill='#FFE7A8'/>")
GLOW = lambda r, c, o=0.18: "".join(f"<circle r='{r*k:.0f}' fill='{c}' opacity='{o}'/>" for k in (1.0, 0.75, 0.5))


def door(open_=True, w=110, h=200):
    inner = (f"<rect x='{-w/2}' y='{-h}' width='{w}' height='{h}' fill='#0D0B1A'/>"
             + "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#F4F1FF'/>" for x, y, r in [(-30, -170, 3), (20, -140, 2), (-10, -90, 3), (35, -60, 2), (-35, -40, 2), (10, -185, 2)])
             + f"<circle cx='12' cy='-110' r='16' fill='#D9653B' stroke='{INK}' stroke-width='3'/>")
    frame = f"<rect x='{-w/2-10}' y='{-h-10}' width='{w+20}' height='{h+10}' fill='none' stroke='#6B4A3A' stroke-width='14'/>"
    leaf = (f"<path d='M{-w/2} {-h} L{-w/2-55} {-h+20} L{-w/2-55} -6 L{-w/2} 0 Z' fill='#8B5E3C' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='{-w/2-42}' cy='{-h/2}' r='5' fill='#FFD27A'/>") if open_ else ""
    glow = f"<rect x='{-w/2}' y='{-h}' width='{w}' height='{h}' fill='#7AA8FF' opacity='.18'/>"
    return inner + glow + frame + f"<rect x='{-w/2-10}' y='{-h-10}' width='{w+20}' height='{h+10}' fill='none' stroke='{INK}' stroke-width='4'/>" + leaf


HELMET = (f"<circle r='44' fill='#BFE3FF' opacity='.28' stroke='#F4F1FF' stroke-width='5'/>"
          f"<path d='M-26 -22 Q-10 -36 10 -34' stroke='#FFFFFF' stroke-width='6' fill='none' stroke-linecap='round' opacity='.8'/>"
          f"<rect x='-34' y='36' width='68' height='14' rx='6' fill='#D8D4E6' stroke='{INK}' stroke-width='3'/>")
BIG_HELMET = (f"<circle r='150' fill='#BFE3FF' opacity='.25' stroke='#F4F1FF' stroke-width='12'/>"
              f"<circle r='150' fill='none' stroke='{INK}' stroke-width='5'/>"
              f"<path d='M-90 -80 Q-40 -125 30 -120' stroke='#FFFFFF' stroke-width='16' fill='none' stroke-linecap='round' opacity='.8'/>"
              f"<rect x='-120' y='130' width='240' height='44' rx='14' fill='#D8D4E6' stroke='{INK}' stroke-width='5'/>"
              f"<circle cx='-60' cy='152' r='9' fill='#6BCB77'/><circle cx='-30' cy='152' r='9' fill='#FFD27A'/><circle cx='0' cy='152' r='9' fill='#FF6B6B'/>")
BEDROOM = (f"<rect x='330' y='560' width='150' height='250' rx='4' fill='none'/>"
           f"<rect x='40' y='700' width='170' height='60' rx='10' fill='#5B6CC9' stroke='{INK}' stroke-width='4'/>"
           f"<rect x='40' y='680' width='60' height='30' rx='8' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
           f"<rect x='50' y='760' width='12' height='50' fill='#6B4A3A'/><rect x='190' y='760' width='12' height='50' fill='#6B4A3A'/>")
GREY_GROUND = (f"<path d='M-20 690 Q140 660 270 690 T560 680 L560 980 L-20 980 Z' fill='#8E879C' stroke='{INK}' stroke-width='5'/>"
               + "".join(f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{rx*0.3:.0f}' fill='#6F6880' stroke='{INK}' stroke-width='3'/>" for x, y, rx in [(100, 760, 50), (330, 730, 34), (430, 820, 60), (220, 860, 40)]))
CRATER_SHADOW = (f"<path d='M-20 640 L560 640 L560 980 L-20 980 Z' fill='#4A4658'/>"
                 f"<path d='M-20 640 Q270 560 560 640 L560 700 Q270 630 -20 700 Z' fill='#2A2638' stroke='{INK}' stroke-width='4'/>")
VENUS_HAZE = (f"<rect x='-20' y='-20' width='580' height='1000' fill='#E8A33A' opacity='.55'/>"
              + "".join(f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{rx*0.28:.0f}' fill='#F7D27A' opacity='.6'/>" for x, y, rx in [(120, 300, 160), (420, 420, 190), (200, 560, 150), (460, 220, 120)])
              + f"<path d='M-20 760 L80 700 L160 740 L260 690 L360 740 L460 700 L560 750 L560 980 L-20 980 Z' fill='#9A5A2A' stroke='{INK}' stroke-width='5'/>")
RED_GROUND = (f"<rect x='-20' y='-20' width='580' height='1000' fill='#2A2A55'/>"
              f"<circle cx='270' cy='560' r='240' fill='#5BA8FF' opacity='.25'/><circle cx='270' cy='560' r='150' fill='#7FC0FF' opacity='.3'/>"
              f"<circle cx='270' cy='560' r='70' fill='#BFE3FF' opacity='.5'/><circle cx='270' cy='560' r='26' fill='#F4F1FF'/>"
              f"<path d='M-20 600 L60 570 L150 600 L240 575 L330 605 L430 570 L560 600 L560 980 L-20 980 Z' fill='#8A3A22' stroke='{INK}' stroke-width='5'/>"
              f"<path d='M-20 700 L560 690 L560 980 L-20 980 Z' fill='#B44A2A' stroke='{INK}' stroke-width='5'/>")
ORANGE_CLOUDS = "".join(f"<g fill='{c}' opacity='.9'><circle cx='{x}' cy='{y}' r='{r}'/><circle cx='{x+r*0.9:.0f}' cy='{y+10}' r='{r*0.8:.0f}'/><circle cx='{x-r*0.9:.0f}' cy='{y+12}' r='{r*0.7:.0f}'/></g>"
                        for x, y, r, c in [(100, 820, 70, '#E8B07A'), (420, 760, 80, '#C98B52'), (260, 900, 90, '#F2D9B0'), (480, 920, 60, '#E8B07A')])
STORM = ("".join(f"<ellipse rx='{230-k*38}' ry='{140-k*23}' fill='{c}' stroke='{INK}' stroke-width='4'/>"
                 for k, c in enumerate(['#D2483A', '#E0674A', '#C23A30', '#E88060', '#B5302A']))
         + f"<path d='M-150 0 Q-60 -80 40 -40 Q120 -10 60 50 Q-10 90 -60 30' stroke='#F2B09A' stroke-width='8' fill='none' opacity='.7'/>")
ICE = lambda w: (f"<path d='M{-w} 10 L{-w*0.7:.0f} {-w*0.5:.0f} L{w*0.2:.0f} {-w*0.7:.0f} L{w} {-w*0.2:.0f} L{w*0.8:.0f} {w*0.4:.0f} L{-w*0.4:.0f} {w*0.45:.0f} Z' "
                 f"fill='#DCEBFF' stroke='{INK}' stroke-width='4'/><path d='M{-w*0.5:.0f} {-w*0.3:.0f} L{w*0.1:.0f} {-w*0.45:.0f}' stroke='#FFFFFF' stroke-width='5' opacity='.8'/>")
BACK = lambda c: f"<rect x='-20' y='-20' width='580' height='1000' fill='{c}'/>"
BLANKET = f"<circle r='150' fill='#F7D27A' opacity='.35' stroke='#FFB547' stroke-width='6' stroke-dasharray='14 10'/>"
ARROW = lambda c: f"<path d='M0 -40 L0 40 M-18 22 L0 40 L18 22' stroke='{c}' stroke-width='9' fill='none' stroke-linecap='round'/>"
TINY_SUN = GLOW(90, "#FFF3A8", 0.12) + f"<circle r='9' fill='#FFFFFF' stroke='#FFF3A8' stroke-width='4'/>"
GLARE = ("".join(f"<rect x='-6' y='-600' width='12' height='1200' fill='#FFF3A8' opacity='.18' transform='rotate({i*22.5})'/>" for i in range(8))
         + GLOW(260, "#FFF3A8", 0.16) + f"<circle r='40' fill='#FFFFFF'/>")
DOT = f"<circle r='5' fill='#7FC0FF' stroke='#FFFFFF' stroke-width='2'/>"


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


# Solar-system lineup used by the first and last shot (loop).
LINEUP = [("sun", -40, 600, 1.4, SUN, {"spin": 6}),
          ("pme", 120, 540, 1, mercury(16), {"bob": 4, "period": 1.6}),
          ("pve", 165, 610, 1, venus(24), {"bob": 5, "period": 1.9}),
          ("pea", 225, 520, 1, earth(25), {"spin": 20, "bob": 5, "period": 2.1}),
          ("pma", 270, 625, 1, mars(18), {"bob": 4, "period": 1.7}),
          ("pju", 345, 520, 1, jupiter(50), {"bob": 6, "period": 2.4}),
          ("psa", 430, 640, 1, saturn(36), {"bob": 6, "period": 2.6}),
          ("pur", 455, 470, 1, uranus(26), {"bob": 5, "period": 2.0}),
          ("pne", 500, 570, 1, neptune(24), {"bob": 5, "period": 2.2})]


def lineup(prefix, highlight_earth=False):
    objs = []
    for i, (oid, x, y, sc, svg, anim) in enumerate(LINEUP):
        o = {"id": f"{prefix}{oid}", "x": x, "y": y, "scale": sc, "svg": svg, "anim": anim}
        objs.append(o)
    if highlight_earth:
        objs.insert(0, {"id": f"{prefix}glow", "x": 225, "y": 520, "svg": GLOW(80, "#7FC0FF", 0.2), "anim": {"pulse": 0.12, "period": 1.2}})
    return objs


scenes = [
    # 1. Opening: the whole solar system, planets bobbing, camera drifts out.
    {"bg": "void", "transition": "none",
     "fx": [{"type": "stars", "n": 110, "speed": 0.8}],
     "cam_start": {"zoom": 1.35, "cx": 230, "cy": 560},
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 3.2, "ease": "out"}],
     "objects": lineup("a")},
    # 2. A door in your bedroom opens onto space.
    {"start": "A door in your bedroom", "bg": "warm_interior", "camera": "push", "transition": "cut",
     "fx": [{"type": "pulse", "x": 400, "y": 700, "r": 50, "period": 1.2, "color": "#7AA8FF"}, {"type": "dust", "n": 18}],
     "props": BEDROOM,
     "objects": [{"id": "dr2", "x": 400, "y": 810, "svg": door(True)}],
     "actors": [hero(170, 812, 1.2, pose="idle", face="neutral", look=0.6,
                     keys=[{"at": "opens onto any of them", "x": 280, "dur": 1.0, "cycle": "walk"},
                           {"at": "and your space suit", "cycle": None, "pose": "point", "face": "happy", "dur": 0.2}])]},
    # 3. The suit can survive anything... for about one minute.
    {"start": "and your space suit", "bg": "night_city", "camera": "static", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 540, "spin": 8, "opacity": 0.14, "color": "#BFE3FF"}, {"type": "stars", "n": 60}],
     "objects": [{"id": "bh", "x": 270, "y": 560, "svg": BIG_HELMET, "anim": {"bob": 10, "sway": 4, "period": 2.2},
                  "keys": [{"at": 0, "scale": 0.6}, {"at": "and your space suit+0.05", "scale": 1.0, "dur": 0.5, "ease": "back"}]}]},
    # 4. Mercury: the Sun is huge.
    {"start": "You start next to the Sun", "bg": "desert", "camera": "tilt_up", "from_y": 700, "to_y": 480, "zoom": 1.25, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "rays", "x": 270, "y": 430, "spin": 10, "opacity": 0.22, "color": "#FFD27A"}, {"type": "embers", "n": 30}],
     "props": GREY_GROUND,
     "objects": [{"id": "s4", "x": 270, "y": 470, "scale": 0.8, "svg": SUN, "anim": {"spin": 8},
                  "keys": [{"at": "more than twice as big", "scale": 1.9, "dur": 1.2, "ease": "out"}]}],
     "actors": [hero(120, 760, 0.45, pose="idle", face="shocked", look=0.5, **FLOAT)]},
    # 5. Dive into the crater shadow: colder than anywhere on Earth.
    {"start": "so you dive into the shadow", "bg": "snow", "camera": "drift", "transition": "cut",
     "fx": [{"type": "snow", "n": 40}],
     "props": CRATER_SHADOW,
     "actors": [hero(80, 812, 1.1, pose="run_a", face="worried", look=0.5,
                     keys=[{"at": "so you dive", "x": 260, "dur": 0.7, "cycle": "run"},
                           {"at": "into the shadow", "cycle": None, "pose": "dive", "x": 330, "lift": 30, "dur": 0.3},
                           {"at": "of a crater", "pose": "crouch", "lift": 0, "face": "shocked", "dur": 0.3},
                           {"at": "colder than anywhere", "pose": "tired", "face": "worried", "dur": 0.3}])]},
    # 6. Mercury diagram: no air to spread the heat.
    {"start": "Mercury has almost no air", "bg": "lab", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 560, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 120, "period": 1.6, "color": "#FF8A3D"}],
     "props": (f"<text x='110' y='420' font-size='40' font-weight='900' fill='#FF8A3D' text-anchor='middle' font-family='Arial'>430°C</text>"
               f"<text x='430' y='420' font-size='40' font-weight='900' fill='#7FC0FF' text-anchor='middle' font-family='Arial'>-180°C</text>"),
     "objects": [{"id": "m6", "x": 270, "y": 580, "svg": mercury(150) + f"<path d='M0 -150 A150 150 0 0 1 0 150 Z' fill='#141236' opacity='.55'/>"
                  + f"<path d='M0 -150 A150 150 0 0 0 0 150 Z' fill='#FF8A3D' opacity='.3'/>", "anim": {"sway": 3, "period": 2.5}}]},
    # 7. Venus reveal: thick yellow air.
    {"start": "Next door is Venus", "bg": "void", "camera": "reveal", "cx": 270, "cy": 520, "zoom": 2.0, "transition": "zoom",
     "fx": [{"type": "stars", "n": 60}, {"type": "rays", "x": 270, "y": 520, "spin": 6, "opacity": 0.12, "color": "#F7D27A"}],
     "objects": [{"id": "v7g", "x": 270, "y": 520, "svg": GLOW(250, "#F7D27A", 0.12), "anim": {"pulse": 0.05, "period": 1.4}},
                 {"id": "v7", "x": 270, "y": 520, "svg": venus(190), "anim": {"spin": 3}}]},
    # 8. Visor fogs, suit beeps: four hundred and fifty degrees.
    {"start": "and your visor fogs up", "bg": "dusk", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "alarm", "period": 0.8}, {"type": "embers", "n": 40, "speed": 1.4}],
     "props": VENUS_HAZE,
     "objects": [{"id": "hm8", "x": 268, "y": 572, "front": True, "svg": HELMET.replace("opacity='.28'", "opacity='.7'"), "anim": {"flicker": 0.3}}],
     "actors": [hero(270, 812, 1.2, pose="idle", face="worried", look=0.2,
                     keys=[{"at": "your suit starts beeping", "pose": "facepalm", "face": "shocked", "dur": 0.15, "sfx": "buzz"}])]},
    # 9. Diagram: Venus farther out but hotter, trapped heat.
    {"start": "That's hotter than Mercury", "bg": "space", "camera": "pan_right", "transition": "whip", "whip_dir": "left",
     "fx": ["stars"],
     "objects": [{"id": "s9", "x": 30, "y": 560, "scale": 1.2, "svg": SUN, "anim": {"spin": 8}},
                 {"id": "me9", "x": 200, "y": 560, "svg": mercury(30), "anim": {"bob": 5, "period": 1.4}},
                 {"id": "bl9", "x": 380, "y": 560, "svg": BLANKET, "anim": {"pulse": 0.06, "period": 1.0}},
                 {"id": "ve9", "x": 380, "y": 560, "svg": venus(80), "anim": {"spin": 4}}]
     + [{"id": f"ar9{i}", "x": 380 + dx, "y": 410, "svg": ARROW("#FF8A3D"), "anim": {"bob": 10, "period": 0.7}, "keys": [{"at": 0, "opacity": 0}, {"at": "traps the heat", "opacity": 1, "dur": 0.3}]}
        for i, dx in enumerate((-60, 0, 60))]},
    # 10. You burst back into your bedroom.
    {"start": "You last fifteen seconds", "bg": "warm_interior", "camera": "static", "transition": "flash",
     "fx": [{"type": "embers", "n": 20, "color": "#FFB547"}],
     "props": BEDROOM,
     "objects": [{"id": "dr10", "x": 420, "y": 810, "svg": door(True)}],
     "actors": [hero(400, 812, 1.2, flip=True, pose="dive", face="shocked", lift=40,
                     keys=[{"at": "You last fifteen seconds", "x": 230, "lift": 0, "dur": 0.5, "ease": "out", "pose": "lie", "sfx": "thud"},
                           {"at": "You skip Earth-0.6", "pose": "sit", "face": "bored", "dur": 0.3}])]},
    # 11. Skip Earth: the door zips past it.
    {"start": "You skip Earth", "bg": "earth_orbit", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "stars", "n": 70, "speed": 1.4}],
     "objects": [{"id": "dr11", "x": -80, "y": 560, "scale": 0.6, "svg": door(False),
                  "keys": [{"at": "You skip Earth", "x": 620, "dur": 1.6, "ease": "inout", "sfx": "whoosh"}], "anim": {"spin": 40}}]},
    # 12. Mars: giant jumps.
    {"start": "Mars is the fun one", "bg": "mars", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "dust", "n": 30, "color": "#E0743A"}],
     "actors": [hero(120, 822, 1.0, pose="idle", face="happy", look=0.5,
                     keys=[{"at": "so every jump", "pose": "jump", "x": 240, "lift": 0, "arc": 230, "dur": 1.1, "sfx": "boing"},
                           {"at": "almost three times higher", "pose": "cheer", "x": 360, "arc": 230, "dur": 1.1}])]},
    # 13. Blue sunset on Mars.
    {"start": "and when the sun sets", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "cut",
     "fx": [{"type": "dust", "n": 20, "color": "#E0743A"}, {"type": "rays", "x": 270, "y": 560, "spin": 5, "opacity": 0.15, "color": "#7FC0FF"}],
     "props": RED_GROUND,
     "actors": [hero(150, 700, 0.5, pose="idle", face="happy", look=0.6, **FLOAT)]},
    # 14. Jupiter fills the frame.
    {"start": "Then Jupiter", "bg": "space", "camera": "static", "transition": "zoom",
     "cam_start": {"zoom": 0.8, "cx": 270, "cy": 520},
     "cam": [{"at": "Then Jupiter", "zoom": 1.15, "cx": 270, "cy": 560, "dur": 2.4, "ease": "out"}],
     "fx": ["stars"],
     "objects": [{"id": "j14", "x": 270, "y": 560, "svg": jupiter(240), "anim": {"sway": 2, "period": 3}}]},
    # 15. Falling through Jupiter's clouds.
    {"start": "There's no ground on Jupiter", "bg": "sky", "camera": "drift", "transition": "flash",
     "fx": [{"type": "clouds", "speed": 6, "opacity": 0.9}, {"type": "speedlines", "dir": "left", "speed": 2}],
     "props": BACK("#C98B52") + ORANGE_CLOUDS,
     "actors": [hero(270, 640, 1.1, pose="fall", face="shocked", rot=20, **FLOAT,
                     keys=[{"at": "You're falling", "rot": -20, "dur": 0.8, "ease": "inout"},
                           {"at": "through clouds", "rot": 25, "dur": 0.8, "ease": "inout"}])]},
    # 16. The storm bigger than the whole Earth.
    {"start": "toward a storm", "bg": "earth_orbit", "camera": "reveal", "cx": 300, "cy": 480, "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "stars", "n": 40}],
     "objects": [{"id": "st16", "x": 300, "y": 480, "svg": STORM, "anim": {"spin": 25}},
                 {"id": "e16", "x": 300, "y": 760, "svg": earth(80), "anim": {"spin": 15}}]},
    # 17. Grab the edge of the door and drag yourself back.
    {"start": "until you grab the edge", "bg": "sky", "camera": "tilt_up", "from_y": 700, "to_y": 520, "zoom": 1.3, "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "right", "speed": 1.5}],
     "props": BACK("#B5763A") + ORANGE_CLOUDS,
     "objects": [{"id": "dr17", "x": 270, "y": 560, "svg": door(False), "anim": {"sway": 3, "period": 1.0}}],
     "actors": [hero(280, 760, 1.0, pose="reach_up", face="determined", **FLOAT,
                     keys=[{"at": "until you grab", "y": 700, "dur": 0.3, "sfx": "thud"},
                           {"at": "and drag yourself back", "y": 600, "scale": 0.8, "opacity": 0, "dur": 0.9, "ease": "in"}])]},
    # 18. Saturn.
    {"start": "So on Saturn", "bg": "space", "camera": "pull", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "stars", "n": 80}],
     "objects": [{"id": "sa18", "x": 270, "y": 540, "svg": saturn(110), "anim": {"sway": 3, "period": 3}}]},
    # 19. Surfing a river of ice.
    {"start": "It's a river of ice", "bg": "void", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "stars", "n": 50}, {"type": "dust", "n": 25, "color": "#DCEBFF"}],
     "props": BACK("#1A1630") + f"<circle cx='470' cy='260' r='180' fill='#EBCB86' opacity='.35'/>",
     "objects": [{"id": f"ic{i}", "x": x, "y": y, "svg": ICE(w), "anim": {"drift": [18, 0], "bob": 6, "period": 1.5 + i * 0.3, "spin": s}}
                 for i, (x, y, w, s) in enumerate([(60, 420, 30, 8), (420, 470, 40, -6), (130, 700, 50, 4), (380, 760, 36, -5), (500, 620, 26, 9)])]
     + [{"id": "board", "x": 260, "y": 640, "svg": ICE(90), "anim": {"bob": 8, "period": 1.6, "sway": 4}}],
     "actors": [hero(260, 610, 0.9, pose="swing_ready", face="happy", look=0.5, **FLOAT,
                     keys=[{"at": "and you're surfing one", "pose": "cheer", "dur": 0.2, "sfx": "swish"}])]},
    # 20. Uranus on its side.
    {"start": "Uranus is a giant", "bg": "void", "camera": "static", "transition": "zoom",
     "fx": ["stars", {"type": "rays", "x": 0, "y": 560, "spin": 4, "opacity": 0.14, "color": "#FFF3A8"}],
     "props": BACK("#0E2A33"),
     "objects": [{"id": "u20", "x": 300, "y": 560, "svg": uranus(150), "rot": 90, "anim": {"bob": 6, "period": 2.2},
                  "keys": [{"at": "knocked over on its side", "rot": 0, "dur": 0.9, "ease": "back", "sfx": "thud"}]},
                 {"id": "s20", "x": -40, "y": 560, "scale": 0.7, "svg": SUN, "anim": {"spin": 6}}]},
    # 21. Neptune: the fastest winds.
    {"start": "And Neptune has", "bg": "void", "camera": "drift", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "speed": 3, "n": 40}],
     "props": BACK("#0B1640"),
     "objects": [{"id": "n21", "x": 270, "y": 560, "svg": neptune(170), "anim": {"spin": 30}}]},
    # 22. The Sun is a tiny blinding dot: light took four hours.
    {"start": "Out here, the Sun", "bg": "space", "camera": "zoom_in", "zoom": 1.4, "cx": 270, "cy": 520, "transition": "cut",
     "fx": [{"type": "stars", "n": 120}, {"type": "pulse", "x": 270, "y": 520, "r": 30, "period": 1.4, "color": "#FFF3A8"}],
     "objects": [{"id": "ts22", "x": 270, "y": 520, "svg": TINY_SUN, "anim": {"pulse": 0.15, "period": 0.8}}]},
    # 23. You turn around to look for home.
    {"start": "So you turn around", "bg": "void", "camera": "reveal", "focus": "hero", "zoom": 2.2, "transition": "cut",
     "fx": [{"type": "stars", "n": 80}],
     "props": BACK("#0B1640") + f"<path d='M-20 840 Q270 800 560 840 L560 980 L-20 980 Z' fill='#2E55C9' stroke='{INK}' stroke-width='5'/>",
     "objects": [{"id": "dr23", "x": 120, "y": 835, "svg": door(True)}],
     "actors": [hero(300, 830, 1.1, pose="idle", face="neutral", look=0.6,
                     keys=[{"at": "So you turn around", "flip": True, "dur": 0.2},
                           {"at": "and you can't find it", "face": "sad", "pose": "shrug", "dur": 0.4}])]},
    # 24. Earth lost in the glare.
    {"start": "Earth is lost", "bg": "void", "camera": "static", "transition": "flash",
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 520},
     "cam": [{"at": "Earth is lost", "zoom": 2.6, "cx": 330, "cy": 470, "dur": 4.0, "ease": "inout"}],
     "fx": [{"type": "stars", "n": 60}],
     "objects": [{"id": "gl24", "x": 270, "y": 520, "svg": GLARE, "anim": {"spin": 3}},
                 {"id": "dot24", "x": 330, "y": 470, "svg": DOT, "anim": {"pulse": 0.3, "period": 1.2}}]},
    # 25. Back home: rip off the helmet and breathe.
    {"start": "You stumble back", "bg": "warm_interior", "camera": "closeup", "focus": "hero", "zoom": 1.9, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 20}],
     "props": BEDROOM,
     "objects": [{"id": "hm25", "x": 228, "y": 572, "front": True, "svg": HELMET,
                  "keys": [{"at": "rip off your helmet", "x": 420, "y": 470, "rot": 160, "dur": 0.6, "ease": "out", "arc": 60, "sfx": "swish"}]}],
     "actors": [hero(230, 812, 1.2, pose="tired", face="worried", look=0.2,
                     keys=[{"at": "rip off your helmet", "pose": "throw", "dur": 0.15},
                           {"at": "and breathe", "pose": "cheer", "face": "happy", "dur": 0.5}])]},
    # 26. Loop: back to the solar system, Earth glowing.
    {"start": "Seven planets tried", "bg": "void", "transition": "zoom",
     "fx": [{"type": "stars", "n": 110, "speed": 0.8}],
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 560},
     "cam": [{"at": "and the one you skipped", "zoom": 1.35, "cx": 230, "cy": 560, "dur": 3.0, "ease": "inout"}],
     "objects": lineup("z", highlight_earth=True)},
]

hud = [
    {"type": "title", "at": 0.05, "until": "A door in your bedroom", "small": "WHAT IF YOU VISITED", "text": "EVERY PLANET?", "color": "#FFD27A", "size": 80, "top": 150},
    mtitle("for about one minute", "You start next to the Sun", "1 MINUTE", small="SUIT SURVIVES ANYTHING FOR", color="#BFE3FF", size=96),
    mtitle("over four hundred and fifty", "That's hotter than Mercury", "450°C", small="VENUS", color="#FF8A3D", size=110, sfx="boom"),
    mtitle("the sky glows blue", "Then Jupiter", "BLUE SUNSET", small="MARS", color="#F4F1FF", size=80),
    mtitle("There's no ground", "toward a storm", "NO GROUND", small="JUPITER", color="#FFB547", size=96),
    {"type": "marker", "at": "each pole gets", "until": "And Neptune has", "label": "URANUS", "text": "42 YEARS", "sub": "OF DAY, THEN 42 OF NIGHT", "color": "#8FE3EA"},
    mtitle("over two thousand kilometers", "Out here, the Sun", "2,000 KM/H", small="NEPTUNE WINDS", color="#5BA8FF", size=88),
    mtitle("took four hours", "So you turn around", "4 HOURS", small="SUNLIGHT'S TRIP TO YOU", color="#FFF3A8", size=96),
    mtitle("is the only one", None, "ONLY ONE", small="WITH AIR YOU CAN BREATHE", color="#6BCB77", size=96),
]

ep.update({
    "ep": 50,
    "voiceover": "voiceover.wav",
    "accent": "#FFD27A",
    "show_ep": False,
    "thumbnail": "and you step straight out+0.8",
    "highlights": {"one minute": "amber", "more than twice as big": "amber", "colder than anywhere on Earth": "green",
                   "four hundred and fifty degrees": "amber", "fifteen seconds": "amber", "three times higher": "green",
                   "glows blue": "green", "bigger than the whole Earth": "amber", "as big as houses": "green",
                   "forty-two years": "green", "two thousand kilometers an hour": "amber", "four hours": "green",
                   "you can't find it": "amber", "the one you skipped": "green"},
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/now-or-never.mp3", "at": "Then Jupiter"},
              {"track": "music/a-memory-away.mp3", "at": "So you turn around"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "and your suit starts beeping", "amp": 10, "dur": 0.5, "sfx": ""},
               {"at": "You last fifteen seconds", "amp": 14, "dur": 0.5},
               {"at": "until you grab the edge", "amp": 14, "dur": 0.5}],
    "flashes": [{"at": "and you step straight out", "dur": 0.15, "color": "#fff"}],
    "sfx": [{"name": "riser", "at": "So you turn around", "gain": 0.5}],
    "scenes": scenes,
})
for h in ep["hud"]:
    if h.get("until") is None:
        h.pop("until")

(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes), "hud", len(hud))
