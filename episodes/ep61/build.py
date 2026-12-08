import json
import math
import random
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
GLOW = "#FFD27A"
CYAN = "#9BF6FF"
LIME = "#C8FF4D"
PINK = "#FF9EC4"
RED = "#FF6B6B"
SEA = "#3F8FD2"
SEA_D = "#2A6AA8"
MUD = "#8A6A4A"
MUD_D = "#6B4F36"
SAND = "#E8C98A"
LAND = "#6CC46A"
DRY = "#B98A58"
MARS = "#C8562A"
random.seed(61)

# --- props -----------------------------------------------------------------
CONT = ("M-90 -70 Q-60 -110 -20 -95 Q10 -80 -10 -45 Q-30 -20 -60 -30 Q-100 -35 -90 -70 Z "
        "M30 -40 Q70 -60 100 -30 Q120 10 90 40 Q60 70 40 40 Q20 10 30 -40 Z "
        "M-80 30 Q-50 20 -40 50 Q-35 90 -70 100 Q-100 80 -80 30 Z "
        "M-10 100 Q20 90 40 110 Q20 135 -5 128 Z")


def globe(ocean, land, extra=""):
    return (f"<g stroke='{INK}' stroke-linejoin='round'><circle r='150' fill='{ocean}' stroke-width='8'/>"
            f"<path d='{CONT}' fill='{land}' stroke-width='5'/>{extra}"
            f"<path d='M-110 -60 Q-120 -10 -100 30' stroke='#fff' stroke-width='10' fill='none' opacity='0.35' stroke-linecap='round'/></g>")


BASINS = (f"<path d='M-40 -10 Q0 -30 20 10 Q0 40 -30 30 Z M60 -100 Q90 -90 95 -70 Q70 -75 60 -100 Z' fill='{MUD_D}' stroke='none' opacity='0.7'/>")
BLUE_GLOBE = globe(SEA, LAND)
DRY_GLOBE = globe(DRY, "#9C7A3E", BASINS)
SEAM = ("<path d='M-150 0 Q-90 -90 0 -60 Q90 -30 150 -100' fill='none' stroke='#FF6B6B' stroke-width='9' stroke-linecap='round'/>"
        "<path d='M-130 90 Q-40 40 30 70 Q100 100 140 40' fill='none' stroke='#FF6B6B' stroke-width='9' stroke-linecap='round'/>"
        + "".join(f"<path d='M{x-6} {y-6} L{x+6} {y+6}' stroke='#fff' stroke-width='4'/>"
                  for x, y in [(-120, -40), (-70, -72), (-20, -64), (40, -50), (100, -60), (-100, 72), (-40, 52), (20, 64), (80, 84), (125, 55)]))
SEAM_GLOBE = globe(DRY, "#9C7A3E", BASINS + SEAM)
MARS_GLOBE = (f"<g stroke='{INK}'><circle r='150' fill='{MARS}' stroke-width='8'/>"
              f"<circle cx='-50' cy='-40' r='26' fill='#A8441E' stroke-width='4'/><circle cx='60' cy='30' r='18' fill='#A8441E' stroke-width='4'/>"
              f"<circle cx='-20' cy='80' r='14' fill='#A8441E' stroke-width='4'/><path d='M-100 0 Q-20 -20 80 -70' stroke='#8E3616' stroke-width='10' fill='none'/>"
              f"<path d='M-110 -60 Q-120 -10 -100 30' stroke='#fff' stroke-width='10' fill='none' opacity='0.3' stroke-linecap='round'/></g>")
OLD_SEA_ON_MARS = (f"<path d='M-140 20 Q-60 0 20 40 Q80 70 120 50 Q120 110 40 130 Q-60 140 -120 80 Z' fill='{SEA}' stroke='{INK}' stroke-width='5' opacity='0.9'/>")

DROP = f"<path d='M0 -90 Q60 -10 60 30 Q60 90 0 90 Q-60 90 -60 30 Q-60 -10 0 -90 Z' fill='{SEA}' stroke='{INK}' stroke-width='8'/><path d='M-30 20 Q-30 55 -5 65' stroke='#fff' stroke-width='8' fill='none' opacity='0.6' stroke-linecap='round'/>"

