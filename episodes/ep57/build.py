import json
from pathlib import Path

E = Path(__file__).resolve().parent
ep = json.loads((E / "episode.json").read_text())
INK = "#141218"
RING = "#E8D7A8"
RING2 = "#C9B27A"

# --- props -----------------------------------------------------------------
def earth(r):
    return (f"<circle r='{r}' fill='#5B9BFF' stroke='{INK}' stroke-width='{max(3, r//18)}'/>"
            f"<path d='M{-r*.6} {-r*.35} Q{-r*.25} {-r*.7} {r*.15} {-r*.45} Q{r*.08} {-r*.05} {-r*.35} 0 Q{-r*.7} {-r*.08} {-r*.6} {-r*.35} Z' fill='#3FAE6A' stroke='{INK}' stroke-width='{max(2, r//30)}'/>"
            f"<path d='M{r*.25} {r*.25} Q{r*.6} {r*.08} {r*.75} {r*.42} Q{r*.5} {r*.75} {r*.15} {r*.6} Z' fill='#3FAE6A' stroke='{INK}' stroke-width='{max(2, r//30)}'/>"
            f"<path d='M{-r*.9} {r*.2} Q0 {r*.45} {r*.9} {r*.2}' stroke='#F4F1FF' stroke-width='{max(2, r//25)}' fill='none' opacity='.35'/>")


def ringed_earth(r=120):
    rx, ry = r * 2.05, r * 0.5
    back = (f"<ellipse rx='{rx}' ry='{ry}' fill='none' stroke='{RING2}' stroke-width='{r*.28}' opacity='.75'/>"
            f"<ellipse rx='{rx*.82}' ry='{ry*.82}' fill='none' stroke='{RING}' stroke-width='{r*.14}' opacity='.8'/>")
    front = (f"<path d='M{-rx} 0 A{rx} {ry} 0 0 0 {rx} 0' fill='none' stroke='{RING2}' stroke-width='{r*.28}' opacity='.9'/>"
             f"<path d='M{-rx*.82} 0 A{rx*.82} {ry*.82} 0 0 0 {rx*.82} 0' fill='none' stroke='{RING}' stroke-width='{r*.14}'/>"
             f"<path d='M{-rx*1.07} 0 A{rx*1.07} {ry*1.14} 0 0 0 {rx*1.07} 0' fill='none' stroke='{INK}' stroke-width='3' opacity='.6'/>")
    return f"<g transform='rotate(-18)'>{back}</g>", f"<g transform='rotate(-18)'>{earth(r)}</g>", f"<g transform='rotate(-18)'>{front}</g>"


def arch(cy=760, rx=420, ry=520, w=46, op=0.9):
    return (f"<path d='M{270-rx} {cy} A{rx} {ry} 0 0 1 {270+rx} {cy}' fill='none' stroke='{RING2}' stroke-width='{w+18}' opacity='{op*.45}'/>"
            f"<path d='M{270-rx} {cy} A{rx} {ry} 0 0 1 {270+rx} {cy}' fill='none' stroke='{RING}' stroke-width='{w}' opacity='{op}'/>"
            f"<path d='M{270-rx+30} {cy} A{rx-30} {ry-30} 0 0 1 {270+rx-30} {cy}' fill='none' stroke='#FFF6D8' stroke-width='{w*.25}' opacity='{op}'/>")


HOUSE = (f"<g stroke='{INK}' stroke-width='5' stroke-linejoin='round'><rect x='-40' y='-60' width='80' height='60' fill='#FF8A6B'/>"
         f"<path d='M-50 -60 L0 -100 L50 -60 Z' fill='#C0504D'/><rect x='-12' y='-34' width='24' height='34' fill='#6B4A3A'/></g>")
