#!/usr/bin/env python3
"""Drawing helpers for the hand-built Scarlet OS dashboard SVGs.

Standard-library only. Emits self-contained SVG (SMIL/CSS animation inside the
file, system font stacks, no scripts, no external fonts, no external images).
"""

from __future__ import annotations

import html
import math
from pathlib import Path

# ---------------------------------------------------------------------------
# Palette
# ---------------------------------------------------------------------------
BG = "#08030B"
WIN_TOP = "#0D040A"
WIN_MID = "#0A0308"
WIN_BOT = "#060205"
PANEL = "#10060C"
PANEL_DEEP = "#0C040A"
CARD_TOP = "#150812"
CARD_BOT = "#0D040A"
BORDER = "#63112B"
BORDER_SOFT = "#4A0E24"
BORDER_DIM = "#2D0B16"
SCARLET = "#FF2D55"
CRIMSON = "#D7143A"
DEEP = "#8E112D"
WINE = "#3A0715"
HOT = "#FF5C77"
ROSE = "#FF8FA3"
BLUSH = "#FFD6E0"
TEXT = "#F7ECEE"
BODY = "#DEC4CC"
MUTED = "#B58C9A"
DIM = "#8A6473"

MONO = "Consolas, 'SFMono-Regular', Menlo, 'DejaVu Sans Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def n(value: float) -> str:
    """Compact number formatting for SVG coordinates."""
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def base_style(extra: str = "") -> str:
    css = f"""
    .mono {{ font-family: {MONO}; }}
    .sans {{ font-family: {SANS}; }}
    .serif {{ font-family: {SERIF}; }}
    .blink {{ animation: hudBlink 1.18s steps(1, end) infinite; }}
    .pulse {{ animation: hudPulse 3.8s ease-in-out infinite; }}
    .spin {{ animation: hudSpin 70s linear infinite; }}
    .spin.rev {{ animation-direction: reverse; animation-duration: 46s; }}
    .dash {{ animation: hudDash 9s linear infinite; }}
    .float {{ animation: hudFloat 5.2s ease-in-out infinite; }}
    .ember {{ animation: hudEmber 6.5s ease-in infinite; }}
    @keyframes hudBlink {{ 0%, 55% {{ opacity: 1; }} 56%, 100% {{ opacity: 0; }} }}
    @keyframes hudPulse {{ 0%, 100% {{ opacity: .45; }} 50% {{ opacity: 1; }} }}
    @keyframes hudSpin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes hudDash {{ to {{ stroke-dashoffset: -260; }} }}
    @keyframes hudFloat {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-5px); }} }}
    @keyframes hudEmber {{
      0% {{ transform: translateY(0); opacity: 0; }}
      18% {{ opacity: .9; }}
      100% {{ transform: translateY(-62px); opacity: 0; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
    }}
"""
    return css + (extra or "")


def defs_common(w: float, h: float, glow=(0.84, 0.06, 0.20), extra: str = "") -> str:
    """Window background, glow, dot grid, window clip and optional extra defs."""
    gx, gy, go = glow
    return f"""
    <linearGradient id="winBg" x1="0" y1="0" x2="0.35" y2="1">
      <stop offset="0" stop-color="{WIN_TOP}"/>
      <stop offset="0.55" stop-color="{WIN_MID}"/>
      <stop offset="1" stop-color="{WIN_BOT}"/>
    </linearGradient>
    <radialGradient id="winGlow" cx="{gx}" cy="{gy}" r="0.8">
      <stop offset="0" stop-color="{CRIMSON}" stop-opacity="{go}"/>
      <stop offset="0.55" stop-color="{DEEP}" stop-opacity="0.06"/>
      <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dotGrid" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{ROSE}" fill-opacity="0.10"/>
    </pattern>
    <clipPath id="winClip">
      <rect x="0.75" y="0.75" width="{n(w - 1.5)}" height="{n(h - 1.5)}" rx="18"/>
    </clipPath>{extra}"""


def backdrop(w: float, h: float) -> str:
    return (
        f'<rect width="{n(w)}" height="{n(h)}" fill="url(#winBg)"/>'
        f'<rect width="{n(w)}" height="{n(h)}" fill="url(#winGlow)"/>'
        f'<rect width="{n(w)}" height="{n(h)}" fill="url(#dotGrid)"/>'
    )