BEACH = (f"<path d='M-20 700 Q200 690 560 730 L560 1000 L-20 1000 Z' fill='{SAND}' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M-20 640 L560 640 L560 735 Q200 690 -20 700 Z' fill='{MUD}' opacity='0.85'/>"
         f"<path d='M30 760 Q40 740 52 760 Z M420 820 Q432 800 446 820 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>"
         f"<g stroke='{INK}' stroke-width='5'><path d='M90 800 L90 640' stroke-width='8'/><path d='M90 640 Q40 600 10 630 M90 640 Q140 600 170 630 M90 640 Q60 590 40 590 M90 640 Q120 590 140 595' fill='none' stroke='#3E9A4A' stroke-width='12' stroke-linecap='round'/></g>")

# a long slope that ends in a cliff, then a deep valley (tall scene, camera tilts down)
SLOPE = (f"<path d='M-20 420 L200 470 L330 520 L340 980 L-20 980 Z' fill='{SAND}' stroke='{INK}' stroke-width='6'/>"
         f"<path d='M330 520 L560 520 L560 980 L340 980 Z' fill='#1E2340'/>"
         f"<path d='M340 980 L560 980' stroke='{MUD_D}' stroke-width='30'/>"
         f"<path d='M352 560 L352 940' stroke='{CYAN}' stroke-width='5' stroke-dasharray='14 10'/>"
         f"<path d='M340 560 L364 560 M340 940 L364 940' stroke='{CYAN}' stroke-width='5'/>")


def boat(col):
    return (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><path d='M-80 0 L80 0 L60 36 L-60 36 Z' fill='{col}'/>"
            f"<path d='M-10 0 L-10 -90' stroke-width='6'/><path d='M-6 -86 L50 -10 L-6 -10 Z' fill='#F4F1FF' stroke-width='5'/></g>")


MUDFLAT = (f"<path d='M-20 700 Q120 680 270 700 Q420 720 560 690 L560 1000 L-20 1000 Z' fill='{MUD}' stroke='{INK}' stroke-width='5'/>"
           + "".join(f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r/3:.0f}' fill='{MUD_D}'/>" for x, y, r in [(80, 760, 30), (300, 800, 40), (460, 740, 24), (190, 870, 34)]))

SEAFLOOR = (f"<path d='M-20 760 Q140 740 280 765 Q420 790 560 755 L560 1000 L-20 1000 Z' fill='{MUD}' stroke='{INK}' stroke-width='5'/>"
            + "".join(f"<path d='M{x} {y} q8 -14 16 0 z' fill='#F4F1FF' stroke='{INK}' stroke-width='3'/>" for x, y in [(60, 800), (230, 850), (400, 810), (500, 880)])
            + f"<g stroke='{INK}' stroke-width='5'><path d='M330 770 q-6 -50 10 -80 q14 30 4 80 z' fill='#E46F5E'/><path d='M150 780 q-10 -40 6 -60 q10 30 4 60 z' fill='#B48CFF'/></g>")

MOUNTAINS = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
             f"<path d='M-40 820 L90 330 L180 560 L280 250 L400 520 L470 380 L600 820 Z' fill='#5A4A6A'/>"
             f"<path d='M90 330 L60 450 L120 420 Z M280 250 L245 380 L320 360 Z' fill='#8E7EA0' stroke-width='4'/>"
             f"<path d='M-40 820 L600 820 L600 1000 L-40 1000 Z' fill='{MUD}'/></g>")

UNDERWATER_RANGE = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.95'>"
                    f"<path d='M-40 830 L60 560 L140 700 L230 470 L330 690 L420 540 L600 830 Z' fill='#2F5B6E'/>"
                    f"<path d='M230 470 L215 520 L250 515 Z' fill='#FF6B6B'/></g>")

SIGN = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><path d='M120 820 L120 660' stroke-width='9'/>"
        f"<path d='M40 620 L200 620 L230 650 L200 680 L40 680 Z' fill='{GLOW}'/>"
        f"<text x='128' y='662' text-anchor='middle' font-size='28' font-weight='900' fill='{INK}' stroke='none' font-family='Inter'>PACIFIC</text></g>")

TRENCH = (f"<g stroke='{INK}' stroke-width='7' stroke-linejoin='round'>"
          f"<path d='M-40 300 L170 300 L250 880 L290 880 L370 300 L600 300 L600 1000 L-40 1000 Z' fill='{MUD}'/>"
          f"<path d='M170 300 L250 880 L290 880 L370 300' fill='none' stroke='{MUD_D}' stroke-width='5'/></g>"
          f"<path d='M420 310 L420 870' stroke='{CYAN}' stroke-width='5' stroke-dasharray='14 10'/>"
          f"<path d='M405 310 L435 310 M405 870 L435 870' stroke='{CYAN}' stroke-width='5'/>")