ROCKET = (f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
          f"<path d='M0 -110 Q34 -70 30 20 L-30 20 Q-34 -70 0 -110 Z' fill='#F4F1FF'/>"
          f"<path d='M-30 -10 L-56 40 L-30 30 Z M30 -10 L56 40 L30 30 Z' fill='#FF6B6B'/>"
          f"<circle cy='-46' r='14' fill='#7FB3FF'/></g>"
          f"<path d='M-20 24 Q0 110 20 24 Z' fill='#FFB547'/><path d='M-10 24 Q0 70 10 24 Z' fill='#FFE9A8'/>")
CHUNK = (f"<path d='M-22 -10 L-6 -24 L18 -18 L26 4 L10 22 L-16 18 Z' fill='#DCE6F0' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
         f"<path d='M-8 -12 L8 -8' stroke='#FFFFFF' stroke-width='4'/>")
ROCK = (f"<path d='M-20 -8 L-4 -20 L16 -14 L22 6 L6 18 L-14 14 Z' fill='#8E7F72' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
TRILO = (f"<g stroke='{INK}' stroke-width='4' stroke-linejoin='round'>"
         f"<path d='M-34 0 Q-34 -26 0 -28 Q34 -26 34 0 L30 30 Q0 50 -30 30 Z' fill='#C9A26B'/>"
         f"<path d='M-34 0 Q0 -14 34 0' fill='none'/>"
         f"<path d='M-12 -26 L-12 40 M12 -26 L12 40' fill='none' stroke-width='3'/>"
         f"<path d='M-31 12 L31 12 M-30 24 L30 24' fill='none' stroke-width='3'/>"
         f"<path d='M-14 -28 Q-30 -60 -46 -62 M14 -28 Q30 -60 46 -62' fill='none' stroke-width='3'/></g>"
         f"<circle cx='-20' cy='-12' r='6' fill='#F4F1FF' stroke='{INK}' stroke-width='2'/><circle cx='20' cy='-12' r='6' fill='#F4F1FF' stroke='{INK}' stroke-width='2'/>"
         f"<circle cx='-20' cy='-14' r='3' fill='{INK}'/><circle cx='20' cy='-14' r='3' fill='{INK}'/>")
SHADOW_BAND = "<rect x='-400' y='-90' width='800' height='180' fill='#0A0820' opacity='.45'/>"
CRATER = (f"<circle r='12' fill='#6B4A3A' stroke='{INK}' stroke-width='3'/><circle r='6' fill='#3A2A20'/>")


def hero(x, y, scale, **kw):
    a = {"id": "hero", "char": "hero", "x": x, "y": y, "scale": scale}
    a.update(kw)
    return a


def ttl(at, until, text, small=None, color="#FFD27A", size=86, top=160, captions=True, **kw):
    d = {"type": "title", "at": at, "until": until, "text": text, "color": color, "size": size, "top": top, "captions": captions}
    if small:
        d["small"] = small
    d.update(kw)
    return d


def orbit_shot(pfx, start=None, transition="none"):
    b, e, f = ringed_earth(130)
    s = {"bg": "earth_orbit", "camera": "pull", "transition": transition,
         "fx": [{"type": "stars", "n": 60, "speed": 0.4}, {"type": "rays", "x": 270, "y": 560, "spin": 5, "opacity": 0.1, "color": RING}],
         "objects": [{"id": f"{pfx}b", "x": 270, "y": 560, "svg": b, "anim": {"sway": 3, "period": 5}},
                     {"id": f"{pfx}e", "x": 270, "y": 560, "svg": e, "anim": {"sway": 3, "period": 5, "bob": 6}},
                     {"id": f"{pfx}f", "x": 270, "y": 560, "svg": f, "front": True, "anim": {"sway": 3, "period": 5}}]}
    if start:
        s["start"] = start
    return s


scenes = [
    # 1. Ringed Earth in orbit (no hero).
    orbit_shot("s1"),
    # 2. Night sky: a giant glowing arch over the city, tiny hero looking up.
    {"start": "Tonight", "bg": "night_city", "camera": "tilt_up", "from_y": 700, "to_y": 430, "zoom": 1.25, "transition": "whip", "whip_dir": "left",
     "fx": ["stars", {"type": "dust", "n": 16, "color": RING}],
     "props": arch(cy=820, rx=430, ry=560),
     "actors": [hero(170, 812, 0.9, pose="point", face="shocked", look=0.5,
                     keys=[{"at": "the whole sky", "pose": "cheer", "face": "happy", "dur": 0.3}])]},
    # 3. Twenty Earths wide: a long ring band over a row of tiny Earths (no hero).
    {"start": "But it's not", "bg": "void", "camera": "pan_right", "transition": "zoom",
     "fx": [{"type": "rays", "x": 270, "y": 520, "spin": 6, "opacity": 0.12, "color": RING}, {"type": "dust", "n": 20}],
     "objects": [{"id": "s3r", "x": 270, "y": 560, "svg": f"<ellipse rx='300' ry='80' fill='none' stroke='{RING}' stroke-width='40' opacity='.9'/><ellipse rx='300' ry='80' fill='none' stroke='{RING2}' stroke-width='10'/>",
                  "anim": {"sway": 4, "period": 4}}]
     + [{"id": f"s3e{i}", "x": 30 + i * 24, "y": 700, "svg": earth(10), "opacity": 0,
         "keys": [{"at": f"Saturn's rings+{0.06 * i:.2f}", "opacity": 1, "dur": 0.15}], "anim": {"bob": 3, "period": 1 + i % 3 * 0.3}}
        for i, _ in enumerate(range(21))]},
    # 4. Edge-on: the ring is a razor slab next to a house (no hero).
    {"start": "yet most", "bg": "void", "camera": "zoom_in", "zoom": 1.4, "cx": 270, "cy": 640, "transition": "cut",
     "fx": [{"type": "pulse", "x": 270, "y": 640, "r": 40, "period": 1.2, "color": RING}],
     "objects": [{"id": "s4r", "x": 270, "y": 640, "svg": f"<rect x='-420' y='-6' width='840' height='12' rx='6' fill='{RING}' stroke='{INK}' stroke-width='3'/>",
                  "anim": {"drift": [-14, 0]}},
                 {"id": "s4h", "x": 300, "y": 700, "svg": HOUSE, "opacity": 0, "keys": [{"at": "a house", "opacity": 1, "y": 700, "dur": 0.25, "ease": "back", "sfx": "pop"}]}]},
    # 5. Equator desert, hero with the worst seat.
    {"start": "So if you live", "bg": "desert", "camera": "push", "transition": "whip", "whip_dir": "right",
     "fx": [{"type": "dust", "n": 26, "color": "#FFD27A"}, {"type": "rays", "x": 380, "y": 520, "spin": 4, "opacity": 0.1}],
     "props": f"<path d='M-20 700 L560 700' stroke='#C8FF4D' stroke-width='5' stroke-dasharray='16 12' opacity='.7'/>",
     "actors": [hero(200, 826, 1.25, pose="idle", face="happy", look=0.4,
                     keys=[{"at": "the worst seat", "pose": "shrug", "face": "bored", "dur": 0.3}])]},
    # 6. Look straight up: a thin silver line overhead.
    {"start": "The rings sit", "bg": "sky", "camera": "reveal", "zoom": 2.2, "cx": 270, "cy": 420, "transition": "cut",
     "fx": [{"type": "clouds", "speed": 1.0, "opacity": 0.6}, {"type": "pulse", "x": 270, "y": 420, "r": 30, "period": 1.4, "color": "#F4F1FF"}],
     "props": f"<path d='M-40 420 L580 420' stroke='#FFF6D8' stroke-width='26' opacity='.3'/><path d='M-40 420 L580 420' stroke='#E8D7A8' stroke-width='8'/>"},
    # 7. Mid-latitude city by day: huge arch, shadow band sliding across.
    {"start": "Everyone else", "bg": "city_day", "camera": "pan_left", "transition": "cut",
     "fx": [{"type": "clouds", "speed": 0.7, "opacity": 0.5}],
     "props": arch(cy=830, rx=360, ry=600, w=60, op=0.95),
     "objects": [{"id": "s7s", "x": 900, "y": 700, "svg": SHADOW_BAND, "front": True,
                  "keys": [{"at": "plus a giant shadow", "x": 270, "dur": 1.2, "ease": "out"}]}]},
    # 8. Winter under the shadow (no hero).
    {"start": "In winter", "bg": "snow", "camera": "drift", "transition": "flash",
     "fx": [{"type": "snow", "n": 70, "speed": 1.2}],
     "props": arch(cy=820, rx=440, ry=520, w=40, op=0.7),
     "objects": [{"id": "s8d", "x": 270, "y": 480, "svg": "<rect x='-400' y='-600' width='800' height='1200' fill='#0A0820'/>", "opacity": 0, "front": True,
                  "keys": [{"at": "darker", "opacity": 0.45, "dur": 1.2}]}]},
    # 9. Rocket threading through ice and rock (no hero).
    {"start": "Every rocket", "bg": "sky", "camera": "static", "transition": "whip", "whip_dir": "left",
     "fx": [{"type": "speedlines", "dir": "left", "speed": 1.6, "n": 26}],
     "objects": [{"id": "s9r", "x": 270, "y": 900, "svg": ROCKET, "front": True, "anim": {"sway": 3, "period": 0.3},
                  "keys": [{"at": "Every rocket", "y": 600, "dur": 1.4, "ease": "out"},
                           {"at": "a storm", "x": 200, "rot": -14, "dur": 0.35, "sfx": "swish"},
                           {"at": "ice and rock", "x": 300, "rot": 10, "dur": 0.35}]}]
     + [{"id": f"s9c{i}", "x": 620 + i * 90, "y": 200 + (i * 137) % 420, "svg": CHUNK if i % 2 else ROCK, "scale": 1 + (i % 3) * 0.4,
         "anim": {"spin": 90 + i * 20, "drift": [-170 - i * 10, 0]}} for i in range(8)]},
    # 10. It already happened: ancient Earth, far out in space (no hero).
    {"start": "And scientists", "bg": "space", "camera": "zoom_in", "zoom": 1.35, "cx": 250, "cy": 560, "transition": "flash",
     "fx": ["stars", {"type": "glitch"}],
     "objects": [{"id": "s10b", "x": 250, "y": 560, "svg": ringed_earth(90)[0], "anim": {"spin": 4}},
                 {"id": "s10e", "x": 250, "y": 560, "svg": ringed_earth(90)[1].replace("#3FAE6A", "#B98A5B"), "anim": {"bob": 4, "period": 3}},
                 {"id": "s10f", "x": 250, "y": 560, "svg": ringed_earth(90)[2], "front": True, "anim": {"spin": 4}}]},
    # 11. Craters popping along the old equator (no hero).
    {"start": "ancient craters", "bg": "void", "camera": "push", "transition": "cut",
     "fx": [{"type": "rays", "x": 270, "y": 600, "spin": 5, "opacity": 0.12, "color": "#FF8A6B"}],
     "objects": [{"id": "s11g", "x": 270, "y": 600, "svg": f"<circle r='230' fill='#3E7BD8' stroke='{INK}' stroke-width='8'/>"
                  f"<path d='M-160 -120 Q-40 -200 90 -150 Q160 -40 60 0 Q-80 20 -160 -120 Z' fill='#B98A5B' stroke='{INK}' stroke-width='5'/>"
                  f"<path d='M-200 60 Q-60 30 120 80 Q60 190 -80 170 Z' fill='#B98A5B' stroke='{INK}' stroke-width='5'/>"
                  f"<path d='M-230 0 L230 0' stroke='#FFD27A' stroke-width='6' stroke-dasharray='18 12'/>", "anim": {"sway": 2, "period": 4}}]
     + [{"id": f"s11c{i}", "x": 270 - 200 + i * 20, "y": 600 + ((i * 37) % 70) - 35, "svg": CRATER, "opacity": 0, "front": True,
         "keys": [{"at": f"ancient craters+{0.12 * i:.2f}", "opacity": 1, "scale": 1, "dur": 0.12}]} for i in range(21)]},
    # 12. The ring collapsing onto ancient Earth (no hero).
    {"start": "the pattern a falling", "bg": "earth_orbit", "camera": "drift", "transition": "cut",
     "fx": [{"type": "speedlines", "dir": "left", "n": 20, "speed": 1.2}, {"type": "embers", "n": 30, "color": "#FFB547"}],
     "objects": [{"id": f"s12r{i}", "x": 80 + i * 60, "y": 260 + (i % 3) * 30, "svg": ROCK, "scale": 0.8,
                  "anim": {"spin": 120, "drift": [-30, 150 + i * 8]}} for i in range(7)]},
    # 13. Trilobites on the ancient seabed, the arch shimmering above the water (punchline).
    {"start": "The greatest sky", "bg": "underwater", "camera": "reveal", "zoom": 2.0, "cx": 270, "cy": 330, "transition": "zoom",
     "fx": [{"type": "bubbles", "n": 24}, {"type": "rays", "x": 270, "y": 120, "spin": 3, "opacity": 0.12}],
     "props": arch(cy=520, rx=380, ry=380, w=30, op=0.45),
     "objects": [{"id": f"s13t{i}", "x": x, "y": y, "svg": TRILO, "scale": s, "rot": r, "anim": {"bob": 3, "drift": [d, 0], "period": 0.6 + i * 0.2}}
                 for i, (x, y, s, r, d) in enumerate([(120, 780, 1.0, 0, 8), (300, 760, 1.3, 0, -6), (420, 790, 0.8, 0, 10)])]
     + [{"id": "s13q", "x": 300, "y": 640, "svg": f"<text x='0' y='0' text-anchor='middle' font-family='Chakra Petch' font-weight='700' font-size='64' fill='#FFD27A' stroke='{INK}' stroke-width='3'>!</text>",
         "opacity": 0, "front": True, "keys": [{"at": "trilobites", "opacity": 1, "dur": 0.15, "ease": "back", "sfx": "boing"}]}]},
    # 14. Loop: back to the ringed Earth in orbit.
    orbit_shot("s14", start="trilobites+0.6", transition="zoom"),
]

hud = [
    {"type": "title", "at": 0.05, "until": "Tonight", "small": "WHAT IF EARTH HAD", "text": "RINGS?", "sub": "LIKE SATURN",
     "color": RING, "size": 110, "top": 150},
    ttl("twenty Earths wide", "yet most", "20 EARTHS WIDE", small="SATURN'S RINGS", color="#9BF6FF", size=84),
    ttl("thinner than a house", "So if you live", "THINNER THAN A HOUSE", color="#FFD27A", size=64),
    ttl("the worst seat", "The rings sit", "WORST SEAT", small="THE EQUATOR", color="#C8FF4D", size=96),
    ttl("four hundred", "the pattern a falling", "466 MILLION", small="YEARS AGO", color="#FF8A6B", size=92),
    ttl("trilobites", "trilobites+0.6", "TRILOBITES", small="THE ONLY AUDIENCE", color="#FFD27A", size=86),
]

ep.update({
    "ep": 57,
    "voiceover": "voiceover.wav",
    "accent": RING,
    "show_ep": False,
    "thumbnail": "the giant arch",
    "highlights": {"twenty Earths wide": "green", "thinner than a house": "amber", "worst seat": "green",
                   "four hundred and sixty-six million years": "amber", "trilobites": "amber"},
    "music": [{"track": "music/syntheticity.mp3", "at": 0},
              {"track": "music/surreptitious.mp3", "at": "In winter"},
              {"track": "music/destiny.mp3", "at": "And scientists"}],
    "music_db_below_voice": 20,
    "hud": hud,
    "shakes": [{"at": "a storm", "amp": 10, "dur": 0.4},
               {"at": "already happened", "amp": 14, "dur": 0.5}],
    "flashes": [{"at": "Earth may really", "dur": 0.15, "color": "#fff"}],
    "scenes": scenes,
})
(E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print("scenes", len(scenes))
