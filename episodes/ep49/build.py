import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
FONT = "font-family='Chakra Petch' font-weight='700'"


def flipx(svg):
    return f"<g transform='scale(-1 1)'>{svg}</g>"


def bubble(text, w=200, col="#F4F1FF", fs=36):
    return (f"<rect x='{-w/2}' y='-40' width='{w}' height='80' rx='26' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-20 38 L-34 70 L6 40 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<rect x='-22' y='30' width='34' height='14' fill='{col}'/>"
            f"<text x='0' y='13' text-anchor='middle' {FONT} font-size='{fs}' fill='{INK}'>{text}</text>")


DOG = (f"<g stroke='{INK}' stroke-width='5'>"
       f"<path d='M-58 -6 Q-90 -30 -82 -60' stroke='{INK}' stroke-width='9' fill='none' stroke-linecap='round'/>"
       f"<path d='M-58 -6 Q-90 -30 -82 -60' stroke='#D9A066' stroke-width='4' fill='none' stroke-linecap='round'/>"
       f"<ellipse cx='0' cy='0' rx='60' ry='32' fill='#D9A066'/>"
       f"<rect x='-48' y='14' width='14' height='40' rx='6' fill='#D9A066'/><rect x='30' y='14' width='14' height='40' rx='6' fill='#D9A066'/>"
       f"<circle cx='62' cy='-30' r='30' fill='#D9A066'/>"
       f"<ellipse cx='50' cy='-56' rx='12' ry='22' fill='#8A5A3A' transform='rotate(-20 50 -56)'/>"
       f"<circle cx='72' cy='-36' r='5' fill='{INK}' stroke='none'/><circle cx='90' cy='-24' r='7' fill='{INK}' stroke='none'/>"
       f"<path d='M66 -12 L96 -14' stroke='{INK}' stroke-width='4'/></g>")
BOWL = (f"<path d='M-46 -20 L46 -20 L36 10 L-36 10 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
        f"<circle cx='-6' cy='-22' r='5' fill='#8A5A3A'/><circle cx='8' cy='-23' r='4' fill='#8A5A3A'/>")
KITCHEN = (f"<rect x='0' y='620' width='540' height='26' fill='#C9C4D8' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='0' y='646' width='540' height='170' fill='#7A6A9A' stroke='{INK}' stroke-width='5'/>"
           + "".join(f"<rect x='{x}' y='668' width='110' height='120' rx='6' fill='#8C7BB0' stroke='{INK}' stroke-width='4'/>"
                     f"<rect x='{x+45}' y='690' width='20' height='8' rx='4' fill='{INK}'/>" for x in (20, 150, 280, 410))
           + f"<rect x='360' y='560' width='90' height='60' rx='8' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
           f"<rect x='0' y='816' width='540' height='150' fill='#5A4A70'/>")

CROW = (f"<g stroke='{INK}' stroke-width='4'>"
        f"<path d='M-34 0 L-60 14 L-56 -4 Z' fill='#2A2633'/>"
        f"<ellipse cx='0' cy='0' rx='36' ry='22' fill='#2A2633'/>"
        f"<circle cx='30' cy='-18' r='17' fill='#2A2633'/>"
        f"<path d='M44 -22 L66 -14 L44 -10 Z' fill='#C9C4D8'/>"
        f"<path d='M-8 18 L-10 34 M8 18 L8 34' stroke='#C9C4D8' stroke-width='4'/></g>"
        f"<circle cx='34' cy='-22' r='5' fill='#F4F1FF'/><circle cx='35' cy='-22' r='2.5' fill='{INK}'/>")
CROW_FLY = (f"<g stroke='{INK}' stroke-width='4' fill='#2A2633'>"
            f"<path d='M-10 0 Q-40 -50 -80 -40 Q-50 -20 -20 6 Z'/><path d='M10 0 Q40 -50 80 -40 Q50 -20 20 6 Z'/>"
            f"<ellipse cx='0' cy='4' rx='28' ry='14'/><circle cx='26' cy='-4' r='12'/>"
            f"<path d='M36 -6 L52 0 L36 4 Z' fill='#C9C4D8'/></g>")