EVEREST = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'><path d='M-70 0 L0 -430 L70 0 Z' fill='#8E7EA0'/>"
           f"<path d='M0 -430 L-24 -290 L-6 -310 L10 -280 L24 -300 Z' fill='#F4F1FF' stroke-width='4'/></g>")

HOUSES = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<path d='M-20 860 L560 860 L560 1000 L-20 1000 Z' fill='#6CC46A'/>"
          f"<rect x='60' y='740' width='130' height='120' fill='#E46F5E'/><path d='M45 745 L125 680 L205 745 Z' fill='#B8483C'/>"
          f"<rect x='330' y='760' width='120' height='100' fill='#FFE9A8'/><path d='M315 765 L390 705 L465 765 Z' fill='#8A5A3C'/></g>")

CLOUD = (f"<g stroke='{INK}' stroke-width='6'><path d='M-110 30 Q-130 -20 -80 -30 Q-70 -80 -10 -70 Q30 -110 80 -60 Q130 -60 120 -10 Q150 30 100 40 Z' fill='#9AA3B8'/></g>")
SUN = (f"<g stroke='{INK}' stroke-width='7'><circle r='70' fill='#FFB547'/></g>")
DEAD_FIELD = (f"<path d='M-20 700 L560 700 L560 1000 L-20 1000 Z' fill='{DRY}' stroke='{INK}' stroke-width='5'/>"
              + "".join(f"<path d='M{x} 760 L{x} 700 M{x} 715 L{x-12} 700 M{x} 725 L{x+12} 708' stroke='#7A5A30' stroke-width='5'/>" for x in range(30, 540, 55))
              + "".join(f"<path d='M{x} {y} l18 10 l-6 16' stroke='{MUD_D}' stroke-width='4' fill='none'/>" for x, y in [(80, 820), (240, 880), (400, 830), (300, 790)]))
RIVERBEDS = (f"<g fill='none' stroke-linecap='round'><path d='M-20 640 Q80 600 160 660 Q240 720 320 680 Q400 640 560 700' stroke='{SEA}' stroke-width='22'/>"
             f"<path d='M160 660 Q180 720 150 790' stroke='{SEA}' stroke-width='14'/><ellipse cx='420' cy='770' rx='90' ry='26' fill='{SEA}' stroke='{INK}' stroke-width='4'/></g>")


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


G = 270, 520  # globe centre