def chrome(w: float, title: str, status: str = "ONLINE", center: bool = True) -> str:
    """Reference-style window chrome: dots, tiny centered title, status right."""
    text_w = len(status) * 8.6
    dot_x = w - 28 - text_w - 12
    return f"""
    <rect x="0" y="0" width="{n(w)}" height="44" fill="#0A0308" opacity="0.72"/>
    <line x1="0" y1="44" x2="{n(w)}" y2="44" stroke="{BORDER_DIM}" stroke-width="1"/>
    <circle cx="27" cy="22" r="4.6" fill="{SCARLET}"/>
    <circle cx="43" cy="22" r="4.6" fill="#A8123A"/>
    <circle cx="59" cy="22" r="4.6" fill="#3D0B1A"/>
    <text x="{n(w / 2)}" y="27" text-anchor="middle" class="mono" font-size="13" letter-spacing="2.2" fill="#D3AFBB">{esc(title)}</text>
    <circle class="pulse" cx="{n(dot_x)}" cy="22" r="3.1" fill="{ROSE}"/>
    <text x="{n(w - 26)}" y="27" text-anchor="end" class="mono" font-size="12.5" letter-spacing="1.6" fill="{ROSE}">{esc(status)}</text>
"""


def frame_border(w: float, h: float, stroke: str = BORDER, width: float = 1.5) -> str:
    return (
        f'<rect x="0.75" y="0.75" width="{n(w - 1.5)}" height="{n(h - 1.5)}" rx="18" '
        f'fill="none" stroke="{stroke}" stroke-width="{width}"/>'
    )


