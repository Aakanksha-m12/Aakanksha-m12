#!/usr/bin/env python3
"""MANIFESTO banner (1200 x 322) and SESSION SAVED footer (1200 x 250)."""

from __future__ import annotations

from hud_common import (
    BLUSH, BODY, DIM, HOT, MUTED, ROSE, SCARLET, TEXT,
    diamond, esc, hexagon, n, pill, pixel_layers, pixel_width, tick_marks, window, write_svg,
)

# ---------------------------------------------------------------------------
# MANIFESTO — 1200 x 322
# ---------------------------------------------------------------------------
BW, BH = 1200, 322

PRINCIPLES = ["THINK IN SYSTEMS", "DESIGN WITH INTENT", "SHIP REAL THINGS"]


def banner_defs() -> str:
    return f"""
    <linearGradient id="quoteGrad" x1="300" y1="118" x2="900" y2="162" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FFF7F9"/>
      <stop offset="0.5" stop-color="#FFD6E0"/>
      <stop offset="1" stop-color="#FF8FA3"/>
    </linearGradient>
    <linearGradient id="ornL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{HOT}" stop-opacity="0"/>
      <stop offset="1" stop-color="{SCARLET}" stop-opacity="0.85"/>
    </linearGradient>
    <linearGradient id="ornR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{SCARLET}" stop-opacity="0.85"/>
      <stop offset="1" stop-color="{HOT}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="bannerGlow" cx="600" cy="150" r="420" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FF2D55" stop-opacity="0.2"/>
      <stop offset="0.6" stop-color="#8E112D" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#08030B" stop-opacity="0"/>
    </radialGradient>
"""


def banner_content() -> str:
    chips = []
    widths = [pill(0, 0, text, font_size=13, pad_x=16, h=34, accent=False, letter_spacing=1.5, rx=17)[1] for text in PRINCIPLES]
    total = sum(widths) + 16 * (len(PRINCIPLES) - 1)
    x = 600 - total / 2
    for i, text in enumerate(PRINCIPLES):
        svg, width = pill(x, 236, text, font_size=13, pad_x=16, h=34, accent=(i == 1), letter_spacing=1.5, rx=17)
        chips.append(svg)
        x += width + 16

    return f"""
    <rect x="0" y="0" width="{BW}" height="{BH}" fill="url(#bannerGlow)"/>
    <g opacity="0.85">
      <g transform="translate(600 150)">
        <g class="spin" style="animation-duration:150s">
          <circle r="270" fill="none" stroke="{SCARLET}" stroke-width="1" opacity="0.12"/>
          <circle r="236" fill="none" stroke="{HOT}" stroke-width="1" stroke-dasharray="2 12" opacity="0.18"/>
          {hexagon(0, 0, 284, fill="none", stroke=HOT, stroke_width="1", opacity="0.08")}
          {tick_marks(0, 0, 272, 282, 48, stroke=ROSE, stroke_width="1.1", opacity="0.2")}
        </g>
      </g>
    </g>
    {hexagon(106, 92, 70, fill="none", stroke=HOT, stroke_width="1", opacity="0.08")}
    {hexagon(1096, 232, 90, fill="none", stroke=ROSE, stroke_width="1", opacity="0.08")}

    <text x="600" y="86" text-anchor="middle" class="mono" font-size="13" letter-spacing="3.2" fill="{ROSE}">// THE SCARLET WAY //</text>

    <text x="600" y="158" text-anchor="middle" class="serif quote" font-style="italic" font-size="47" letter-spacing="0.4" fill="{SCARLET}" opacity="0.5" filter="url(#quoteGlow)">“Chaos in the ideas, order in the code.”</text>
    <text x="600" y="158" text-anchor="middle" class="serif" font-style="italic" font-size="47" letter-spacing="0.4" fill="url(#quoteGrad)">“Chaos in the ideas, order in the code.”</text>

    <line x1="392" y1="190" x2="582" y2="190" stroke="url(#ornL)" stroke-width="1.3"/>
    <line x1="618" y1="190" x2="808" y2="190" stroke="url(#ornR)" stroke-width="1.3"/>
    {diamond(600, 190, 6, fill=ROSE)}
    {diamond(600, 190, 3, fill=BLUSH)}
    {diamond(578, 190, 2, fill=HOT)}
    {diamond(622, 190, 2, fill=HOT)}

    <text x="600" y="222" text-anchor="middle" class="mono" font-size="13.5" letter-spacing="2.4" fill="{BODY}">DESIGN LIKE A SORCERESS  <tspan fill="{HOT}">·</tspan>  SHIP LIKE AN ENGINEER</text>

    {''.join(chips)}

    <g fill="none" stroke="{HOT}" stroke-width="1.4" opacity="0.55" stroke-linecap="round">
      <path d="M22 304v-10h10"/><path d="M1178 304v-10h-10"/>
    </g>
    <text x="44" y="301" class="mono" font-size="11" letter-spacing="1.8" fill="{DIM}">NO MAGIC REQUIRED — JUST CURIOSITY</text>
    <text x="1156" y="301" text-anchor="end" class="mono" font-size="11" letter-spacing="1.8" fill="{DIM}">SCARLET_OS // MANIFESTO</text>
"""


