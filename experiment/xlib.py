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
