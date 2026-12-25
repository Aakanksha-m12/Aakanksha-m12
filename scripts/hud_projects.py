#!/usr/bin/env python3
"""PROJECTS // BUILD LOG panel (1200 x 566) plus the four repo link buttons."""

from __future__ import annotations

from hud_common import (
    BLUSH, BODY, BORDER_DIM, DIM, HOT, ROSE, SCARLET, TEXT,
    base_style, esc, hexagon, n, pill, svg_doc, window, write_svg,
)

W, H = 1200, 566

PROJECTS = [
    {
        "slug": "n-logistics",
        "kicker": "01 // JAVA · LOGISTICS PLATFORM",
        "name": "N-LOGISTICS",
        "lines": (
            "Logistics management with role-based access control,",
            "single sign-on, container allocation, pricing & audit logs.",
        ),
        "tags": ("JAVA", "RBAC", "SSO", "AUDIT LOGS"),
    },
    {
        "slug": "smart-roster",
        "kicker": "02 // JAVA · SPRING BOOT · REACT",
        "name": "SMART-ROSTER",
        "lines": (
            "Honest, explainable monthly rostering for",
            "multi-brand support teams.",
        ),
        "tags": ("JAVA", "SPRING BOOT", "REACT"),
    },
    {
        "slug": "spliteasy",
        "kicker": "03 // JAVASCRIPT · REACT · VITE",
        "name": "SPLITEASY-AAKANKSHA",
        "lines": (
            "Split shared expenses without the awkward maths.",
            "Browser storage for now.",
        ),
        "tags": ("JAVASCRIPT", "REACT", "VITE", "BROWSER STORAGE"),
    },
    {
        "slug": "creatorpulse",
        "kicker": "04 // JAVASCRIPT · SPRING BOOT · MYSQL",
        "name": "CREATORPULSE",
        "lines": (
            "Content management platform with OpenCV thumbnail",
            "analysis, built with React, Spring Boot and MySQL.",
        ),
        "tags": ("JAVASCRIPT", "REACT", "SPRING BOOT", "MYSQL", "OPENCV"),
    },
]


def extra_defs() -> str:
    return f"""
    <linearGradient id="cardGrad" x1="0" y1="0" x2="0.3" y2="1">
      <stop offset="0" stop-color="#180A14"/>
      <stop offset="1" stop-color="#0C040A"/>
    </linearGradient>
    <linearGradient id="cardEdge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{SCARLET}" stop-opacity="0.85"/>
      <stop offset="1" stop-color="{SCARLET}" stop-opacity="0"/>
    </linearGradient>
"""


