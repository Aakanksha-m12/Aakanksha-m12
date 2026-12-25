#!/usr/bin/env python3
"""TECH STACK // TOOLKIT panel (1200 x 452)."""

from __future__ import annotations

from hud_common import (
    BLUSH, BODY, BORDER_DIM, BORDER_SOFT, DIM, HOT, ROSE, SCARLET, TEXT,
    base_style, esc, hexagon, n, pixel_text, pixel_width, window, write_svg,
)

W, H = 1200, 452

TOOLS = [
    ("JV", "JAVA", "LANGUAGE · BACKEND"),
    ("JS", "JAVASCRIPT", "LANGUAGE · WEB"),
    ("TS", "TYPESCRIPT", "LANGUAGE · TYPES"),
    ("PY", "PYTHON", "LANGUAGE · SCRIPTING"),
    ("RE", "REACT", "FRONTEND · UI"),
    ("VI", "VITE", "FRONTEND · BUILD"),
    ("H5", "HTML5", "FRONTEND · MARKUP"),
    ("C3", "CSS3", "FRONTEND · STYLE"),
    ("SB", "SPRING BOOT", "BACKEND · APIS"),
    ("SQ", "MYSQL", "DATA · STORAGE"),
    ("GI", "GIT", "TOOLING · VERSIONING"),
    ("GH", "GITHUB", "TOOLING · SHIPPING"),
]


def extra_defs() -> str:
    return f"""
    <linearGradient id="iconGrad" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0" stop-color="#FFF7F9"/>
      <stop offset="0.45" stop-color="#FFD6E0"/>
      <stop offset="1" stop-color="#FF8FA3"/>
    </linearGradient>
    <linearGradient id="cardGrad" x1="0" y1="0" x2="0.25" y2="1">
      <stop offset="0" stop-color="#170913"/>
      <stop offset="1" stop-color="#0C040A"/>
    </linearGradient>
    <linearGradient id="badgeGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#240A16"/>
      <stop offset="1" stop-color="#14060E"/>
    </linearGradient>
"""


def style() -> str:
    return ""


def content() -> str:
    cards: list[str] = []
    for index, (monogram, name, category) in enumerate(TOOLS):
        col, row = index % 4, index // 4
        x = 48 + col * 280
        y = 104 + row * 110
        cw, ch = 264, 96
        tw = pixel_width(monogram, 3, 1)
        icon_x = x + 16 + (58 - tw) / 2
        icon_y = y + 19 + (58 - 27) / 2
        cards.append(
            f"""
    <g>
      <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="13" fill="url(#cardGrad)" stroke="{BORDER_DIM}" stroke-width="1.2"/>
      <rect x="{x + 16}" y="{y + 19}" width="58" height="58" rx="14" fill="url(#badgeGrad)" stroke="#5E1028" stroke-width="1.2"/>
      <path d="M{x + 22} {y + 20} H{x + 68}" stroke="{HOT}" stroke-width="1" opacity="0.35"/>
      {pixel_text(monogram, icon_x, icon_y, px=3, gap=1, fill="url(#iconGrad)")}
      <text x="{x + cw - 16}" y="{y + 28}" text-anchor="end" class="mono" font-size="11" letter-spacing="1.4" fill="{DIM}">{index + 1:02d}</text>
      <text x="{x + 90}" y="{y + 48}" class="mono" font-size="20" font-weight="700" letter-spacing="1.2" fill="{TEXT}">{esc(name)}</text>
      <text x="{x + 90}" y="{y + 72}" class="mono" font-size="11.6" letter-spacing="1.5" fill="{HOT}">{esc(category)}</text>
      <circle cx="{x + cw - 20}" cy="{y + ch - 20}" r="2.2" fill="{ROSE}" opacity="0.55"/>
    </g>"""
        )

    return f"""
    {hexagon(1120, 60, 120, fill="none", stroke=HOT, stroke_width="1", opacity="0.05")}
    {hexagon(80, 430, 100, fill="none", stroke=ROSE, stroke_width="1", opacity="0.05")}

    <text x="48" y="86" class="mono" font-size="13.5" letter-spacing="2.2" fill="{ROSE}">[ TECH STACK // TOOLKIT ]</text>
    <text x="1152" y="86" text-anchor="end" class="mono" font-size="11.6" letter-spacing="1.7" fill="{DIM}">LANGUAGES · FRONTEND · BACKEND · DATA · TOOLS</text>
    <line x1="48" y1="96" x2="1152" y2="96" stroke="#2F0B18" stroke-width="1"/>
    <line x1="48" y1="96" x2="128" y2="96" stroke="{HOT}" stroke-width="1.4" opacity="0.75"/>
    {''.join(cards)}
"""


def build() -> str:
    names = ", ".join(name.title() for _, name, _ in TOOLS)
    desc = f"Tech stack toolkit listing twelve tools as HUD cards: {names}."
    return window(
        W, H,
        "Tech stack — twelve tools in the Scarlet OS toolkit",
        desc,
        "TECH STACK // TOOLKIT",
        "12 TOOLS",
        extra_defs(), style(), content(),
        glow=(0.86, 0.08, 0.2),
    )


if __name__ == "__main__":
    print(write_svg("tech-stack.svg", build()))
