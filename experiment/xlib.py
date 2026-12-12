"""Shared props and helpers for the Dec 2026 growth experiment (short, payoff-first Shorts)."""
import json
from pathlib import Path

INK = "#141218"
GLOW = lambda r, c, o=0.18: "".join(f"<circle r='{r*k:.0f}' fill='{c}' opacity='{o}'/>" for k in (1.0, 0.75, 0.5))


def text(t, size=60, color="#F4F1FF", y=0, weight=900, stroke=True):
    s = f" stroke='{INK}' stroke-width='{max(4, size//9)}' paint-order='stroke'" if stroke else ""
    return (f"<text y='{y + size*0.35:.0f}' font-size='{size}' font-weight='{weight}' text-anchor='middle' "
            f"font-family='Arial' fill='{color}'{s}>{t}</text>")


def clock(r=150, h=-60, m=40, face="#F4F1FF"):
    ticks = "".join(f"<rect x='-4' y='{-r+12}' width='8' height='{24 if i % 3 == 0 else 12}' rx='3' fill='{INK}' transform='rotate({i*30})'/>" for i in range(12))
    return (GLOW(r + 50, "#FFD27A", 0.08) + f"<circle r='{r}' fill='{face}' stroke='{INK}' stroke-width='10'/>" + ticks
            + f"<rect x='-7' y='-{int(r*.5)}' width='14' height='{int(r*.5)}' rx='6' fill='{INK}' transform='rotate({h})'/>"
            + f"<rect x='-5' y='-{int(r*.72)}' width='10' height='{int(r*.72)}' rx='5' fill='{INK}' transform='rotate({m})'/>")


def hand(r=150, color="#FF4D4D"):
    return (f"<rect x='-3' y='-{int(r*.85)}' width='6' height='{int(r*.85)+22}' rx='3' fill='{color}'/>"
            f"<circle r='12' fill='{color}' stroke='{INK}' stroke-width='4'/>")


def cal(n, top="#FF6B6B"):
    return (f"<rect x='-38' y='-44' width='76' height='88' rx='6' fill='#F4F1FF' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-38' y='-44' width='76' height='22' rx='6' fill='{top}' stroke='{INK}' stroke-width='4'/>"
            f"<text y='28' font-size='{30 if len(str(n)) > 3 else 38}' font-weight='900' text-anchor='middle' font-family='Arial' fill='{INK}'>{n}</text>")


def coin(r=60, label="1¢"):
    return (GLOW(r + 30, "#FFD27A", 0.12) + f"<circle r='{r}' fill='#E8A85C' stroke='{INK}' stroke-width='7'/>"
            f"<circle r='{r-12}' fill='none' stroke='#F7D69A' stroke-width='5'/>" + text(label, int(r * .8), "#FFF3D6", 0))


def bills(n=6, w=150):
    out = ""
    for i in range(n):
        out += (f"<g transform='translate({(i % 2) * 8 - 4} {-i*18})'><rect x='{-w//2}' y='-10' width='{w}' height='26' rx='4' fill='#6BCB77' stroke='{INK}' stroke-width='4'/>"
                f"<circle r='8' cy='3' fill='#4FA35A'/></g>")
    return out


def sun(r=95):
    return GLOW(r * 1.6, "#FFB547", 0.16) + f"<circle r='{r}' fill='#FFD27A' stroke='{INK}' stroke-width='7'/>"


def bolt(s=1.0):
    return (f"<g transform='scale({s})'><path d='M30 -330 L-40 -120 L20 -120 L-60 120 L-10 120 L-70 330 L90 40 L20 40 L100 -170 L40 -170 L80 -330 Z' "
            f"fill='#FFF3A8' stroke='#FFD27A' stroke-width='8' stroke-linejoin='round'/></g>")


def speech(t, w, size=48):
    return (f"<rect x='{-w//2}' y='-44' width='{w}' height='88' rx='40' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-60 42 L-90 84 L-24 42 Z' fill='#F4F1FF' stroke='{INK}' stroke-width='6'/><rect x='-66' y='32' width='48' height='14' fill='#F4F1FF'/>"
            f"<text y='{size*0.36:.0f}' font-size='{size}' font-weight='900' text-anchor='middle' font-family='Arial' fill='{INK}'>{t}</text>")


def save(E, ep):
    # markers' small labels read too small on a phone: show them as title cards instead
    ep["hud"] = [({"type": "title", "at": h["at"], "until": h["until"], "small": h.get("label", ""), "text": h["text"],
                   "color": h.get("color", "#C8FF4D"), "size": min(h.get("size", 80), 80), "captions": True}
                  if h["type"] == "marker" else h) for h in ep["hud"]]
    (E / "episode.json").write_text(json.dumps(ep, indent=1, ensure_ascii=False))
    (E / "voice_request.json").write_text(json.dumps({"engine": "qwen3_clone", "text": ep["script"], "speed": ep.get("qwen_speed", 1.0)}, indent=1))
    print(E.name, "scenes", len(ep["scenes"]), "hud", len(ep["hud"]), "words", len(ep["script"].split()))