def arrow_vec(x: float, y: float, size: float = 6.5, stroke: str = ROSE, width: float = 1.7) -> str:
    """Small north-east arrow drawn with strokes so it renders everywhere."""
    return (
        f'<path d="M{n(x - size)} {n(y + size)} L{n(x + size)} {n(y - size)} '
        f'M{n(x - size + 0.5)} {n(y - size)} H{n(x + size)} V{n(y + size - 0.5)}" '
        f'fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def card_svg(project: dict, x: float, y: float) -> str:
    cw, ch = 540, 204
    tags: list[str] = []
    tx = x + 24.0
    for i, tag in enumerate(project["tags"]):
        svg, width = pill(tx, y + 154, tag, font_size=12, pad_x=11, h=30, accent=(i == 0), letter_spacing=1.2, rx=8)
        tags.append(svg)
        tx += width + 8
    return f"""
    <g>
      <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="url(#cardGrad)" stroke="#4A0E24" stroke-width="1.2"/>
      <rect x="{x + 24}" y="{y + 1}" width="120" height="2" rx="1" fill="url(#cardEdge)" opacity="0.9"/>
      {hexagon(x + 474, y + 118, 74, fill="none", stroke=HOT, stroke_width="1", opacity="0.055")}

      <text x="{x + 24}" y="{y + 35}" class="mono" font-size="12.2" letter-spacing="1.9" fill="{HOT}">{esc(project["kicker"])}</text>
      <circle cx="{x + 506}" cy="{y + 32}" r="15" fill="#1D0710" stroke="{SCARLET}" stroke-width="1.1" stroke-opacity="0.75"/>
      {arrow_vec(x + 506, y + 32, 5.2)}

      <text x="{x + 24}" y="{y + 73}" class="mono" font-size="25" font-weight="700" letter-spacing="1.5" fill="{BLUSH}">{esc(project["name"])}</text>

      <text x="{x + 24}" y="{y + 108}" class="sans" font-size="16" fill="{BODY}">{esc(project["lines"][0])}</text>
      <text x="{x + 24}" y="{y + 134}" class="sans" font-size="16" fill="{BODY}">{esc(project["lines"][1])}</text>

      {''.join(tags)}
    </g>"""


def build() -> str:
    cards = []
    for i, project in enumerate(PROJECTS):
        col, row = i % 2, i // 2
        cards.append(card_svg(project, 48 + col * 564, 114 + row * 220))

    content = f"""
    {hexagon(1140, 70, 120, fill="none", stroke=HOT, stroke_width="1", opacity="0.05")}
    <text x="48" y="86" class="mono" font-size="13.5" letter-spacing="2.2" fill="{ROSE}">[ PROJECTS // BUILD LOG ]</text>
    <text x="1152" y="86" text-anchor="end" class="mono" font-size="11.6" letter-spacing="1.7" fill="{DIM}">SELECTED BUILDS · REAL CODE · OPEN TO EXPLORE</text>
    <line x1="48" y1="96" x2="1152" y2="96" stroke="#2F0B18" stroke-width="1"/>
    <line x1="48" y1="96" x2="128" y2="96" stroke="{HOT}" stroke-width="1.4" opacity="0.75"/>
    {''.join(cards)}
    """
    desc = (
        "Build log with four featured projects: N-logistics, a Java logistics platform with RBAC, "
        "SSO and audit logging; smart-roster, honest explainable monthly rostering with Java, Spring "
        "Boot and React; spliteasy-Aakanksha, a React and Vite expense splitter using browser storage; "
        "and CreatorPulse, a content platform with OpenCV thumbnail analysis on React, Spring Boot and MySQL."
    )
    return window(
        W, H,
        "Projects — build log of four featured projects",
        desc,
        "PROJECTS // BUILD LOG",
        "04 SHIPPED",
        extra_defs(), "", content,
        glow=(0.16, 0.06, 0.2),
    )


# ---------------------------------------------------------------------------
# Repo buttons
# ---------------------------------------------------------------------------
BTN_W, BTN_H = 540, 62


def button_svg(index: int, label: str) -> str:
    btn_defs = f"""
    <linearGradient id="btnBg" x1="0" y1="0" x2="0.2" y2="1">
      <stop offset="0" stop-color="#1C0814"/>
      <stop offset="0.55" stop-color="#12060F"/>
      <stop offset="1" stop-color="#0B0308"/>
    </linearGradient>
    <linearGradient id="btnEdge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{SCARLET}" stop-opacity="0.9"/>
      <stop offset="0.6" stop-color="{HOT}" stop-opacity="0.4"/>
      <stop offset="1" stop-color="{HOT}" stop-opacity="0"/>
    </linearGradient>"""
    extra_css = """
    .nudge { animation: arrowNudge 2.6s ease-in-out infinite alternate; }
    @keyframes arrowNudge { from { transform: translateX(0); } to { transform: translateX(3px); } }
"""
    inner = f"""
    <rect x="0.75" y="0.75" width="{BTN_W - 1.5}" height="{BTN_H - 1.5}" rx="11" fill="url(#btnBg)"/>
    <rect x="0.75" y="0.75" width="200" height="3" rx="1.5" fill="url(#btnEdge)"/>
    <rect x="14" y="20" width="3" height="22" rx="1.5" fill="{SCARLET}"/>
    <text x="28" y="36.5" class="mono" font-size="12" font-weight="700" letter-spacing="1.6" fill="{HOT}">{index:02d}</text>
    <text x="58" y="37.5" class="mono" font-size="15.5" font-weight="700" letter-spacing="1.7" fill="{BLUSH}">{esc(label)}</text>
    <circle cx="508" cy="31" r="14" fill="#1D0710" stroke="{SCARLET}" stroke-width="1.1" stroke-opacity="0.8"/>
    <g class="nudge">{arrow_vec(508, 31, 4.8, ROSE, 1.6)}</g>
    <rect x="0.75" y="0.75" width="{BTN_W - 1.5}" height="{BTN_H - 1.5}" rx="11" fill="none" stroke="#63112B" stroke-width="1.5"/>
    """
    return svg_doc(BTN_W, BTN_H, f"{label} — open repository", f"Button linking to the {label} repository.", btn_defs, base_style(extra_css), inner)


BUTTONS = [
    ("btn-n-logistics.svg", 1, "OPEN N-LOGISTICS"),
    ("btn-smart-roster.svg", 2, "OPEN SMART-ROSTER"),
    ("btn-spliteasy.svg", 3, "OPEN SPLITEASY"),
    ("btn-creatorpulse.svg", 4, "OPEN CREATORPULSE"),
]


if __name__ == "__main__":
    print(write_svg("projects.svg", build()))
    for filename, index, label in BUTTONS:
        print(write_svg(filename, button_svg(index, label)))
