#!/usr/bin/env python3
"""Header asset for the Scarlet OS profile dashboard."""

from __future__ import annotations

from hud_common import (
    BLUSH, BODY, DIM, HOT, MONO, ROSE, SCARLET, BLUSH, TEXT,
    diamond, esc, hexagon, pixel_layers, pixel_width, tick_marks, window, write_svg,
)

W, H = 1200, 268


def defs() -> str:
    return f"""
    <linearGradient id="titleGrad" x1="0" y1="66" x2="0" y2="150" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FFF6F8"/>
      <stop offset="0.45" stop-color="#FFD6E0"/>
      <stop offset="1" stop-color="#FF8FA3"/>
    </linearGradient>
    <filter id="titleGlow" x="-10%" y="-30%" width="120%" height="170%">
      <feGaussianBlur stdDeviation="7"/>
    </filter>
    <linearGradient id="ornL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{HOT}" stop-opacity="0"/>
      <stop offset="1" stop-color="{SCARLET}" stop-opacity="0.9"/>
    </linearGradient>
    <linearGradient id="ornR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{SCARLET}" stop-opacity="0.9"/>
      <stop offset="1" stop-color="{HOT}" stop-opacity="0"/>
    </linearGradient>
"""


def style() -> str:
    return """
    .type { opacity: 0; animation: typeCycle 12s linear infinite; }
    .t2 { animation-delay: 4s; }
    .t3 { animation-delay: 8s; }
    @keyframes typeCycle {
      0% { clip-path: inset(-12px 100% -12px 0); opacity: 1; }
      3% { opacity: 1; }
      21% { clip-path: inset(-12px 0% -12px 0); }
      30% { clip-path: inset(-12px 0% -12px 0); opacity: 1; }
      33% { clip-path: inset(-12px 0% -12px 0); opacity: 0; }
      33.5%, 100% { clip-path: inset(-12px 100% -12px 0); opacity: 0; }
    }
    @media (prefers-reduced-motion: reduce) {
      .type { animation: none; opacity: 0; clip-path: none; }
      .t1 { opacity: 1; }
    }
"""


def content() -> str:
    title_w = pixel_width("AAKANKSHA.EXE", 10, 2)
    lines = [
        ("t1", "INITIALIZING SCARLET SYSTEM..."),
        ("t2", "CS STUDENT  •  WEB DEVELOPER  •  BUILDER"),
        ("t3", "CONNECTING TO GITHUB  →"),
    ]
    typed = []
    for cls, text in lines:
        typed.append(
            f'<g class="type {cls}"><text x="600" y="222" text-anchor="middle" class="mono" '
            f'font-size="21" letter-spacing="1.8" fill="#FFC2CE">{esc(text)}'
            f'<tspan class="blink" dx="8" fill="{SCARLET}">▌</tspan></text></g>'
        )

    return f"""
    <g opacity="0.78">
      <g transform="translate(600 118)">
        <g class="spin" opacity="0.9">
          <circle r="262" fill="none" stroke="{SCARLET}" stroke-width="1" opacity="0.13"/>
          <circle r="236" fill="none" stroke="{HOT}" stroke-width="1" stroke-dasharray="2 12" opacity="0.22"/>
          {hexagon(0, 0, 250, fill="none", stroke=HOT, stroke_width="1", opacity="0.10", transform="rotate(30)")}
          {tick_marks(0, 0, 258, 268, 36, stroke=ROSE, stroke_width="1.1", opacity="0.22")}
        </g>
      </g>
    </g>

    <!-- pixel wordmark: AAKANKSHA.EXE -->
    <g>
      {pixel_layers("AAKANKSHA.EXE", 600, 66, px=10, gap=2)}
    </g>

    <!-- ornament -->
    <line x1="266" y1="172" x2="576" y2="172" stroke="url(#ornL)" stroke-width="1.4"/>
    <line x1="624" y1="172" x2="934" y2="172" stroke="url(#ornR)" stroke-width="1.4"/>
    {diamond(600, 172, 6, fill=ROSE, filter="url(#titleGlow)")}
    {diamond(600, 172, 4.2, fill=BLUSH)}
    {diamond(580, 172, 2.2, fill=HOT)}
    {diamond(620, 172, 2.2, fill=HOT)}

    <!-- rotating terminal sublines -->
    {''.join(typed)}

    <!-- bottom edge markers -->
    <path d="M22 244v-10h10 M1178 244v-10h-10" fill="none" stroke="{HOT}" stroke-width="1.4" opacity="0.55" stroke-linecap="round"/>
    <text x="48" y="253" class="mono" font-size="11.5" letter-spacing="1.9" fill="{DIM}">SCARLET_OS // BUILD 01</text>
    <text x="1152" y="253" text-anchor="end" class="mono" font-size="11.5" letter-spacing="1.9" fill="{DIM}">PROFILE DASHBOARD // EST. 2026</text>
"""


def build() -> str:
    desc = (
        "Scarlet OS dashboard header. AAKANKSHA.EXE in chunky pixel letters over a glowing "
        "crimson halo, with a rotating terminal line cycling through: "
        "Initializing Scarlet System; CS student, web developer, builder; Connecting to GitHub."
    )
    svg = window(
        W, H,
        "AAKANKSHA.EXE — Scarlet OS profile dashboard",
        desc,
        "SCARLET_OS // WELCOME",
        "ONLINE",
        defs(), style(), content(),
        glow=(0.5, 0.18, 0.26),
    )
    return svg


if __name__ == "__main__":
    print(write_svg("header.svg", build()))
