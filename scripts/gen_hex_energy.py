#!/usr/bin/env python3
"""Generate the animated HEX ENERGY contribution heatmaps.

Fetches public contribution data for GitHub user Aakanksha-m12 from the
jogruber contributions API and writes two self-contained SVGs:

    assets/hex-energy.svg        dark theme
    assets/hex-energy-light.svg  light theme

Run manually:  python scripts/gen_hex_energy.py
In CI:         .github/workflows/update-contributions.yml

Standard library only. If the fetch or validation fails, existing SVGs are
left untouched and the script exits with a non-zero status.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import urllib.request
from datetime import date, timedelta
from pathlib import Path

from hud_common import base_style, chrome

USERNAME = "Aakanksha-m12"
API_URL = f"https://github-contributions-api.jogruber.de/v4/{USERNAME}?y=last"
GRAPHQL_URL = "https://api.github.com/graphql"
USER_AGENT = f"{USERNAME}-profile-readme/1.0 (+https://github.com/{USERNAME})"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# Optional token (classic PAT with read:user) lets the generator read the
# authenticated contribution calendar, including private contributions, so the
# total matches the contribution graph on the GitHub profile.
TOKEN_ENV = "GH_CONTRIBUTIONS_TOKEN"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
  }
}
"""

CONTRIBUTION_LEVELS = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}

OUTPUTS = {
    "dark": ASSETS / "hex-energy.svg",
    "light": ASSETS / "hex-energy-light.svg",
}

# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------
WIDTH = 1200
HEIGHT = 340
GRID_LEFT = 96
GRID_TOP = 138
CELL = 14
GAP = 5
PITCH = CELL + GAP
RADIUS = 4
FONT_SERIF = "Georgia, 'Times New Roman', serif"
FONT_SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'Courier New', Courier, monospace"
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

PALETTES = {
    "dark": {
        "bg_top": "#0B0409",
        "bg_mid": "#14060D",
        "bg_bot": "#1E0812",
        "glow": "#D7143A",
        "glow_opacity": "0.28",
        "frame_stroke": "#3A0715",
        "title": "#FF8FA3",
        "total": "#FFD6E0",
        "muted": "#B58C9A",
        "labels": "#C9A2AF",
        "cells": ["#1D0A13", "#4A0D1E", "#8E112D", "#D7143A", "#FF5C77"],
        "cell_stroke": "#2B0D19",
        "hot_glow": "rgba(255, 92, 119, 0.75)",
        "footer": "#9C7786",
        "legend_empty_stroke": "#32101D",
    },
    "light": {
        "bg_top": "#FFF8F4",
        "bg_mid": "#FFF1EC",
        "bg_bot": "#FFE7E3",
        "glow": "#FF8FA3",
        "glow_opacity": "0.35",
        "frame_stroke": "#F3C6CD",
        "title": "#A30D2C",
        "total": "#7C0D24",
        "muted": "#8A5D68",
        "labels": "#7A4C58",
        "cells": ["#F3D9DD", "#F4AFC0", "#E97D98", "#D7355B", "#A30D2C"],
        "cell_stroke": "#EAC3CB",
        "hot_glow": "rgba(215, 20, 58, 0.45)",
        "footer": "#8A5D68",
        "legend_empty_stroke": "#E7C4CB",
    },
}


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
def fetch_public_contributions() -> tuple[list[dict], int]:
    request = urllib.request.Request(
        API_URL,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"Contributions API returned HTTP {response.status}")
        payload = json.loads(response.read().decode("utf-8"))

    entries = payload.get("contributions")
    if not isinstance(entries, list) or not entries:
        raise RuntimeError("Contributions API returned no contribution days")

    days: list[dict] = []
    for entry in entries:
        day = date.fromisoformat(entry["date"])
        count = max(0, int(entry.get("count", 0)))
        level = min(4, max(0, int(entry.get("level", 0))))
        days.append({"date": day, "count": count, "level": level})

    days.sort(key=lambda item: item["date"])
    if len({item["date"] for item in days}) != len(days):
        raise RuntimeError("Contributions API returned duplicate dates")

    total = payload.get("total", {}).get("lastYear")
    if not isinstance(total, int):
        cutoff = days[-1]["date"] - timedelta(days=364)
        total = sum(item["count"] for item in days if item["date"] >= cutoff)

    return days, max(0, int(total))