scenes = [
    # 1. Earth from space: the blue ocean drains away to brown (no hero). Title card.
    {"bg": "space", "camera": "zoom_in", "zoom": 1.15, "cx": 270, "cy": 520,
     "fx": [{"type": "stars", "n": 50, "speed": 0.5}],
     "objects": [{"id": "g1dry", "x": G[0], "y": G[1], "scale": 1.3, "svg": DRY_GLOBE, "anim": {"spin": 6}},
                 {"id": "g1sea", "x": G[0], "y": G[1], "scale": 1.3, "svg": BLUE_GLOBE, "anim": {"spin": 6},
                  "keys": [{"at": "vanished overnight", "opacity": 0, "dur": 1.6, "ease": "in"}]}]},
    # 2. Sky: one last drop shrinks to nothing (no hero).
    {"start": "Every last drop", "bg": "sky", "camera": "push", "transition": "zoom",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.5}, {"type": "pulse", "x": 270, "y": 560, "r": 60, "period": 1.0, "color": CYAN}],
     "objects": [{"id": "drop", "x": 270, "y": 560, "scale": 1.3, "svg": DROP, "anim": {"bob": 8, "period": 0.9},
                  "keys": [{"at": "Every last drop+0.5", "scale": 0.0, "dur": 0.6, "ease": "in", "sfx": "pop"}]}]},
    # 3. Dawn beach: you walk down... but there's no sea.
    {"start": "You wake up", "bg": "dusk", "camera": "pan_right", "transition": "cut",
     "props": BEACH, "fx": [{"type": "dust", "n": 10}],
     "actors": [hero(120, 812, 1.15, pose="walk_a", face="happy",
                     keys=[{"at": "You wake up", "x": 300, "dur": 2.6, "cycle": "walk", "ease": "linear"},
                           {"at": "and the sand", "cycle": None, "pose": "idle", "face": "shocked", "look": 0.8, "dur": 0.12}])]},
    # 4. The slope that becomes a cliff into a 4 km valley: tilt down, tiny you at the top.
    {"start": "keeps sloping down", "bg": "void", "camera": "static", "transition": "cut",
     "cam": [{"at": 0, "zoom": 1.3, "cx": 270, "cy": 540, "dur": 0.1},
             {"at": "until it drops", "zoom": 1.15, "cx": 290, "cy": 720, "dur": 2.0, "ease": "inout"}],
     "props": SLOPE, "fx": [{"type": "dust", "n": 16}],
     "actors": [hero(250, 492, 0.45, pose="walk_a", face="worried", rot=12, shadow=False,
                     keys=[{"at": "keeps sloping down", "x": 318, "y": 516, "dur": 2.0, "cycle": "walk", "ease": "linear"},
                           {"at": "until it drops", "cycle": None, "pose": "catch", "face": "shocked", "rot": 0, "dur": 0.12}])]},
    # 5. Mud flats: boats tipped over (no hero).
    {"start": "Boats lie", "bg": "desert", "camera": "pan_left", "transition": "whip", "whip_dir": "left",
     "props": MUDFLAT, "fx": [{"type": "dust", "n": 18}],
     "objects": [{"id": "b1", "x": 150, "y": 720, "rot": -28, "scale": 1.2, "svg": boat("#E46F5E"), "anim": {"sway": 2, "period": 2.4}},
                 {"id": "b2", "x": 390, "y": 760, "rot": 22, "scale": 0.9, "svg": boat(GLOW), "anim": {"sway": 2, "period": 2.0}},
                 {"id": "b3", "x": 280, "y": 860, "rot": -12, "scale": 0.7, "svg": boat(CYAN), "anim": {"sway": 1.5, "period": 2.8}}]},
    # 6. Earth from orbit: the dry globe, 70% (no hero).
    {"start": "and about seventy", "bg": "earth_orbit", "camera": "pull", "transition": "cut",
     "props": f"<ellipse cx='270' cy='1110' rx='720' ry='470' fill='{DRY}' stroke='{INK}' stroke-width='6'/>",
     "fx": [{"type": "stars", "n": 40, "speed": 0.4}, {"type": "rays", "x": 270, "y": 560, "spin": 6, "opacity": 0.12, "color": GLOW}],
     "objects": [{"id": "g6", "x": 270, "y": 560, "scale": 1.1, "svg": DRY_GLOBE, "anim": {"spin": 10}}]},
    # 7. Walking across the old sea floor.
    {"start": "So you climb down", "bg": "sky", "camera": "pan_right", "transition": "cut",
     "props": SEAFLOOR, "fx": [{"type": "clouds", "speed": 1.2, "opacity": 0.5}],
     "actors": [hero(90, 812, 1.1, pose="walk_a", face="determined",
                     keys=[{"at": "So you climb down", "x": 360, "dur": 4.2, "cycle": "walk", "ease": "linear"}])]},
    # 8. A wall of mountains, you tiny at the base (wide = no hero).
    {"start": "Halfway there", "bg": "dusk", "camera": "tilt_up", "from_y": 760, "to_y": 420, "zoom": 1.3, "transition": "zoom",
     "props": MOUNTAINS, "fx": [{"type": "dust", "n": 14}],
     "actors": [hero(250, 820, 0.4, pose="idle", face="shocked", look=0.2,
                     keys=[{"at": "you hit a wall", "pose": "reach_up", "dur": 0.15}])]},
    # 9. The range wraps the planet like a baseball seam (no hero).
    {"start": "A range that winds", "bg": "space", "camera": "push", "transition": "flash",
     "fx": [{"type": "stars", "n": 50, "speed": 0.5}, {"type": "pulse", "x": 270, "y": 540, "r": 160, "period": 1.6, "color": RED}],
     "objects": [{"id": "g9", "x": 270, "y": 540, "scale": 1.25, "svg": SEAM_GLOBE, "anim": {"spin": 18}}]},
    # 10. Underwater: the same range, hidden the whole time (no hero).
    {"start": "It's about sixty-five", "bg": "underwater", "camera": "pan_left", "transition": "cut",
     "props": UNDERWATER_RANGE, "fx": [{"type": "bubbles", "n": 22}]},
    # 11. Hiking to the Pacific.
    {"start": "Then you hike", "bg": "desert", "camera": "drift", "transition": "whip", "whip_dir": "right",
     "props": SIGN, "fx": [{"type": "speedlines", "dir": "left", "n": 10, "speed": 1.2}],
     "actors": [hero(240, 825, 1.15, pose="run_a", face="happy",
                     keys=[{"at": "Then you hike", "x": 380, "dur": 3.4, "cycle": "walk", "ease": "linear"}])]},
    # 12. The Mariana Trench: Everest drops in and still sits 2 km under the rim.
    {"start": "It's eleven kilometers", "bg": "void", "camera": "static", "transition": "cut",
     "props": TRENCH, "fx": [{"type": "dust", "n": 14}],
     "cam": [{"at": 0, "zoom": 1.0, "cx": 270, "cy": 560, "dur": 0.1},
             {"at": "its peak", "zoom": 1.5, "cx": 270, "cy": 420, "dur": 1.0, "ease": "out"}],
     "objects": [{"id": "ev", "x": 270, "y": -120, "svg": EVEREST, "scale": 1.0,
                  "keys": [{"at": "dropped Mount Everest", "y": 880, "dur": 0.7, "ease": "in", "sfx": "thud"}]},
                 {"id": "rim", "x": 270, "y": 300, "svg": f"<path d='M-110 0 L110 0' stroke='{GLOW}' stroke-width='6' stroke-dasharray='12 8'/>",
                  "anim": {"flicker": 0.3, "period": 0.6}}]},
    # 13. Back home: the sky changes (no hero).
    {"start": "But back home", "bg": "sky", "camera": "pan_left", "transition": "flash",
     "props": HOUSES, "fx": [{"type": "clouds", "speed": 2.0, "opacity": 0.7}]},
    # 14. Rain from the ocean: grey clouds, rain.
    {"start": "A lot of the rain", "bg": "city_day", "camera": "push", "transition": "cut",
     "fx": [{"type": "rain", "n": 60, "speed": 1.2}],
     "objects": [{"id": "c14a", "x": 140, "y": 480, "svg": CLOUD, "anim": {"drift": [10, 0], "bob": 4, "period": 2}},
                 {"id": "c14b", "x": 390, "y": 440, "scale": 0.8, "svg": CLOUD, "anim": {"drift": [-8, 0], "bob": 4, "period": 2.4},
                  "keys": [{"at": "so the clouds thin", "opacity": 0.2, "scale": 0.5, "dur": 1.2}]}],
     "actors": [hero(260, 815, 1.1, pose="idle", face="neutral", look=-0.4)]},
    # 15. ...and the rain stops.
    {"start": "and the rain stops", "bg": "city_day", "camera": "closeup", "focus": "hero", "zoom": 2.0, "transition": "none",
     "fx": [{"type": "dust", "n": 16}],
     "actors": [hero(260, 815, 1.1, pose="shrug", face="worried", look=-0.4)]},
    # 16. Afternoons scorch.
    {"start": "And without all that", "bg": "desert", "camera": "zoom_in", "zoom": 1.3, "cx": 270, "cy": 560, "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 420, "spin": 10, "opacity": 0.2, "color": "#FFB547"}, {"type": "embers", "n": 18, "color": "#FFB547"}],
     "objects": [{"id": "sun16", "x": 270, "y": 440, "svg": SUN, "anim": {"pulse": 0.08, "period": 0.8}}],
     "actors": [hero(270, 830, 1.2, pose="tired", face="worried", look=0)]},
    # 17. Nights freeze.
    {"start": "and the nights freeze", "bg": "snow", "camera": "drift", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "snow", "n": 60, "speed": 1.0}],
     "actors": [hero(220, 810, 1.15, pose="crouch", face="sad", look=0.3)]},
    # 18. Fields turn to dust (no hero).
    {"start": "Fields turn", "bg": "day_park", "camera": "pan_right", "transition": "cut",
     "props": DEAD_FIELD, "fx": [{"type": "dust", "n": 30, "speed": 1.4}]},
    # 19. Earth from orbit turns red like Mars (no hero).
    {"start": "Earth starts to look", "bg": "earth_orbit", "camera": "zoom_in", "zoom": 1.2, "cx": 270, "cy": 540, "transition": "zoom",
     "props": f"<ellipse cx='270' cy='1110' rx='720' ry='470' fill='{MARS}' stroke='{INK}' stroke-width='6'/>",
     "fx": [{"type": "stars", "n": 40}],
     "objects": [{"id": "g19m", "x": 270, "y": 540, "scale": 1.2, "svg": MARS_GLOBE, "anim": {"spin": 8}},
                 {"id": "g19d", "x": 270, "y": 540, "scale": 1.2, "svg": DRY_GLOBE, "anim": {"spin": 8},
                  "keys": [{"at": "like Mars", "opacity": 0, "dur": 0.9}]}]},
    # 20. Open loop (no hero).
    {"start": "And here's the strange part", "bg": "lab", "camera": "push", "transition": "cut",
     "fx": ["glitch", {"type": "pulse", "x": 270, "y": 540, "r": 40, "period": 1.0, "color": RED}],
     "objects": [{"id": "q20", "x": 270, "y": 560, "svg": f"<text x='0' y='60' text-anchor='middle' font-size='200' font-weight='900' fill='{RED}' stroke='{INK}' stroke-width='10' paint-order='stroke' font-family='Inter'>?</text>",
                  "anim": {"bob": 10, "period": 0.8, "sway": 6}}]},
    # 21. Mars: old rivers and a sea that fade away (no hero).
    {"start": "Scientists think Mars", "bg": "mars", "camera": "reveal", "cx": 300, "cy": 700, "zoom": 2.0, "transition": "flash",
     "props": "", "fx": [{"type": "dust", "n": 22, "color": "#E8A070"}],
     "objects": [{"id": "rv", "x": 0, "y": 0, "svg": RIVERBEDS, "anim": {"flicker": 0.08, "period": 1.2},
                  "keys": [{"at": "and lost it", "opacity": 0, "dur": 1.2}]}]},
    # 22. Loop: Mars from space, its old sea fading, same framing as the opening globe (no hero).
    {"start": "So somewhere out there", "bg": "space", "camera": "pull", "transition": "cut",
     "fx": [{"type": "stars", "n": 50, "speed": 0.5}],
     "objects": [{"id": "g22", "x": G[0], "y": G[1], "scale": 1.3, "svg": MARS_GLOBE, "anim": {"spin": 6}},
                 {"id": "g22s", "x": G[0], "y": G[1], "scale": 1.3, "svg": OLD_SEA_ON_MARS, "anim": {"spin": 6}, "opacity": 0.8,
                  "keys": [{"at": "woke up", "opacity": 0, "dur": 1.4}]}]},
]