WIRE = (f"<rect x='470' y='300' width='16' height='520' fill='#6B4A3A' stroke='{INK}' stroke-width='4'/>"
        f"<path d='M-10 560 Q240 600 480 560' stroke='{INK}' stroke-width='5' fill='none'/>"
        f"<rect x='-20' y='380' width='140' height='440' fill='#C9C4D8' stroke='{INK}' stroke-width='5'/>"
        f"<rect x='18' y='600' width='80' height='100' fill='#FFE9A8' stroke='{INK}' stroke-width='5'/>"
        f"<path d='M58 600 L58 700' stroke='{INK}' stroke-width='4'/>")
FACE_ICON = (f"<circle r='80' fill='#F2D3B8' stroke='{INK}' stroke-width='7'/>"
             f"<circle cx='-28' cy='-12' r='9' fill='{INK}'/><circle cx='28' cy='-12' r='9' fill='{INK}'/>"
             f"<path d='M-30 34 Q0 50 30 34' stroke='{INK}' stroke-width='6' fill='none'/>"
             f"<path d='M-100 -100 L-60 -100 M-100 -100 L-100 -60 M100 -100 L60 -100 M100 -100 L100 -60 "
             f"M-100 100 L-60 100 M-100 100 L-100 60 M100 100 L60 100 M100 100 L100 60' stroke='#C8FF4D' stroke-width='8' fill='none'/>")
SHOE = (f"<path d='M-34 -6 L-30 -26 L-6 -26 L4 -10 L34 -4 Q40 6 34 12 L-34 12 Z' fill='#FF6B6B' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
        f"<path d='M-34 12 L34 12' stroke='#F4F1FF' stroke-width='5'/>")
EXCL = f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='56' fill='#FF6B6B' stroke='{INK}' stroke-width='3'>!</text>"

ELEPHANT = (f"<g stroke='{INK}' stroke-width='4' fill='#9AA3C4'>"
            f"<rect x='-40' y='-34' width='16' height='34' rx='4'/><rect x='20' y='-34' width='16' height='34' rx='4'/>"
            f"<ellipse cx='0' cy='-50' rx='52' ry='32'/><circle cx='50' cy='-62' r='24'/>"
            f"<path d='M68 -56 Q86 -30 76 -6' fill='none' stroke-width='9' stroke='#9AA3C4'/><ellipse cx='40' cy='-60' rx='14' ry='20' fill='#B8BFD8'/></g>"
            f"<circle cx='56' cy='-68' r='3' fill='{INK}'/>")
ELEPHANT_UP = ELEPHANT.replace("M68 -56 Q86 -30 76 -6", "M68 -66 Q96 -80 92 -112")
FENCE = ("".join(f"<rect x='{x}' y='700' width='12' height='120' fill='#8A5A3A' stroke='{INK}' stroke-width='3'/>" for x in range(0, 560, 46))
         + f"<rect x='-10' y='720' width='560' height='12' fill='#8A5A3A' stroke='{INK}' stroke-width='3'/>"
         + f"<rect x='-10' y='770' width='560' height='12' fill='#8A5A3A' stroke='{INK}' stroke-width='3'/>")
PHONE = (f"<rect x='-30' y='-52' width='60' height='104' rx='10' fill='{INK}' stroke='#F4F1FF' stroke-width='4'/>"
         f"<rect x='-22' y='-40' width='44' height='72' rx='4' fill='#C8FF4D'/>"
         f"<path d='M-10 -6 L10 -6 L0 10 Z' fill='{INK}'/>")
LOWWAVE = ("<path d='M-300 0 Q-225 -60 -150 0 T0 0 T150 0 T300 0 T450 0 T600 0' stroke='#FFB547' stroke-width='12' fill='none' stroke-linecap='round'/>")
EAR_X = (f"<path d='M-30 -50 Q30 -80 40 -10 Q44 30 10 40 Q-6 44 -4 20 Q-2 0 -20 -6 Q-40 -20 -30 -50 Z' fill='#F2D3B8' stroke='{INK}' stroke-width='6'/>"
         f"<path d='M-60 -70 L70 60 M70 -70 L-60 60' stroke='#FF6B6B' stroke-width='12' stroke-linecap='round'/>")