def banner_style() -> str:
    return """
    .quote { animation: quoteGlow 6.4s ease-in-out infinite; }
    @keyframes quoteGlow { 0%, 100% { opacity: 0.35; } 50% { opacity: 0.75; } }
"""


def build_banner() -> str:
    defs = banner_defs()
    defs += """
    <filter id="quoteGlow" x="-10%" y="-40%" width="120%" height="180%">
      <feGaussianBlur stdDeviation="7"/>
    </filter>"""
    content = banner_content()
    desc = (
        "Manifesto banner: a serif italic quote reading “Chaos in the ideas, order in the code.” "
        "over a faint turning hex halo, followed by “Design like a sorceress · Ship like an engineer” "
        "and three principles: Think in systems, Design with intent, Ship real things."
    )
    return window(
        BW, BH,
        "The Scarlet Way — manifesto",
        desc,
        "HEXES IN MOTION // MANIFESTO",
        "SCARLET_OS",
        defs, banner_style(), content,
        glow=(0.5, 0.34, 0.22),
    )


# ---------------------------------------------------------------------------
# SESSION SAVED — 1200 x 250
# ---------------------------------------------------------------------------
SW, SH = 1200, 250


def save_defs() -> str:
    return f"""
    <linearGradient id="titleGrad" x1="220" y1="70" x2="980" y2="140" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FFF7F9"/>
      <stop offset="0.4" stop-color="#FFD6E0"/>
      <stop offset="0.75" stop-color="#FF8FA3"/>
      <stop offset="1" stop-color="#FF5C77"/>
    </linearGradient>
    <filter id="titleGlow" x="-10%" y="-40%" width="120%" height="180%">
      <feGaussianBlur stdDeviation="7"/>
    </filter>
    <linearGradient id="ornL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{HOT}" stop-opacity="0"/>
      <stop offset="1" stop-color="{SCARLET}" stop-opacity="0.8"/>
    </linearGradient>
    <linearGradient id="ornR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{SCARLET}" stop-opacity="0.8"/>
      <stop offset="1" stop-color="{HOT}" stop-opacity="0"/>
    </linearGradient>
"""


def build_save() -> str:
    title = "SESSION SAVED"
    tw = pixel_width(title, 8, 2)
    top = 70
    content = f"""
    <g opacity="0.8">
      <g transform="translate(600 120)">
        <g class="spin" style="animation-duration:140s">
          <circle r="118" fill="none" stroke="{SCARLET}" stroke-width="1" opacity="0.14"/>
          <circle r="104" fill="none" stroke="{HOT}" stroke-width="1" stroke-dasharray="2 10" opacity="0.2"/>
        </g>
      </g>
    </g>

    {pixel_layers(title, 600, top, px=8, gap=2)}

    {diamond(204, 102, 6, fill=ROSE)}
    {diamond(186, 102, 3.2, fill=HOT, opacity="0.85")}
    {diamond(996, 102, 6, fill=ROSE)}
    {diamond(1014, 102, 3.2, fill=HOT, opacity="0.85")}

    <line x1="420" y1="158" x2="566" y2="158" stroke="url(#ornL)" stroke-width="1.3"/>
    <line x1="634" y1="158" x2="780" y2="158" stroke="url(#ornR)" stroke-width="1.3"/>
    {diamond(600, 158, 4.6, fill=BLUSH)}
    {diamond(600, 158, 2.2, fill=SCARLET)}

    <text x="600" y="196" text-anchor="middle" class="mono" font-size="17" letter-spacing="3.4" fill="{BLUSH}">UNTIL NEXT COMMIT<tspan class="blink" dx="2" fill="{SCARLET}">_</tspan></text>

    <text x="600" y="228" text-anchor="middle" class="mono" font-size="11.4" letter-spacing="2.4" fill="{DIM}">AAKANKSHA // SCARLET_OS // KEEP BUILDING</text>

    <g fill="none" stroke="{HOT}" stroke-width="1.4" opacity="0.5" stroke-linecap="round">
      <path d="M22 232v-10h10"/><path d="M1178 232v-10h-10"/>
    </g>
"""
    desc = (
        "Session saved footer: SESSION SAVED in pixel letters over a faint turning ring, "
        "with “Until next commit” and a blinking cursor, signed Aakanksha // Scarlet_OS // Keep building."
    )
    return window(
        SW, SH,
        "Session saved — until next commit",
        desc,
        "SESSION_SAVED.LOG",
        "EOF",
        save_defs(), "", content,
        glow=(0.5, 0.3, 0.22),
    )


if __name__ == "__main__":
    print(write_svg("banner.svg", build_banner()))
    print(write_svg("save-point.svg", build_save()))
