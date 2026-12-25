#!/usr/bin/env python3
"""Profile card + whoami window for the Scarlet OS dashboard."""

from __future__ import annotations

from hud_common import (
    BLUSH, BODY, BORDER_DIM, BORDER_SOFT, DIM, HOT, MUTED, ROSE, SCARLET, TEXT,
    diamond, esc, hexagon, pill, window, write_svg,
)

W, H = 800, 440


# ---------------------------------------------------------------------------
# PROFILE.SYS — 800 x 440
# ---------------------------------------------------------------------------
def profile_defs() -> str:
    return f"""
    <linearGradient id="nameGrad" x1="48" y1="0" x2="390" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FFF6F8"/>
      <stop offset="0.55" stop-color="#FFD6E0"/>
      <stop offset="1" stop-color="#FF9FB2"/>
    </linearGradient>
    <linearGradient id="crestGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFF2F5"/>
      <stop offset="0.45" stop-color="#FFC2CE"/>
      <stop offset="1" stop-color="#FF5C77"/>
    </linearGradient>
    <filter id="nameGlow" x="-10%" y="-30%" width="120%" height="170%">
      <feGaussianBlur stdDeviation="5"/>
    </filter>
"""


def profile_content() -> str:
    rows = [
        ("ROLE", "CS Student", 236, False),
        ("FOCUS", "Web interfaces + reliable backends", 274, False),
        ("STACK", "Java · Spring Boot · React", 312, False),
        ("STATUS", "BUILDING & LEARNING", 350, True),
    ]
    row_svg = []
    for label, value, y, live in rows:
        row_svg.append(
            f'<text x="48" y="{y}" class="mono" font-size="13.2" letter-spacing="1.7" fill="{MUTED}">{esc(label)}</text>'
        )
        if live:
            row_svg.append(f'<circle class="pulse" cx="154" cy="{y - 6}" r="4" fill="{ROSE}"/>')
            row_svg.append(
                f'<text x="170" y="{y}" class="mono" font-size="20.5" letter-spacing="1.1" fill="{BLUSH}">{esc(value)}</text>'
            )
        else:
            row_svg.append(
                f'<text x="150" y="{y}" class="mono" font-size="20.5" letter-spacing="1.0" fill="{TEXT}">{esc(value)}</text>'
            )

    metrics = [
        (48, "04", "FEATURED BUILDS"),
        (409, "12", "TOOLS IN THE STACK"),
    ]
    metric_svg = []
    for x, number, label in metrics:
        metric_svg.append(
            f'<rect x="{x}" y="374" width="343" height="46" rx="10" fill="#12060E" fill-opacity="0.92" stroke="{BORDER_DIM}" stroke-width="1.1"/>'
            f'<text x="{x + 16}" y="406" class="mono" font-size="25" font-weight="700" fill="{ROSE}">{number}</text>'
            f'<text x="{x + 64}" y="404" class="mono" font-size="13" letter-spacing="1.5" fill="{BODY}">{esc(label)}</text>'
            f'{diamond(x + 325, 397, 3.2, fill=HOT, opacity="0.75")}'
        )

    return f"""
    <!-- faint hex watermark -->
    {hexagon(702, 110, 92, fill="none", stroke=HOT, stroke_width="1", opacity="0.07")}
    {hexagon(702, 110, 70, fill="none", stroke=ROSE, stroke_width="1", opacity="0.06")}

    <text x="48" y="86" class="mono" font-size="13.5" letter-spacing="2.2" fill="{ROSE}">[ SYSTEM PROFILE ]</text>

    <!-- crest badge -->
    <g transform="translate(702 102)">
      <g class="spin">
        <circle r="43" fill="none" stroke="{SCARLET}" stroke-width="1" stroke-dasharray="2 7" opacity="0.62"/>
        {diamond(0, -43, 3.2, fill=ROSE, opacity="0.9")}
        {diamond(43, 0, 3.2, fill=HOT, opacity="0.9")}
        {diamond(0, 43, 3.2, fill=ROSE, opacity="0.9")}
        {diamond(-43, 0, 3.2, fill=HOT, opacity="0.9")}
      </g>
      {hexagon(0, 0, 36.5, fill="#12060E", stroke="#63112B", stroke_width="1.4")}
      {hexagon(0, 0, 27.5, fill="none", stroke=HOT, stroke_width="1", opacity="0.48")}
      <g transform="translate(0 -3) scale(0.6)">
        <path d="M-34 18 L-42 -16 L-18 0 L0 -30 L18 0 L42 -16 L34 18 Z" fill="url(#crestGrad)"/>
        <rect x="-36" y="20" width="72" height="11" rx="3.5" fill="#FFB3C1"/>
        <circle cx="-26" cy="-6" r="3.2" fill="#FFF4F6"/>
        <circle cx="0" cy="-16" r="3.6" fill="#FFF4F6"/>
        <circle cx="26" cy="-6" r="3.2" fill="#FFF4F6"/>
      </g>
    </g>

    <!-- name + role -->
    <text x="48" y="147" class="mono" font-size="54" font-weight="700" letter-spacing="4.5" fill="{SCARLET}" opacity="0.55" filter="url(#nameGlow)">AAKANKSHA</text>
    <text x="48" y="147" class="mono" font-size="54" font-weight="700" letter-spacing="4.5" fill="url(#nameGrad)">AAKANKSHA</text>
    <text x="48" y="180" class="mono" font-size="20.5" font-weight="700" letter-spacing="2.2" fill="{HOT}">CS STUDENT  ·  WEB DEVELOPER</text>

    <line x1="48" y1="202" x2="752" y2="202" stroke="#2F0B18" stroke-width="1"/>
    <line x1="48" y1="202" x2="128" y2="202" stroke="{HOT}" stroke-width="1.4" opacity="0.75"/>

    {''.join(row_svg)}
    {''.join(metric_svg)}
"""


