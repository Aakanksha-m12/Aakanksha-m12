#!/usr/bin/env python3
"""Animated scarlet hex core panel (420 x 440)."""

from __future__ import annotations

import math

from hud_common import (
    BLUSH, HOT, MUTED, ROSE, SCARLET, diamond, hexagon, tick_marks, window, write_svg,
)

W, H = 420, 440
CX, CY = 210, 206


def extra_defs() -> str:
    return f"""
    <radialGradient id="orbHalo" cx="{CX}" cy="{CY}" r="188" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FF2D55" stop-opacity="0.34"/>
      <stop offset="0.42" stop-color="#B81139" stop-opacity="0.16"/>
      <stop offset="0.78" stop-color="#4A0D1E" stop-opacity="0.05"/>
      <stop offset="1" stop-color="#08030B" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="coreGlow" cx="0.5" cy="0.48" r="0.55">
      <stop offset="0" stop-color="#FFE8ED" stop-opacity="0.42"/>
      <stop offset="0.38" stop-color="#FF5C77" stop-opacity="0.3"/>
      <stop offset="0.75" stop-color="#D7143A" stop-opacity="0.1"/>
      <stop offset="1" stop-color="#D7143A" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="crystalGrad" x1="0.1" y1="0" x2="0.9" y2="1">
      <stop offset="0" stop-color="#FFF7F9"/>
      <stop offset="0.3" stop-color="#FFD6E0"/>
      <stop offset="0.62" stop-color="#FF5C77"/>
      <stop offset="1" stop-color="#7C0D24"/>
    </linearGradient>
    <linearGradient id="ringFade" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FF8FA3"/>
      <stop offset="0.5" stop-color="#FF2D55"/>
      <stop offset="1" stop-color="#8E112D"/>
    </linearGradient>
    <filter id="crownShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feDropShadow dx="0" dy="0" stdDeviation="5" flood-color="#FF2D55" flood-opacity="0.8"/>
    </filter>
"""


def extra_style() -> str:
    return """
    .ringA { animation: hudSpin 58s linear infinite; }
    .ringB { animation: hudSpin 40s linear infinite reverse; }
    .core { animation: coreBreathe 4.4s ease-in-out infinite; }
    .twinkle { animation: twinkle 3.6s ease-in-out infinite; }
    .orbitA { animation: orbSpinA 9s linear infinite; }
    .orbitB { animation: orbSpinB 12s linear infinite; }
    @keyframes orbSpinA { from { transform: rotate(-24deg); } to { transform: rotate(336deg); } }
    @keyframes orbSpinB { from { transform: rotate(24deg); } to { transform: rotate(-336deg); } }
    @keyframes coreBreathe {
      0%, 100% { transform: scale(0.975); opacity: 0.86; }
      50% { transform: scale(1.035); opacity: 1; }
    }
    @keyframes twinkle {
      0%, 100% { opacity: 0.25; }
      50% { opacity: 0.95; }
    }
"""


def dots(radius: float, count: int, dot_r: float, fill: str, offset: float = 0,
         extra: str = "") -> str:
    out = []
    for i in range(count):
        a = math.radians(offset + i * 360 / count)
        out.append(
            f'<circle cx="{CX + radius * math.cos(a):.2f}" cy="{CY + radius * math.sin(a):.2f}" '
            f'r="{dot_r}" fill="{fill}" {extra}/>'
        )
    return "".join(out)