QMARK = f"<text x='0' y='0' text-anchor='middle' {FONT} font-size='90' fill='#FFD27A' stroke='{INK}' stroke-width='4'>?</text>"

WHALE = (f"<path d='M-200 0 Q-180 -70 -40 -70 Q120 -70 170 -20 L230 -60 L220 0 L240 50 L170 20 Q120 60 -40 56 Q-180 56 -200 0 Z' fill='#33405C' stroke='{INK}' stroke-width='6'/>"
         f"<path d='M-200 0 Q-190 40 -130 50 Q-170 20 -200 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
         f"<path d='M-190 -6 Q-120 -40 -80 -64' stroke='#4A5A7C' stroke-width='10' fill='none' stroke-linecap='round'/>"
         f"<circle cx='-130' cy='-6' r='7' fill='#F4F1FF'/><circle cx='-130' cy='-6' r='3.5' fill='{INK}'/>"
         f"<path d='M-60 30 Q-40 70 -10 52' fill='#33405C' stroke='{INK}' stroke-width='5'/>")
WHALE_EYE = (f"<ellipse rx='300' ry='190' fill='#33405C' stroke='{INK}' stroke-width='8'/>"
             f"<path d='M-300 -40 Q-100 -120 300 -60' stroke='#4A5A7C' stroke-width='16' fill='none'/>"
             f"<ellipse cx='0' cy='10' rx='48' ry='36' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='8' cy='12' r='22' fill='{INK}'/><circle cx='16' cy='4' r='7' fill='#F4F1FF'/>"
             f"<path d='M-70 -36 Q0 -70 70 -36' stroke='{INK}' stroke-width='6' fill='none'/>")