HEAD = """import sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parent))
from xlib import *  # noqa
"""


def moon(r=90):
    return (GLOW(r + 40, "#E8E4F4", 0.08) + f"<circle r='{r}' fill='#CFCBD8' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='{-r*.3:.0f}' cy='{-r*.2:.0f}' r='{r*.18:.0f}' fill='#B4AFC2'/><circle cx='{r*.35:.0f}' cy='{r*.1:.0f}' r='{r*.12:.0f}' fill='#B4AFC2'/>"
            f"<circle cx='{-r*.05:.0f}' cy='{r*.45:.0f}' r='{r*.1:.0f}' fill='#B4AFC2'/>")


def strip(h, w=56, color="#F4F1FF"):
    lines = "".join(f"<path d='M{-w//2} {-y} L{w//2} {-y}' stroke='#C9C3D8' stroke-width='3'/>" for y in range(14, h, 14))
    return f"<rect x='{-w//2}' y='{-h}' width='{w}' height='{h}' fill='{color}' stroke='{INK}' stroke-width='6'/>" + lines


def mountain(w=300, h=260, snow=True, color="#6E6A86"):
    cap = (f"<path d='M{-w*.12:.0f} {-h*.72:.0f} L0 {-h} L{w*.12:.0f} {-h*.72:.0f} L{w*.05:.0f} {-h*.66:.0f} L{-w*.03:.0f} {-h*.74:.0f} Z' fill='#F4F1FF'/>"
           if snow else "")
    return f"<path d='M{-w//2} 0 L0 {-h} L{w//2} 0 Z' fill='{color}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>" + cap


def tower(h=300):
    return (f"<path d='M-70 0 Q-20 {-h*.4:.0f} -6 {-h} L6 {-h} Q20 {-h*.4:.0f} 70 0 L40 0 Q0 {-h*.25:.0f} -40 0 Z' fill='#B07A4A' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<rect x='-46' y='{-h*.3:.0f}' width='92' height='10' fill='#8A5E38' stroke='{INK}' stroke-width='3'/>"
            f"<rect x='-26' y='{-h*.6:.0f}' width='52' height='8' fill='#8A5E38' stroke='{INK}' stroke-width='3'/>")


def needle(h=420):
    return (f"<path d='M-46 0 L-30 {-h*.5:.0f} L-14 {-h*.8:.0f} L-3 {-h} L3 {-h} L14 {-h*.8:.0f} L30 {-h*.5:.0f} L46 0 Z' fill='#B9D4E8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{-40 + k*3} {-h*k/12:.0f} L{40 - k*3} {-h*k/12:.0f}' stroke='#7FA7C4' stroke-width='3'/>" for k in range(1, 10)))


def statue(h=160):
    return (f"<rect x='-40' y='-40' width='80' height='40' fill='#9C9682' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-26 -40 L-18 {-h} L18 {-h} L26 -40 Z' fill='#6FB7A0' stroke='{INK}' stroke-width='5'/>"
            f"<circle cy='{-h-18}' r='20' fill='#6FB7A0' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M14 {-h+10} L34 {-h-50}' stroke='#6FB7A0' stroke-width='12' stroke-linecap='round'/>"
            f"<path d='M34 {-h-50} Q46 {-h-74} 34 {-h-84} Q22 {-h-70} 34 {-h-50} Z' fill='#FFB547' stroke='{INK}' stroke-width='3'/>")


def planet(r, c1, c2, ring=False):
    rg = f"<ellipse rx='{r*1.7:.0f}' ry='{r*.35:.0f}' fill='none' stroke='#E8D2B0' stroke-width='10' transform='rotate(-14)'/>" if ring else ""
    return (GLOW(r + 40, c1, 0.12) + f"<circle r='{r}' fill='{c1}' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M{-r*.9:.0f} {-r*.2:.0f} Q0 {-r*.4:.0f} {r*.9:.0f} {-r*.1:.0f}' stroke='{c2}' stroke-width='{r*.14:.0f}' fill='none' opacity='0.7'/>"
            f"<path d='M{-r*.8:.0f} {r*.35:.0f} Q0 {r*.15:.0f} {r*.8:.0f} {r*.4:.0f}' stroke='{c2}' stroke-width='{r*.1:.0f}' fill='none' opacity='0.6'/>" + rg)


def ant(s=1.0, c="#3A2A20"):
    legs = "".join(f"<path d='M{x} 0 L{x+dx} 26' stroke='{c}' stroke-width='5' stroke-linecap='round'/>" for x, dx in ((-14, -14), (0, 0), (14, 14)))
    return (f"<g transform='scale({s})'>{legs}<ellipse cx='-34' rx='22' ry='16' fill='{c}' stroke='{INK}' stroke-width='3'/>"
            f"<ellipse rx='14' ry='11' fill='{c}' stroke='{INK}' stroke-width='3'/><circle cx='26' cy='-4' r='13' fill='{c}' stroke='{INK}' stroke-width='3'/>"
            f"<path d='M32 -14 Q44 -36 54 -30 M26 -16 Q32 -40 42 -38' stroke='{c}' stroke-width='3' fill='none'/></g>")