def content() -> str:
    twinkles = []
    for i, (cx, cy, r, delay) in enumerate(
        [(72, 118, 1.8, -0.2), (348, 132, 1.5, -1.3), (60, 286, 2.0, -2.1), (356, 276, 1.7, -0.8),
         (158, 84, 1.6, -1.8), (292, 66, 1.4, -2.6), (112, 334, 1.5, -1.1), (326, 350, 1.8, -0.5)]
    ):
        twinkles.append(
            f'<circle class="twinkle" style="animation-delay:{delay}s" cx="{cx}" cy="{cy}" r="{r}" fill="{BLUSH}"/>'
        )

    outer_ticks = tick_marks(CX, CY, 129, 137, 48, stroke=ROSE, stroke_width="1.1", opacity="0.42")
    outer_diamonds = []
    for i in range(6):
        a = math.radians(i * 60)
        x, y = CX + 128 * math.cos(a), CY + 128 * math.sin(a)
        outer_diamonds.append(diamond(x, y, 4.2, fill=BLUSH, stroke=SCARLET, stroke_width="0.8"))

    return f"""
    <!-- halo -->
    <circle cx="{CX}" cy="{CY}" r="188" fill="url(#orbHalo)"/>

    <!-- outer orbit -->
    <g class="ringA">
      <circle cx="{CX}" cy="{CY}" r="128" fill="none" stroke="{SCARLET}" stroke-width="1.5" opacity="0.85"/>
      <circle cx="{CX}" cy="{CY}" r="121" fill="none" stroke="{HOT}" stroke-width="1" stroke-dasharray="2 9" opacity="0.55"/>
      {hexagon(CX, CY, 123, fill="none", stroke=HOT, stroke_width="1", opacity="0.24")}
      {outer_ticks}
      {''.join(outer_diamonds)}
    </g>

    <!-- inner orbit, counter-clockwise -->
    <g class="ringB">
      <circle cx="{CX}" cy="{CY}" r="101" fill="none" stroke="{HOT}" stroke-width="1.2" opacity="0.55"/>
      <circle cx="{CX}" cy="{CY}" r="94" fill="none" stroke="{ROSE}" stroke-width="1" stroke-dasharray="13 8" opacity="0.42"/>
      {hexagon(CX, CY, 88, rot=0, fill="none", stroke=ROSE, stroke_width="1", opacity="0.34")}
      {dots(101, 3, 3.2, BLUSH, offset=30)}
      {dots(101, 3, 2.2, HOT, offset=90)}
    </g>

    <!-- fixed cardinal accents -->
    {diamond(CX, CY - 146, 3, fill=HOT, opacity="0.8")}
    {diamond(CX, CY + 146, 3, fill=HOT, opacity="0.8")}
    {diamond(CX - 146, CY, 3, fill=ROSE, opacity="0.7")}
    {diamond(CX + 146, CY, 3, fill=ROSE, opacity="0.7")}

    <!-- glowing crystal core -->
    <g transform="translate({CX} 204)">
      <g class="core">
        <circle r="78" fill="url(#coreGlow)"/>
        {hexagon(0, 0, 63, fill="#15060E", fill_opacity="0.9", stroke=ROSE, stroke_width="1.4")}
        {hexagon(0, 0, 54, fill="none", stroke=HOT, stroke_width="1", stroke_dasharray="3 5", opacity="0.55")}
        <circle r="46" fill="#0B0308" opacity="0.8"/>

        <!-- gyroscope orbit rings -->
        <g class="orbitA">
          <ellipse rx="47" ry="16" fill="none" stroke="{ROSE}" stroke-width="1.1" opacity="0.62"/>
          <circle cx="47" cy="0" r="2.7" fill="{BLUSH}"/>
        </g>
        <g class="orbitB">
          <ellipse rx="47" ry="16" fill="none" stroke="{HOT}" stroke-width="1" opacity="0.45"/>
          <circle cx="-47" cy="0" r="2.2" fill="{ROSE}"/>
        </g>

        <!-- faceted hex crystal -->
        <g filter="url(#crownShadow)">
          <polygon points="0,-42 22,-9 15,28 0,40 -15,28 -22,-9" fill="url(#crystalGrad)" stroke="{BLUSH}" stroke-width="1.2" stroke-linejoin="round"/>
        </g>
        <polygon points="0,-42 -22,-9 0,2" fill="#FFE3EA" opacity="0.72"/>
        <polygon points="0,-42 22,-9 0,2" fill="#FFF4F6" opacity="0.45"/>
        <polygon points="0,2 -22,-9 -15,28 0,40" fill="{ROSE}" opacity="0.5"/>
        <polygon points="0,2 22,-9 15,28 0,40" fill="#A50F31" opacity="0.72"/>
        <polyline points="-22,-9 0,2 22,-9" fill="none" stroke="#FFF7F9" stroke-width="1" opacity="0.9"/>
        <line x1="0" y1="2" x2="0" y2="40" stroke="#FFF7F9" stroke-width="1" opacity="0.75"/>
        <line x1="0" y1="-42" x2="0" y2="2" stroke="#FFF7F9" stroke-width="0.9" opacity="0.8"/>
        {diamond(0, -13, 5.6, fill="#FFFFFF", opacity="0.96")}
        {diamond(0, -13, 2.5, fill=SCARLET, opacity="0.78")}
        <circle cx="0" cy="20" r="1.8" fill="#FFF4F6" opacity="0.9"/>
      </g>
    </g>

    {''.join(twinkles)}

    <!-- caption -->
    <line x1="122" y1="369" x2="168" y2="369" stroke="{HOT}" stroke-width="1" opacity="0.45"/>
    <line x1="252" y1="369" x2="298" y2="369" stroke="{HOT}" stroke-width="1" opacity="0.45"/>
    {diamond(210, 369, 3.2, fill=ROSE)}
    <text x="210" y="397" text-anchor="middle" class="mono" font-size="19" font-weight="700" letter-spacing="2.8" fill="{BLUSH}">CHAOS, COMPILED.</text>
    <text x="210" y="420" text-anchor="middle" class="mono" font-size="12.8" letter-spacing="1.9" fill="{MUTED}">RAW MAGIC  →  CLEAN CODE</text>
"""


def build() -> str:
    desc = (
        "Animated scarlet hex core: a faceted rose-crimson crystal sits inside a dark hexagon with a "
        "pulsing glow, circled by two tilting gyroscope rings and slowly turning rune rings, diamonds "
        "and ticks. Caption: Chaos, compiled. Raw magic to clean code."
    )
    return window(
        W, H,
        "Chaos, compiled — animated scarlet hex core",
        desc,
        "HEX_CORE.EXE",
        "LIVE",
        extra_defs(), extra_style(), content(),
        glow=(0.5, 0.28, 0.25),
    )


if __name__ == "__main__":
    print(write_svg("chaos-orb.svg", build()))