BOAT = (f"<path d='M-80 -10 L80 -10 L60 24 L-60 24 Z' fill='#E0443E' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
        f"<rect x='-6' y='-90' width='8' height='80' fill='#6B4A3A' stroke='{INK}' stroke-width='3'/>"
        f"<path d='M2 -88 L56 -24 L2 -24 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
ARCTIC_SEA = ("<rect x='0' y='700' width='540' height='260' fill='#1E4E8C'/>"
              "<path d='M0 700 Q45 688 90 700 T180 700 T270 700 T360 700 T450 700 T540 700' stroke='#DFF8FF' stroke-width='5' fill='none'/>"
              f"<path d='M20 730 L120 722 L140 744 L30 748 Z M380 760 L500 750 L520 776 L396 782 Z' fill='#E8F6FF' stroke='{INK}' stroke-width='4'/>")
SEA_FRONT = ("<rect x='0' y='744' width='540' height='220' fill='#1E4E8C' opacity='.93'/>"
             "<path d='M0 744 Q45 730 90 744 T180 744 T270 744 T360 744 T450 744 T540 744' stroke='#DFF8FF' stroke-width='5' fill='none'/>")
SHIP = (f"<path d='M-260 -60 L260 -60 L220 40 L-230 40 Z' fill='#2A2633' stroke='{INK}' stroke-width='6'/>"
        f"<path d='M-260 -60 L260 -60' stroke='#E0443E' stroke-width='10'/>"
        f"<rect x='150' y='40' width='14' height='40' fill='#6B6680' stroke='{INK}' stroke-width='3'/>")
PROP = (f"<g stroke='{INK}' stroke-width='4' fill='#C9A24C'>"
        f"<ellipse cx='0' cy='-30' rx='12' ry='30'/><ellipse cx='0' cy='30' rx='12' ry='30'/><circle r='10' fill='#6B6680'/></g>")
CAR = (f"<path d='M-60 0 L-50 -26 L-20 -40 L30 -40 L50 -20 L64 -16 L64 8 L-60 8 Z' fill='#6BCB77' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
       f"<circle cx='-32' cy='10' r='14' fill='{INK}'/><circle cx='38' cy='10' r='14' fill='{INK}'/>")
PLANE = (f"<path d='M-70 0 Q-60 -14 60 -10 Q80 -6 80 0 Q80 6 60 10 Q-60 14 -70 0 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M-6 -8 L-30 -50 L-12 -50 L20 -8 Z M-6 8 L-30 50 L-12 50 L20 8 Z M-58 -6 L-74 -30 L-62 -30 L-46 -6 Z' fill='#7FD1FF' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
CROSS = "<path d='M-60 -60 L60 60 M60 -60 L-60 60' stroke='#FF6B6B' stroke-width='12' stroke-linecap='round'/>"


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


def pop_in(oid, x, y, svg, at, **kw):
    o = {"id": oid, "x": x, "y": y, "svg": svg, "opacity": 0, "scale": 0.4,
         "keys": [{"at": at, "opacity": 1, "scale": kw.pop("scale", 1.0), "dur": 0.25, "ease": "back"}]}
    o.update(kw)
    return o


def kitchen(sfx_id, bubble_text, bubble_at, extra_objs=None, **kw):
    s = {"bg": "warm_interior", "props": KITCHEN,
         "fx": [{"type": "pulse", "x": 330, "y": 690, "r": 40, "period": 0.9, "color": "#C8FF4D"}, {"type": "dust", "n": 12}],
         "objects": [{"id": "bowl" + sfx_id, "x": 420, "y": 806, "svg": BOWL},
                     {"id": "dog" + sfx_id, "x": 250, "y": 731, "scale": 1.5, "svg": DOG, "anim": {"bob": 3, "period": 0.5}},
                     pop_in("bub" + sfx_id, 350, 560, bubble(bubble_text, 300, fs=34), bubble_at, anim={"bob": 4, "period": 1.2})]
         + (extra_objs or [])}
    s.update(kw)
    return s


scenes = [
    # 1. The dog at his bowl, talking (no hero). Title card.
    kitchen("1", "TALK TO ME.", 0.6, transition="none",
            cam_start={"zoom": 1.35, "cx": 320, "cy": 690},
            cam=[{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 2.6, "ease": "out"}]),
    # 2. Every animal on Earth: speech bubbles popping across the planet.
    {"start": "Every animal on Earth", "bg": "earth_orbit", "camera": "pull", "transition": "whip", "whip_dir": "right",
     "fx": ["stars", {"type": "pulse", "x": 270, "y": 820, "r": 60, "period": 1.1, "color": "#C8FF4D"}],
     "objects": [pop_in("b2a", 130, 560, bubble("WOOF?", 150), "Every animal+0.2"),
                 pop_in("b2b", 400, 470, bubble("HELLO!", 170), "Every animal+0.6"),
                 pop_in("b2c", 260, 650, bubble("FINALLY!", 210), "on Earth"),
                 pop_in("b2d", 380, 720, bubble("MOO.", 130), "they all understand"),
                 pop_in("b2e", 120, 430, bubble("SQUAWK", 190), "understand you too"),
                 {"id": "cf2", "x": -80, "y": 380, "svg": CROW_FLY, "scale": 0.6, "anim": {"drift": [120, -10], "bob": 8, "period": 0.4}}]},
    # 3. Second one: kitchen, you and the dog, then zoom on the dog.
    {"start": "Second one", "bg": "warm_interior", "props": KITCHEN, "transition": "flash",
     "fx": [{"type": "dust", "n": 14}],
     "cam_start": {"zoom": 1.0, "cx": 270, "cy": 560},
     "cam": [{"at": "is this seriously", "zoom": 1.55, "cx": 330, "cy": 640, "dur": 0.5, "ease": "out"}],
     "objects": [{"id": "bowl3", "x": 440, "y": 806, "svg": BOWL},
                 {"id": "dog3", "x": 320, "y": 731, "scale": 1.4, "svg": DOG, "anim": {"bob": 3, "period": 0.5},
                  "keys": [{"at": "then at you", "opacity": 0, "dur": 0.1}]},
                 {"id": "dog3b", "x": 320, "y": 731, "scale": 1.4, "svg": flipx(DOG), "opacity": 0, "anim": {"bob": 3, "period": 0.5},
                  "keys": [{"at": "then at you", "opacity": 1, "dur": 0.1}]},
                 pop_in("bub3", 340, 560, bubble("THAT'S IT?!", 280, fs=36), "is this seriously", front=True, anim={"bob": 4, "period": 1.0})],
     "actors": [hero(120, 812, 1.25, pose="idle", face="happy",
                     keys=[{"at": "and says", "pose": "idle", "face": "neutral", "dur": 0.2},
                           {"at": "is this seriously", "pose": "facepalm", "face": "shocked", "dur": 0.15}])]},
    # 4. Minute ten: the crows on the wire turn and go silent.
    {"start": "Minute ten", "bg": "city_day", "props": WIRE, "transition": "whip", "whip_dir": "left",
     "camera": "drift",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5, "y0": 120}],
     "objects": ([{"id": f"cr{i}", "x": 180 + i * 70, "y": 556 + (i % 2) * 6, "svg": CROW, "anim": {"bob": 4, "period": 0.5 + i * 0.07},
                   "keys": [{"at": "goes silent", "opacity": 0, "dur": 0.08}]} for i in range(4)]
                 + [{"id": f"cl{i}", "x": 180 + i * 70, "y": 556 + (i % 2) * 6, "svg": flipx(CROW), "opacity": 0, "anim": {"bob": 1, "period": 2.0},
                     "keys": [{"at": f"goes silent+{i * 0.12:.2f}", "opacity": 1, "dur": 0.08, "sfx": "click" if i == 0 else None}]} for i in range(4)])},
    # 5. That part is real: a face being scanned and remembered (no hero).
    {"start": "That part is real", "bg": "void", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 560, "r": 90, "period": 1.2, "color": "#C8FF4D"}, {"type": "dust", "n": 16}],
     "objects": [{"id": "face5", "x": 270, "y": 580, "scale": 1.3, "svg": FACE_ICON, "anim": {"pulse": 0.04, "period": 1.0}},
                 {"id": "crow5", "x": 120, "y": 800, "scale": 1.5, "svg": CROW, "anim": {"bob": 5, "period": 0.8}}]},
    # 6. They warn other crows: a flock with alarm marks (no hero).
    {"start": "and they warn", "bg": "dusk", "camera": "pan_right", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.4, "opacity": 0.4, "y0": 140}],
     "objects": [{"id": f"fl{i}", "x": 40 + i * 95, "y": 470 + (i * 53) % 160, "scale": 0.7 + (i % 3) * 0.12, "svg": CROW_FLY,
                  "anim": {"drift": [40, -6], "bob": 10, "period": 0.35 + i * 0.05}} for i in range(5)]
                + [pop_in("ex6", 250, 420, EXCL, "about people", anim={"bob": 6, "period": 0.4})]},
    # 7. And you once threw a shoe at one.
    {"start": "And you once threw", "bg": "city_day", "camera": "static", "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "right", "n": 10, "speed": 1.2}],
     "objects": [{"id": "crow7", "x": 410, "y": 600, "svg": flipx(CROW), "scale": 1.2, "anim": {"bob": 3, "period": 0.6},
                  "keys": [{"at": "at one+0.25", "y": 560, "rot": -20, "dur": 0.2, "ease": "out", "sfx": "boing"}]},
                 {"id": "shoe7", "x": 150, "y": 640, "svg": SHOE, "opacity": 0,
                  "keys": [{"at": "threw a shoe", "opacity": 1, "dur": 0.05},
                           {"at": "threw a shoe+0.05", "x": 400, "y": 640, "rot": 540, "arc": 120, "dur": 0.7, "ease": "linear"},
                           {"at": "at one+0.3", "x": 500, "y": 900, "rot": 720, "dur": 0.5, "ease": "in"}]}],
     "actors": [hero(140, 812, 1.25, pose="swing_ready", face="determined",
                     keys=[{"at": "threw a shoe", "pose": "throw", "face": "smug", "dur": 0.12, "sfx": "swish"}])]},
    # 8. Day one: the zoo calls. Elephants behind the fence, phone buzzing.
    {"start": "Day one", "bg": "day_park", "props": FENCE, "camera": "reveal", "cx": 380, "cy": 640, "zoom": 1.8, "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 12}, {"type": "pulse", "x": 110, "y": 560, "r": 40, "period": 0.6, "color": "#C8FF4D"}],
     "objects": [{"id": "el8a", "x": 330, "y": 740, "scale": 1.3, "svg": ELEPHANT_UP, "anim": {"bob": 3, "sway": 2, "period": 1.0}},
                 {"id": "el8b", "x": 430, "y": 760, "scale": 1.0, "svg": ELEPHANT, "anim": {"bob": 3, "period": 1.2}},
                 {"id": "ph8", "x": 110, "y": 560, "svg": PHONE, "anim": {"sway": 10, "period": 0.15}, "front": True},
                 pop_in("b8", 340, 520, bubble("WE NEED YOU!", 270, fs=32), "asking for you")],
     "actors": [hero(110, 812, 1.0, pose="hold", face="shocked")]},
    # 9. Sounds too low for our ears, through the ground (no hero).
    {"start": "They've been talking", "bg": "desert", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "pulse", "x": 150, "y": 830, "r": 60, "period": 1.0, "color": "#FFB547"}, {"type": "dust", "n": 18}],
     "objects": [{"id": "el9a", "x": 150, "y": 830, "scale": 1.4, "svg": ELEPHANT_UP, "anim": {"bob": 2, "period": 1.4}},
                 {"id": "el9b", "x": 450, "y": 800, "scale": 0.6, "svg": flipx(ELEPHANT), "anim": {"bob": 2, "period": 1.3}},
                 {"id": "wv9", "x": 270, "y": 600, "svg": LOWWAVE, "anim": {"drift": [-90, 0], "period": 2.0}},
                 pop_in("ear9", 400, 470, EAR_X, "too low for our ears", scale=0.9)]},
    # 10. They all say one thing: tell the humans (no hero).
    {"start": "And they all say", "bg": "dusk", "camera": "push", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 560, "spin": 5, "opacity": 0.12, "color": "#FFD27A"}],
     "objects": [{"id": f"el10{i}", "x": 110 + i * 150, "y": 815 - (i == 1) * 10, "scale": 1.1 + (i == 1) * 0.2, "svg": ELEPHANT_UP if i == 1 else ELEPHANT,
                  "anim": {"bob": 3, "period": 0.9 + i * 0.15}} for i in range(3)]},
    # 11. Tell them what? You shrug among question marks.
    {"start": "Tell them what", "bg": "void", "camera": "closeup", "focus": "hero", "zoom": 1.8, "transition": "cut",
     "fx": [{"type": "dust", "n": 20}],
     "objects": [{"id": f"q{i}", "x": 110 + i * 160, "y": 470 + (i % 2) * 60, "svg": QMARK, "anim": {"bob": 10, "sway": 12, "period": 0.9 + i * 0.2}} for i in range(3)],
     "actors": [hero(270, 820, 1.3, pose="shrug", face="worried", shadow=False,
                     keys=[{"at": "Nobody will say", "pose": "think", "face": "focused", "dur": 0.3}])]},
    # 12. Only the oldest animal alive knows: a vast shape passing in the dark sea (no hero).
    {"start": "Only the oldest", "bg": "underwater", "camera": "tilt_down", "from_y": 420, "to_y": 620, "transition": "zoom",
     "fx": [{"type": "bubbles", "n": 26}],
     "objects": [{"id": "wh12", "x": 620, "y": 600, "scale": 1.2, "svg": flipx(WHALE), "opacity": 0.55,
                  "keys": [{"at": "Only the oldest", "x": 200, "dur": 4.0, "ease": "linear"}], "anim": {"bob": 6, "period": 2.2}}]},
    # 13. Month one: a tiny boat in the freezing Arctic (no hero).
    {"start": "Month one", "bg": "snow", "props": ARCTIC_SEA, "camera": "pan_right", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "snow", "n": 70, "speed": 1.2}],
     "objects": [{"id": "bt13", "x": 120, "y": 712, "scale": 0.7, "svg": BOAT, "anim": {"bob": 4, "sway": 4, "period": 1.4},
                  "keys": [{"at": "Month one", "x": 300, "dur": 5.0, "ease": "linear"}]}]},
    # 14. A whale that can live two hundred years (no hero).
    {"start": "to find a whale", "bg": "underwater", "camera": "reveal", "cx": 160, "cy": 560, "zoom": 2.0, "transition": "cut",
     "fx": [{"type": "bubbles", "n": 30}, {"type": "rays", "x": 270, "y": 120, "spin": 3, "opacity": 0.1, "color": "#9BF6FF"}],
     "objects": [{"id": "wh14", "x": 290, "y": 600, "scale": 1.0, "svg": WHALE, "anim": {"bob": 10, "sway": 2, "period": 2.4}}]},
    # 15. Born before cars, before planes, before phones (no hero).
    {"start": "This one was born", "bg": "void", "camera": "static", "transition": "cut",
     "fx": [{"type": "glitch"}, {"type": "dust", "n": 14}],
     "objects": [pop_in("car15", 140, 470, CAR, "before cars", scale=1.8, anim={"bob": 4, "period": 0.8}),
                 pop_in("x15a", 140, 470, CROSS, "before planes-0.3", scale=1.5),
                 pop_in("pl15", 380, 580, PLANE, "before planes", scale=1.8, anim={"bob": 6, "period": 1.0}),
                 pop_in("x15b", 380, 580, CROSS, "before phones-0.3", scale=1.5),
                 pop_in("ph15", 200, 690, PHONE, "before phones", scale=1.8, anim={"sway": 6, "period": 0.5}),
                 pop_in("x15c", 200, 690, CROSS, "It rises-0.4", scale=1.5)]},
    # 16. It rises beside your boat. Voice like thunder.
    {"start": "It rises beside", "bg": "snow", "props": ARCTIC_SEA, "front_props": SEA_FRONT, "camera": "tilt_up", "from_y": 640, "to_y": 520, "transition": "flash",
     "fx": [{"type": "snow", "n": 60, "speed": 1.0}],
     "objects": [{"id": "bt16", "x": 140, "y": 712, "scale": 0.9, "svg": BOAT, "anim": {"bob": 6, "sway": 6, "period": 1.0}},
                 {"id": "wh16", "x": 340, "y": 900, "scale": 0.9, "rot": -25, "svg": WHALE, "anim": {"bob": 4, "period": 2.0},
                  "keys": [{"at": "It rises beside", "y": 700, "dur": 1.4, "ease": "out", "sfx": "riser"}]},
                 {"id": "bub16", "x": 300, "y": 520, "svg": "", "opacity": 0}],
     "actors": [hero(140, 700, 0.6, pose="point", face="shocked", shadow=False,
                     keys=[{"at": "in a voice like thunder", "pose": "crouch", "face": "shocked", "dur": 0.15}])]},
    # 17. "Tell the humans we can hear them": the giant eye (no hero).
    {"start": "tell the humans#2", "bg": "void", "camera": "zoom_in", "zoom": 1.25, "cx": 270, "cy": 560, "transition": "zoom",
     "fx": [{"type": "pulse", "x": 270, "y": 580, "r": 120, "period": 1.3, "color": "#9BF6FF"}, {"type": "bubbles", "n": 18}],
     "objects": [{"id": "eye17", "x": 270, "y": 580, "svg": WHALE_EYE, "anim": {"bob": 4, "period": 2.4}}]},
    # 18. Ship engines: a hull and spinning propeller, noise rings drowning the sea (no hero).
    {"start": "Ship engines", "bg": "underwater", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "pulse", "x": 420, "y": 250, "r": 70, "period": 0.45, "color": "#FF6B6B"}, {"type": "bubbles", "n": 34, "speed": 1.6}],
     "objects": [{"id": "sh18", "x": 250, "y": 180, "svg": SHIP, "anim": {"bob": 3, "period": 1.2}},
                 {"id": "pr18", "x": 420, "y": 250, "svg": PROP, "anim": {"spin": 720}},
                 {"id": "wh18a", "x": 110, "y": 690, "scale": 0.4, "svg": WHALE, "anim": {"bob": 6, "period": 2.0}},
                 {"id": "wh18b", "x": 430, "y": 760, "scale": 0.3, "svg": flipx(WHALE), "anim": {"bob": 6, "period": 2.3}},
                 pop_in("q18", 270, 720, QMARK, "can't hear each other", scale=0.7, anim={"sway": 10, "period": 0.8})]},
    # 19. So please... turn it down.
    {"start": "So please", "bg": "snow", "props": ARCTIC_SEA, "front_props": SEA_FRONT, "camera": "push", "transition": "cut",
     "fx": [{"type": "snow", "n": 60, "speed": 1.0}],
     "objects": [{"id": "bt19", "x": 130, "y": 712, "scale": 0.9, "svg": BOAT, "anim": {"bob": 6, "sway": 6, "period": 1.0}},
                 {"id": "wh19", "x": 350, "y": 700, "scale": 0.9, "rot": -25, "svg": WHALE, "anim": {"bob": 6, "period": 1.6}}],
     "actors": [hero(130, 700, 0.6, pose="idle", face="worried", shadow=False,
                     keys=[{"at": "turn it down", "pose": "reach_up", "face": "shocked", "dur": 0.15}])]},
    # 20. Loop: back home, the dog at the bowl.
    kitchen("20", "STILL HUNGRY.", "still hungry", start="And back home", transition="flash",
            cam_start={"zoom": 1.0, "cx": 270, "cy": 560},
            cam=[{"at": "And back home", "zoom": 1.35, "cx": 320, "cy": 690, "dur": 2.4, "ease": "inout"}]),
]
# drop the empty helper object
scenes[15]["objects"] = [o for o in scenes[15]["objects"] if o["id"] != "bub16"]
for s in scenes:
    for o in s.get("objects", []):
        for k in o.get("keys", []):
            if "sfx" in k and k["sfx"] is None:
                del k["sfx"]