def build_profile() -> str:
    desc = (
        "System profile window for Aakanksha. Role: CS student. Focus: web interfaces and reliable "
        "backends. Stack: Java, Spring Boot and React. Status: building and learning. "
        "04 featured builds and 12 tools in the stack."
    )
    return window(
        W, H,
        "System profile — Aakanksha, CS student and web developer",
        desc,
        "PROFILE.SYS",
        "ONLINE",
        profile_defs(), "", profile_content(),
        glow=(0.86, 0.12, 0.24),
    )


# ---------------------------------------------------------------------------
# WHOAMI.LOG — 800 x 440
# ---------------------------------------------------------------------------
def whoami_defs() -> str:
    return ""


def whoami_content() -> str:
    tags = ["REACT", "VITE", "JAVA", "SPRING BOOT", "MYSQL", "PYTHON"]
    x = 48.0
    tag_svg = []
    for index, tag in enumerate(tags):
        s, w = pill(x, 340, tag, font_size=13, pad_x=12, h=32, accent=(index == 0), letter_spacing=1.3, rx=8)
        tag_svg.append(s)
        x += w + 9

    return f"""
    {hexagon(708, 190, 96, fill="none", stroke=HOT, stroke_width="1", opacity="0.055")}
    {hexagon(708, 190, 68, fill="none", stroke=ROSE, stroke_width="1", opacity="0.05")}

    <text x="48" y="88" class="mono" font-size="17.5" fill="{ROSE}"><tspan fill="{HOT}" font-weight="700">$</tspan> whoami</text>

    <!-- main statement -->
    <rect x="30" y="112" width="3" height="70" rx="1.5" fill="{SCARLET}" opacity="0.8"/>
    <text x="50" y="141" class="serif" font-size="28.5" fill="#FBF0F2">I'm <tspan fill="#FFB3C1">Aakanksha</tspan> — a CS student who turns</text>
    <text x="50" y="179" class="serif" font-size="28.5" fill="#FBF0F2">messy ideas into structured, working software.</text>

    <text x="48" y="228" class="sans" font-size="20" fill="{BODY}">I build thoughtful web interfaces with React, Vite and CSS —</text>
    <text x="48" y="258" class="sans" font-size="20" fill="{BODY}">and dependable backends with Java, Spring Boot and MySQL,</text>
    <text x="48" y="288" class="sans" font-size="20" fill="{BODY}">plus a little Python when a project calls for it.</text>

    <line x1="48" y1="322" x2="752" y2="322" stroke="#2F0B18" stroke-width="1"/>
    <line x1="48" y1="322" x2="120" y2="322" stroke="{HOT}" stroke-width="1.4" opacity="0.7"/>

    {''.join(tag_svg)}

    <text x="48" y="410" class="mono" font-size="15" letter-spacing="0.8" fill="{DIM}"><tspan fill="{HOT}" font-weight="700">&gt;</tspan> always building.<tspan class="blink" dx="3" fill="{SCARLET}">▌</tspan></text>
"""


def build_whoami() -> str:
    desc = (
        "Whoami log. Aakanksha is a CS student who turns messy ideas into structured, working software, "
        "building thoughtful web interfaces with React, Vite and CSS and dependable backends with Java, "
        "Spring Boot and MySQL, plus a little Python when a project calls for it."
    )
    return window(
        W, H,
        "Whoami — about Aakanksha",
        desc,
        "WHOAMI.LOG",
        "ORIGIN",
        whoami_defs(), "", whoami_content(),
        glow=(0.12, 0.86, 0.16),
    )


if __name__ == "__main__":
    print(write_svg("profile-card.svg", build_profile()))
    print(write_svg("whoami.svg", build_whoami()))