def svg_doc(w: float, h: float, title: str, desc: str, defs: str, style: str, inner: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" width="{n(w)}" height="{n(h)}" role="img" aria-labelledby="svgTitle svgDesc">
  <title id="svgTitle">{esc(title)}</title>
  <desc id="svgDesc">{esc(desc)}</desc>
  <defs>{defs}
  </defs>
  <style>{style}</style>
{inner}
</svg>
"""


def window(w: float, h: float, title: str, desc: str, chrome_title: str, status: str,
           defs: str, style: str, content: str, glow=(0.84, 0.06, 0.20)) -> str:
    """Complete standard window: backdrop, content, chrome, border."""
    all_defs = defs_common(w, h, glow=glow, extra=defs)
    inner = (
        f'<g clip-path="url(#winClip)">\n{backdrop(w, h)}\n{content}\n{chrome(w, chrome_title, status)}\n</g>\n'
        f'{frame_border(w, h)}'
    )
    return svg_doc(w, h, title, desc, all_defs, base_style(style), inner)


# ---------------------------------------------------------------------------
# Geometry
# ---------------------------------------------------------------------------
def polygon_points(cx: float, cy: float, r: float, sides: int = 6, rot: float = 30) -> str:
    pts = []
    for i in range(sides):
        a = math.radians(rot + i * 360 / sides)
        pts.append(f"{n(cx + r * math.cos(a))},{n(cy + r * math.sin(a))}")
    return " ".join(pts)


def hexagon(cx: float, cy: float, r: float, rot: float = 30, **attrs) -> str:
    rendered = " ".join(f'{k.replace("_", "-")}="{esc(v)}"' for k, v in attrs.items())
    return f'<polygon points="{polygon_points(cx, cy, r, 6, rot)}" {rendered}/>'


def diamond(cx: float, cy: float, r: float, **attrs) -> str:
    rendered = " ".join(f'{k.replace("_", "-")}="{esc(v)}"' for k, v in attrs.items())
    pts = f"{n(cx)},{n(cy - r)} {n(cx + r)},{n(cy)} {n(cx)},{n(cy + r)} {n(cx - r)},{n(cy)}"
    return f'<polygon points="{pts}" {rendered}/>'


def plus(cx: float, cy: float, size: float, stroke: str, width: float = 1.2, opacity: float = 0.5) -> str:
    return (
        f'<path d="M{n(cx - size)} {n(cy)}H{n(cx + size)}M{n(cx)} {n(cy - size)}V{n(cy + size)}" '
        f'fill="none" stroke="{stroke}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round"/>'
    )


def tick_marks(cx: float, cy: float, r_in: float, r_out: float, count: int, rot: float = 0,
               **attrs) -> str:
    rendered = " ".join(f'{k.replace("_", "-")}="{esc(v)}"' for k, v in attrs.items())
    parts = []
    for i in range(count):
        a = math.radians(rot + i * 360 / count)
        x1, y1 = cx + r_in * math.cos(a), cy + r_in * math.sin(a)
        x2, y2 = cx + r_out * math.cos(a), cy + r_out * math.sin(a)
        parts.append(f"M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}")
    return f'<path d="{"".join(parts)}" fill="none" {rendered}/>'


# ---------------------------------------------------------------------------
# Pixel vector type
# ---------------------------------------------------------------------------
PIXEL = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10101", "10011", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["01110", "10000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00001", "01110"],
    ".": ["00000", "00000", "00000", "00000", "00000", "00110", "00110"],
    "_": ["00000", "00000", "00000", "00000", "00000", "00000", "11111"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "/": ["00001", "00001", "00010", "00100", "01000", "10000", "10000"],
    " ": ["00000"] * 7,
}


def pixel_width(text: str, px: float, gap: float) -> float:
    cell = px + gap
    return (len(text) - 1) * 6 * cell + 5 * px + 4 * gap


def pixel_text(text: str, x: float, y: float, px: float = 10, gap: float = 2, fill: str = TEXT,
               opacity: float | None = None, extra: str = "") -> str:
    """Each character is a 5x7 bitmap drawn as real SVG rects."""
    cell = px + gap
    rects = []
    for i, ch in enumerate(text.upper()):
        glyph = PIXEL.get(ch, PIXEL[" "])
        ox = x + i * 6 * cell
        for row, line in enumerate(glyph):
            for col, bit in enumerate(line):
                if bit == "1":
                    rects.append(
                        f'<rect x="{n(ox + col * cell)}" y="{n(y + row * cell)}" width="{n(px)}" '
                        f'height="{n(px)}" fill="{fill}" rx="1"/>'
                    )
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<g{op} {extra}>\n' + "\n".join(rects) + "\n</g>"


def pixel_layers(text: str, center_x: float, top_y: float, px: float, gap: float,
                 fill: str = "url(#titleGrad)", shadow: str = "#5B0C22",
                 glow: str = SCARLET) -> str:
    """Extruded glow + shadow + gradient face for the pixel wordmarks."""
    w = pixel_width(text, px, gap)
    x = center_x - w / 2
    return "\n".join(
        [
            pixel_text(text, x, top_y, px, gap, fill=glow, opacity=0.55, extra='filter="url(#titleGlow)"'),
            pixel_text(text, x, top_y + px * 0.42, px, gap, fill=shadow, opacity=0.95),
            pixel_text(text, x, top_y, px, gap, fill=fill),
        ]
    )


def mono_text_width(text: str, font_size: float, letter_spacing: float = 0) -> float:
    return len(text) * font_size * 0.6 + max(0, len(text) - 1) * letter_spacing


def pill(x: float, y: float, label: str, font_size: float = 13, pad_x: float = 12,
         h: float = 30, accent: bool = False, letter_spacing: float = 1.3,
         rx: float = 8) -> tuple[str, float]:
    """Small terminal tag. Returns (svg, width)."""
    w = round(mono_text_width(label, font_size, letter_spacing) + 2 * pad_x, 1)
    fill = "#2A0A18" if accent else "#150711"
    stroke = SCARLET if accent else BORDER_SOFT
    text_fill = BLUSH if accent else "#F0CAD4"
    opacity_attr = "" if accent else ' stroke-opacity="0.85"'
    svg = (
        f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(rx)}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.1"{opacity_attr}/>'
        f'<text x="{n(x + w / 2)}" y="{n(y + h / 2 + font_size * 0.36)}" text-anchor="middle" '
        f'class="mono" font-size="{n(font_size)}" letter-spacing="{n(letter_spacing)}" '
        f'fill="{text_fill}">{esc(label)}</text>'
    )
    return svg, w


def write_svg(name: str, content: str) -> Path:
    import xml.etree.ElementTree as ET

    ET.fromstring(content)
    ASSETS.mkdir(parents=True, exist_ok=True)
    path = ASSETS / name
    path.write_text(content, encoding="utf-8", newline="\n")
    return path