def ttl(at, until, text, small=None, color=GLOW, size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


hud = [
    {"type": "title", "at": 0.05, "until": "Every last drop", "small": "WHAT IF EVERY OCEAN", "text": "VANISHED?", "color": CYAN, "size": 74, "top": 150},
    ttl("about four kilometers", "Boats lie", "4 KM DEEP", small="THE AVERAGE OCEAN", color=CYAN, size=90),
    ttl("about seventy percent", "So you climb", "70%", small="OF EARTH: NOW DRY LAND", color=GLOW, size=120),
    ttl("sixty-five thousand", "Then you hike", "65,000 KM", small="LONGEST MOUNTAIN RANGE ON EARTH", color=RED, size=90),
    ttl("eleven kilometers", "so if you dropped", "11 KM", small="MARIANA TRENCH", color=CYAN, size=110),
    ttl("two kilometers", "But back home", "2 KM", small="EVEREST'S PEAK BELOW THE RIM", color=LIME, size=110),
    {"type": "note", "at": "A lot of the rain", "until": "and the rain stops", "label": "REAL SCIENCE", "text": "Much of the rain on land starts as ocean water."},
    ttl("like Mars", "And here's the strange part", "MARS?", color=RED, size=120, captions=False),
]

ep.update({
    "ep": 61,
    "voiceover": "voiceover.wav",
    "accent": CYAN,
    "show_ep": False,
    "thumbnail": "dropped Mount Everest+0.9",
    "highlights": {"vanished overnight": "green", "four kilometers": "amber", "seventy percent": "amber",
                   "sixty-five thousand kilometers": "amber", "eleven kilometers": "amber", "two kilometers": "green",
                   "the rain stops": "amber", "Mars": "amber", "empty beach": "green"},
    "music": [{"track": "music/lost-islands.mp3", "at": 0},
              {"track": "music/deeper.mp3", "at": "But back home"},
              {"track": "music/fate.mp3", "at": "Scientists think Mars"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "until it drops", "amp": 12, "dur": 0.4},
               {"at": "dropped Mount Everest+0.6", "amp": 18, "dur": 0.5}],
    "flashes": [{"at": "and lost it", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