def fetch_authenticated_contributions(token: str) -> tuple[list[dict], int]:
    """Read the contribution calendar through GitHub GraphQL.

    When the token belongs to USERNAME, GitHub includes private contributions
    in both the daily counts and totalContributions, matching the count shown
    on the native profile graph.
    """
    body = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    request = urllib.request.Request(
        GRAPHQL_URL,
        data=body,
        method="POST",
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"GitHub GraphQL returned HTTP {response.status}")
        payload = json.loads(response.read().decode("utf-8"))

    if payload.get("errors"):
        messages = "; ".join(str(error.get("message", error)) for error in payload["errors"])
        raise RuntimeError(f"GitHub GraphQL error: {messages}")

    user = (payload.get("data") or {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user {USERNAME} was not found")

    calendar = (user.get("contributionsCollection") or {}).get("contributionCalendar") or {}
    weeks = calendar.get("weeks") or []
    today = date.today()
    days: list[dict] = []
    for week in weeks:
        for entry in week.get("contributionDays") or []:
            day = date.fromisoformat(entry["date"])
            if day > today:
                continue
            days.append(
                {
                    "date": day,
                    "count": max(0, int(entry.get("contributionCount", 0))),
                    "level": CONTRIBUTION_LEVELS.get(str(entry.get("contributionLevel", "NONE")), 0),
                }
            )

    days.sort(key=lambda item: item["date"])
    if not days:
        raise RuntimeError("GitHub GraphQL returned no contribution days")
    if len({item["date"] for item in days}) != len(days):
        raise RuntimeError("GitHub GraphQL returned duplicate dates")

    total = int(calendar.get("totalContributions") or sum(item["count"] for item in days))
    return days, max(0, total)


def fetch_contributions() -> tuple[list[dict], int, bool]:
    """Return (days, total, includes_private).

    With GH_CONTRIBUTIONS_TOKEN set, use the authenticated GitHub calendar so
    private contributions count too (matching the native profile graph).
    Without it, fall back to the public contributions API. A token that fails
    raises instead of silently showing a lower public-only count.
    """
    token = os.environ.get(TOKEN_ENV, "").strip()
    if token:
        days, total = fetch_authenticated_contributions(token)
        return days, total, True
    days, total = fetch_public_contributions()
    return days, total, False


def build_weeks(days: list[dict]) -> tuple[list[list[dict | None]], int]:
    """Return week columns (Sunday..Saturday) plus the number of weeks."""
    by_date = {item["date"]: item for item in days}
    first = days[0]["date"]
    last = days[-1]["date"]

    start = first - timedelta(days=(first.weekday() + 1) % 7)  # Sunday on/before first day
    end = last + timedelta(days=(6 - (last.weekday() + 1) % 7))  # Saturday on/after last day
    week_count = ((end - start).days + 1) // 7

    weeks: list[list[dict | None]] = []
    for week in range(week_count):
        column: list[dict | None] = []
        for weekday in range(7):
            day = start + timedelta(days=week * 7 + weekday)
            item = by_date.get(day)
            column.append(item if item is not None else {"date": day, "count": 0, "level": 0, "future": day > last})
        weeks.append(column)

    return weeks, week_count


# ---------------------------------------------------------------------------
# SVG
# ---------------------------------------------------------------------------
def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def month_positions(weeks: list[list[dict | None]], start: date, last: date) -> list[tuple[int, str]]:
    """Place a month label at the week containing the 1st of that month."""
    # Only months that actually start inside the visible window, so partial
    # edge months don't crowd the grid.
    labels: list[tuple[int, str]] = []
    seen: set[tuple[int, int]] = set()
    for week_index, column in enumerate(weeks):
        for item in column:
            if item is None:
                continue
            day = item["date"]
            if day.day == 1 and start <= day <= last:
                key = (day.year, day.month)
                if key not in seen:
                    seen.add(key)
                    labels.append((week_index, MONTHS[day.month - 1]))
        # Generic fallback for unusual windows where no 1st is present.
    if not labels:
        day = start
        while day <= last:
            if day.day == 1:
                week_index = (day - start).days // 7
                labels.append((week_index, MONTHS[day.month - 1]))
            day += timedelta(days=1)
    # De-duplicate adjacent identical month labels (e.g. 1st falls on a future
    # padded cell that has no API entry).
    deduped: list[tuple[int, str]] = []
    for week_index, month in labels:
        if deduped and deduped[-1][1] == month:
            continue
        deduped.append((week_index, month))
    return deduped


def render_svg(palette: dict, days: list[dict], total: int, includes_private: bool = False) -> str:
    weeks, week_count = build_weeks(days)
    first = days[0]["date"]
    last = days[-1]["date"]
    start = first - timedelta(days=(first.weekday() + 1) % 7)
    months = month_positions(weeks, start, last)
    grid_width = week_count * PITCH - GAP
    grid_height = 7 * PITCH - GAP
    grid_bottom = GRID_TOP + grid_height

    # --- cells -------------------------------------------------------------
    cells: list[str] = []
    hot_cells: list[str] = []
    for week_index, column in enumerate(weeks):
        x = GRID_LEFT + week_index * PITCH
        for weekday, item in enumerate(column):
            assert item is not None
            y = GRID_TOP + weekday * PITCH
            level = int(item["level"])
            fill = palette["cells"][level]
            is_future = bool(item.get("future"))
            label = f"{item['date'].isoformat()}: {item['count']} contribution{'s' if item['count'] != 1 else ''}"
            if is_future:
                cells.append(
                    f'    <rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="{RADIUS}" '
                    f'fill="{fill}" fill-opacity="0.35" stroke="{palette["cell_stroke"]}" stroke-opacity="0.45" '
                    f'stroke-width="1"><title>{esc(label)}</title></rect>'
                )
            elif level == 0:
                cells.append(
                    f'    <rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="{RADIUS}" '
                    f'fill="{fill}" stroke="{palette["cell_stroke"]}" stroke-width="1">'
                    f'<title>{esc(label)}</title></rect>'
                )
            elif level >= 3:
                delay = round(((item["date"].toordinal() * 7) % 19) / 10.0, 1)
                hot_cells.append(
                    f'    <rect class="ember" style="animation-delay:{delay}s" x="{x}" y="{y}" width="{CELL}" height="{CELL}" '
                    f'rx="{RADIUS}" fill="{fill}" stroke="{palette["cell_stroke"]}" stroke-width="1">'
                    f'<title>{esc(label)}</title></rect>'
                )
            else:
                cells.append(
                    f'    <rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="{RADIUS}" '
                    f'fill="{fill}" stroke="{palette["cell_stroke"]}" stroke-width="1">'
                    f'<title>{esc(label)}</title></rect>'
                )

    # --- month labels ------------------------------------------------------
    month_labels: list[str] = []
    for week_index, month in months:
        x = GRID_LEFT + week_index * PITCH + CELL / 2
        # Keep the first label fully inside the left edge of the grid.
        anchor = "start" if week_index == 0 else "middle"
        if week_index == 0:
            x = GRID_LEFT
        month_labels.append(
            f'    <text x="{x:.1f}" y="{GRID_TOP - 16}" text-anchor="{anchor}" class="mono label" '
            f'font-size="11" letter-spacing="1.2">{month}</text>'
        )

    # --- weekday labels ----------------------------------------------------
    weekday_labels: list[str] = []
    for weekday, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        y = GRID_TOP + weekday * PITCH + CELL / 2 + 4
        weekday_labels.append(
            f'    <text x="{GRID_LEFT - 14}" y="{y:.1f}" text-anchor="end" class="mono label" '
            f'font-size="11">{name}</text>'
        )

    # --- legend ------------------------------------------------------------
    legend_y = grid_bottom + 38
    legend_cells: list[str] = []
    lx = GRID_LEFT + 42
    for index, fill in enumerate(palette["cells"]):
        legend_cells.append(
            f'    <rect x="{lx + index * 19}" y="{legend_y - 11}" width="12" height="12" rx="3" '
            f'fill="{fill}" stroke="{palette["cell_stroke"]}" stroke-width="1"/>'
        )

    # --- assemble ----------------------------------------------------------
    hot_group = (
        '  <g filter="url(#hotGlow)">\n' + "\n".join(hot_cells) + "\n  </g>"
        if hot_cells
        else ""
    )

    range_label = f"{first.strftime('%b')} {first.day}, {first.year} to {last.strftime('%b')} {last.day}, {last.year}"
    plural = "contribution" if total == 1 else "contributions"
    scope = "" if includes_private else "public "
    count_label = f"{total} {scope}{plural} in the last year"
    desc = (
        f"Scarlet Witch themed contribution heatmap for {USERNAME}. "
        f"{count_label.capitalize()}, {range_label}. "
        "Darker empty cells build up to glowing scarlet cells for active days."
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" role="img" aria-labelledby="hexTitle hexDesc">
  <title id="hexTitle">HEX ENERGY — {count_label}</title>
  <desc id="hexDesc">{esc(desc)}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0.35" y2="1">
      <stop offset="0" stop-color="{palette["bg_top"]}"/>
      <stop offset="0.55" stop-color="{palette["bg_mid"]}"/>
      <stop offset="1" stop-color="{palette["bg_bot"]}"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.82" cy="0.12" r="0.7">
      <stop offset="0" stop-color="{palette["glow"]}" stop-opacity="{palette["glow_opacity"]}"/>
      <stop offset="0.55" stop-color="{palette["glow"]}" stop-opacity="0.06"/>
      <stop offset="1" stop-color="{palette["glow"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hairline" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{palette["glow"]}" stop-opacity="0"/>
      <stop offset="0.2" stop-color="{palette["glow"]}" stop-opacity="0.85"/>
      <stop offset="0.8" stop-color="{palette["glow"]}" stop-opacity="0.85"/>
      <stop offset="1" stop-color="{palette["glow"]}" stop-opacity="0"/>
    </linearGradient>
    <filter id="hotGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="3" flood-color="{palette["cells"][4]}" flood-opacity="0.55"/>
    </filter>
    <clipPath id="frame">
      <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="17"/>
    </clipPath>
    <pattern id="dotGrid" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{palette["glow"]}" fill-opacity="0.12"/>
    </pattern>
  </defs>
  <style>
    {base_style(f'''
    .label {{ fill: {palette["labels"]}; }}
    .ember {{ animation: ember 4.6s ease-in-out infinite; }}
    @keyframes ember {{
      0%, 100% {{ opacity: 0.72; }}
      50% {{ opacity: 1; }}
    }}
    ''')}
  </style>

  <g clip-path="url(#frame)">
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#glow)"/>
    <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#dotGrid)"/>

    <!-- header -->
    <text x="64" y="87" class="mono" font-size="18" font-weight="700" fill="{palette["title"]}" letter-spacing="2.6">✦ HEX ENERGY</text>
    <text x="1136" y="90" text-anchor="end" class="sans" font-size="14" fill="{palette["muted"]}"><tspan class="serif" font-size="42" font-weight="700" fill="{palette["total"]}">{total}</tspan><tspan dx="9">{scope}{plural} in the last year</tspan></text>
    <rect x="64" y="104" width="1072" height="1" fill="url(#hairline)" opacity="0.55"/>

    <!-- month + weekday labels -->
{chr(10).join(month_labels)}
{chr(10).join(weekday_labels)}

    <!-- cells -->
    <g>
{chr(10).join(cells)}
    </g>
{hot_group}

    <!-- footer -->
    <text x="{GRID_LEFT}" y="{legend_y}" class="mono" font-size="10.5" fill="{palette["footer"]}" letter-spacing="1.2">LESS</text>
{chr(10).join(legend_cells)}
    <text x="{lx + 5 * 19 + 2}" y="{legend_y}" class="mono" font-size="10.5" fill="{palette["footer"]}" letter-spacing="1.2">MORE</text>
    <text x="1136" y="{legend_y}" text-anchor="end" class="mono" font-size="10.5" fill="{palette["footer"]}" letter-spacing="1.8">✦ EVERY COMMIT LEAVES A MARK</text>
    {chrome(WIDTH, "HEX_ENERGY.LOG", "365 DAYS")}
  </g>
  <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="17" fill="none" stroke="{palette["frame_stroke"]}" stroke-width="1.5"/>
</svg>
'''


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def write_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main() -> int:
    try:
        days, total, includes_private = fetch_contributions()
        weeks, _ = build_weeks(days)
        rendered = {
            theme: render_svg(PALETTES[theme], days, total, includes_private) for theme in PALETTES
        }
        # Validate before touching existing files.
        import xml.etree.ElementTree as ET

        for theme, svg in rendered.items():
            ET.fromstring(svg)
        for theme, svg in rendered.items():
            write_atomic(OUTPUTS[theme], svg)
        scope = "all contributions" if includes_private else "public contributions only (set GH_CONTRIBUTIONS_TOKEN for private)"
        print(
            f"Wrote {OUTPUTS['dark'].relative_to(ROOT)} and {OUTPUTS['light'].relative_to(ROOT)} "
            f"({total} {scope}, {len(days)} days, {len(weeks)} weeks)"
        )
        return 0
    except Exception as exc:  # noqa: BLE001 - keep existing SVGs safe on any failure
        print(f"HEX ENERGY generation failed; existing SVGs were left untouched: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