hud = [
    {"type": "title", "at": 0.05, "until": "Every animal on Earth", "small": "WHAT IF YOU COULD", "text": "TALK TO ANIMALS?", "color": "#C8FF4D", "size": 70, "top": 150},
    {"type": "marker", "at": "Second one", "until": "your dog looks", "label": "SECOND", "text": "1"},
    {"type": "marker", "at": "Minute ten", "until": "you open the window", "label": "MINUTE", "text": "10"},
    mtitle("Crows remember human faces", "and they warn", "FOR YEARS", small="CROWS REMEMBER YOUR FACE", color="#C8FF4D", size=90),
    {"type": "marker", "at": "Day one", "until": "the zoo calls", "label": "DAY", "text": "1"},
    mtitle("in sounds too low", "And they all say", "TOO LOW TO HEAR", small="ELEPHANT CALLS", color="#F4F1FF", size=54),
    mtitle("tell the humans", "Tell them what", "TELL THE HUMANS", color="#FFD27A", size=70, captions=False, sfx="boom"),
    {"type": "marker", "at": "Month one", "until": "you sail into", "label": "MONTH", "text": "1", "sub": "THE ARCTIC"},
    mtitle("two hundred years", "This one was born", "200 YEARS", small="WHALES THAT CAN LIVE", color="#FFD27A", size=100),
    mtitle("turn it down", "And back home", "TURN IT DOWN.", color="#FF6B6B", size=86, captions=False, sfx="thud"),
]

ep.update({
    "ep": 49,
    "voiceover": "voiceover.wav",
    "accent": "#C8FF4D",
    "show_ep": False,
    "thumbnail": "in a voice like thunder",
    "highlights": {"they know your face": "green", "for years": "green", "too low for our ears": "amber",
                   "two hundred years": "green", "we can hear them": "amber", "so loud": "amber"},
    "music": [{"track": "music/daybreak.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "And they all say"},
              {"track": "music/destiny.mp3", "at": "It rises beside"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "in a voice like thunder", "amp": 16, "dur": 0.6},
               {"at": "turn it down", "amp": 10, "dur": 0.4, "sfx": ""}],
    "flashes": [{"at": "tell the humans#2", "dur": 0.12, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1))
print("scenes", len(scenes))
