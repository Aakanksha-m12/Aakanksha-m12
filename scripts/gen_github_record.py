#!/usr/bin/env python3
"""Generate assets/github-record.svg from live GitHub data.

Data sources (standard library only):
  * contribution calendar via gen_hex_energy.fetch_contributions()
  * user profile + featured repository languages via the GitHub REST API

The SVG is only replaced after it parses as XML, and any network failure
leaves the previously generated file untouched.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gen_hex_energy import USER_AGENT, USERNAME, build_weeks, fetch_contributions, write_atomic  # noqa: E402
from hud_common import (  # noqa: E402
    BLUSH, BODY, BORDER_DIM, DIM, HOT, MUTED, ROSE, SCARLET, TEXT,
    diamond, esc, hexagon, n, window,
)

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "github-record.svg"
REST = "https://api.github.com"
FEATURED_REPOS = ["N-logistics", "smart-roster", "spliteasy-Aakanksha", "CreatorPulse"]
WEEKS_SHOWN = 12

W, H = 1200, 500


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
def rest_get(url: str, token: str = "") -> dict:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"GitHub REST returned HTTP {response.status} for {url}")
        return json.loads(response.read().decode("utf-8"))


def fetch_profile(token: str) -> dict:
    profile = rest_get(f"{REST}/users/{USERNAME}", token)
    repos = profile.get("public_repos")
    if not isinstance(repos, int):
        raise RuntimeError("GitHub user payload did not include public_repos")
    return {"login": profile.get("login") or USERNAME, "public_repos": repos}


def fetch_language_bytes(token: str) -> dict[str, int]:
    totals: dict[str, int] = {}
    for repo in FEATURED_REPOS:
        languages = rest_get(f"{REST}/repos/{USERNAME}/{repo}/languages", token)
        for name, count in languages.items():
            totals[name] = totals.get(name, 0) + int(count)
    if not totals or sum(totals.values()) <= 0:
        raise RuntimeError("No language bytes returned for the featured repositories")
    return totals


def streak_stats(days: list[dict]) -> tuple[int, int]:
    active = 0
    longest = 0
    run = 0
    for day in sorted(days, key=lambda item: item["date"]):
        if int(day["count"]) > 0:
            active += 1
            run += 1
            longest = max(longest, run)
        else:
            run = 0
    return active, longest


def weekly_totals(days: list[dict], count: int = WEEKS_SHOWN) -> list[tuple[date, int]]:
    weeks, _ = build_weeks(days)
    out: list[tuple[date, int]] = []
    for column in weeks[-count:]:
        total = sum(int(day["count"]) for day in column if day is not None)
        week_start = next(day["date"] for day in column if day is not None)
        out.append((week_start, total))
    while len(out) < count:
        out.insert(0, (out[0][0] if out else date.today(), 0))
    return out[-count:]


def share_percentages(lang_bytes: dict[str, int], limit: int = 4) -> tuple[list[tuple[str, int, int]], int]:
    total = sum(lang_bytes.values())
    ranked = sorted(lang_bytes.items(), key=lambda pair: pair[1], reverse=True)[:limit]
    pcts = [round(value * 100 / total) for _, value in ranked]
    if pcts:
        pcts[0] += 100 - sum(pcts)
    return [(name, value, pcts[i]) for i, (name, value) in enumerate(ranked)], total


# ---------------------------------------------------------------------------
# SVG
# ---------------------------------------------------------------------------
def extra_defs() -> str:
    return f"""
    <linearGradient id="tileGrad" x1="0" y1="0" x2="0.3" y2="1">
      <stop offset="0" stop-color="#170913"/>
      <stop offset="1" stop-color="#0B0309"/>
    </linearGradient>
    <linearGradient id="valueGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFF7F9"/>
      <stop offset="0.55" stop-color="#FFD6E0"/>
      <stop offset="1" stop-color="#FF8FA3"/>
    </linearGradient>
    <linearGradient id="barGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8E112D"/>
      <stop offset="0.55" stop-color="#FF2D55"/>
      <stop offset="1" stop-color="#FF8FA3"/>
    </linearGradient>
    <linearGradient id="weekGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FF5C77"/>
      <stop offset="1" stop-color="#7C0D24"/>
    </linearGradient>
    <linearGradient id="weekHot" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFE3EA"/>
      <stop offset="0.5" stop-color="#FF8FA3"/>
      <stop offset="1" stop-color="#FF2D55"/>
    </linearGradient>
    <filter id="numGlow" x="-20%" y="-40%" width="140%" height="180%">
      <feGaussianBlur stdDeviation="5"/>
    </filter>
"""


def metric_tile(x: float, y: float, label: str, value: str, unit: str) -> str:
    w, h = 264, 104
    return f"""
    <g>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="13" fill="url(#tileGrad)" stroke="{BORDER_DIM}" stroke-width="1.2"/>
      <rect x="{x + 20}" y="{y}" width="72" height="2.4" rx="1.2" fill="{SCARLET}" opacity="0.9"/>
      <text x="{x + 20}" y="{y + 32}" class="mono" font-size="11.6" letter-spacing="1.8" fill="{MUTED}">{esc(label)}</text>
      <text x="{x + 20}" y="{y + 82}" class="mono" font-size="38" font-weight="700" letter-spacing="0.5" fill="{SCARLET}" opacity="0.5" filter="url(#numGlow)">{esc(value)}</text>
      <text x="{x + 20}" y="{y + 82}" class="mono" font-size="38" font-weight="700" letter-spacing="0.5" fill="url(#valueGrad)">{esc(value)}</text>
      <text x="{x + 20 + mono_width(value, 38, 0.5) + 12:.1f}" y="{y + 82}" class="mono" font-size="11.6" letter-spacing="1.7" fill="{HOT}">{esc(unit)}</text>
    </g>"""


def mono_width(text: str, size: float, spacing: float) -> float:
    return len(text) * size * 0.6 + max(0, len(text) - 1) * spacing


def language_rows(x: float, y: float, langs: list[tuple[str, int, int]]) -> str:
    rows = []
    track_x = x + 138
    track_w = 336
    for i, (name, _bytes, pct) in enumerate(langs):
        ry = y + i * 31
        bar_w = max(10.0, track_w * pct / 100.0)
        rows.append(
            f"""
      <text x="{x}" y="{ry + 18}" class="mono" font-size="14" font-weight="700" letter-spacing="1.2" fill="{TEXT}">{esc(name.upper())}</text>
      <rect x="{track_x}" y="{ry + 7}" width="{track_w}" height="12" rx="6" fill="#1D0A14"/>
      <rect x="{track_x}" y="{ry + 7}" width="{n(bar_w)}" height="12" rx="6" fill="url(#barGrad)"/>
      <rect x="{track_x}" y="{ry + 7}" width="3" height="12" rx="1.5" fill="{BLUSH}" opacity="0.75"/>
      <text x="{x + 536}" y="{ry + 18}" text-anchor="end" class="mono" font-size="14" font-weight="700" letter-spacing="0.6" fill="{BLUSH}">{pct}%</text>"""
        )
    return "".join(rows)


def week_bars(x: float, y_top: float, baseline: float, weeks: list[tuple[date, int]]) -> str:
    """x = left edge of plot, y_top = top of tallest bar, baseline = bar bottom."""
    plot_w = 500
    slot = plot_w / len(weeks)
    bar_w = 22
    peak = max((total for _, total in weeks), default=1) or 1
    parts = []
    parts.append(f'<line x1="{n(x)}" y1="{baseline}" x2="{n(x + plot_w)}" y2="{baseline}" stroke="#3A0D1C" stroke-width="1"/>')
    parts.append(f'<line x1="{n(x)}" y1="{baseline - 50}" x2="{n(x + plot_w)}" y2="{baseline - 50}" stroke="#2A0B16" stroke-width="1" stroke-dasharray="2 6"/>')
    for i, (week_start, total) in enumerate(weeks):
        cx = x + slot * i + slot / 2
        if total > 0:
            bar_h = 10 + (total / peak) * (baseline - y_top - 10)
        else:
            bar_h = 4
        bx = cx - bar_w / 2
        by = baseline - bar_h
        fill = "url(#weekHot)" if total == peak and total > 0 else "url(#weekGrad)"
        parts.append(
            f'<rect x="{n(bx)}" y="{n(by)}" width="{bar_w}" height="{n(bar_h)}" rx="5" fill="{fill}" opacity="{0.95 if total > 0 else 0.45}"/>'
        )
        if total > 0:
            parts.append(
                f'<text x="{n(cx)}" y="{n(by - 7)}" text-anchor="middle" class="mono" font-size="11" font-weight="700" fill="{ROSE}">{total}</text>'
            )
    first = weeks[0][0]
    last = weeks[-1][0]
    parts.append(
        f'<text x="{n(x)}" y="{n(baseline + 17)}" class="mono" font-size="10.2" letter-spacing="1.3" fill="{DIM}">WEEK OF {first.strftime("%b %d").upper()}</text>'
    )
    parts.append(
        f'<text x="{n(x + plot_w)}" y="{n(baseline + 17)}" text-anchor="end" class="mono" font-size="10.2" letter-spacing="1.3" fill="{DIM}">WEEK OF {last.strftime("%b %d").upper()}</text>'
    )
    return "\n".join(parts)


def render_svg(data: dict) -> str:
    langs = data["langs"]
    weeks = data["weeks"]
    updated = data["updated"]
    scope = "ALL" if data["includes_private"] else "PUBLIC"
    handle_w = mono_width("@" + USERNAME.upper(), 21, 1.8)

    metric_specs = [
        ("CONTRIBUTIONS · LAST YEAR", f"{data['total']:,}", scope),
        ("ACTIVE DAYS", f"{data['active_days']:,}", "/ 365"),
        ("LONGEST STREAK", f"{data['longest']:,}", "DAYS"),
        ("PUBLIC REPOS", f"{data['public_repos']:,}", "LIVE"),
    ]
    tiles = "".join(
        metric_tile(48 + i * 280, 120, label, value, unit)
        for i, (label, value, unit) in enumerate(metric_specs)
    )

    lang_rows = language_rows(68, 288, langs)
    bars = week_bars(648, 318, 404, weeks)

    content = f"""
    {hexagon(1160, 72, 130, fill="none", stroke=HOT, stroke_width="1", opacity="0.045")}
    {hexagon(60, 450, 110, fill="none", stroke=ROSE, stroke_width="1", opacity="0.045")}

    <!-- handle row -->
    <text x="48" y="88" class="mono" font-size="21" font-weight="700" letter-spacing="1.8" fill="{BLUSH}">@{esc(USERNAME.upper())}</text>
    {diamond(48 + handle_w + 18, 81, 3.4, fill=HOT)}
    <text x="{n(48 + handle_w + 30)}" y="87" class="mono" font-size="12.4" letter-spacing="1.6" fill="{DIM}">SECURED BY GITHUB</text>
    <text x="1152" y="88" text-anchor="end" class="mono" font-size="13" letter-spacing="1.2" fill="{ROSE}">github.com/{esc(USERNAME)}</text>
    <line x1="48" y1="102" x2="1152" y2="102" stroke="#2F0B18" stroke-width="1"/>
    <line x1="48" y1="102" x2="128" y2="102" stroke="{HOT}" stroke-width="1.4" opacity="0.75"/>

    <!-- metric tiles -->
    {tiles}

    <!-- top languages -->
    <g>
      <rect x="48" y="246" width="576" height="188" rx="13" fill="#0F050C" fill-opacity="0.9" stroke="{BORDER_DIM}" stroke-width="1.2"/>
      <text x="68" y="272" class="mono" font-size="12.4" letter-spacing="2" fill="{HOT}">TOP LANGUAGES</text>
      <text x="604" y="272" text-anchor="end" class="mono" font-size="10.4" letter-spacing="1.4" fill="{DIM}">BY BYTES · FEATURED REPOS</text>
      {lang_rows}
      <text x="68" y="422" class="mono" font-size="10.4" letter-spacing="1.4" fill="{DIM}">SHARE OF {data['total_bytes']:,} BYTES OF SOURCE</text>
    </g>

    <!-- weekly activity -->
    <g>
      <rect x="644" y="246" width="508" height="188" rx="13" fill="#0F050C" fill-opacity="0.9" stroke="{BORDER_DIM}" stroke-width="1.2"/>
      <text x="648" y="272" class="mono" font-size="12.4" letter-spacing="2" fill="{HOT}">WEEKLY ACTIVITY</text>
      <text x="1132" y="272" text-anchor="end" class="mono" font-size="10.4" letter-spacing="1.4" fill="{DIM}">LAST 12 WEEKS</text>
      {bars}
    </g>

    <!-- footer -->
    <line x1="48" y1="456" x2="1152" y2="456" stroke="#2F0B18" stroke-width="1"/>
    <text x="48" y="478" class="mono" font-size="10.6" letter-spacing="1.5" fill="{MUTED}">UPDATED {updated.upper()} <tspan fill="{HOT}">·</tspan> AUTO-SYNCED DAILY BY GITHUB ACTIONS</text>
    <text x="1152" y="478" text-anchor="end" class="mono" font-size="10.6" letter-spacing="1.5" fill="{DIM}">SOURCE: GITHUB CONTRIBUTIONS + REST API</text>
    """

    desc = (
        f"GitHub record for {USERNAME}: {data['total']} {scope.lower()} contributions in the last year, "
        f"{data['active_days']} active days, a longest streak of {data['longest']} days and "
        f"{data['public_repos']} public repositories. Top languages: "
        + ", ".join(f"{name} {pct}%" for name, _bytes, pct in langs)
        + ". A twelve-week activity bar chart appears alongside."
    )
    return window(
        W, H,
        f"GitHub record — @{USERNAME}",
        desc,
        "GITHUB RECORD",
        "SYNCED",
        extra_defs(), "", content,
        glow=(0.86, 0.08, 0.2),
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def main() -> int:
    try:
        token = os.environ.get("GH_CONTRIBUTIONS_TOKEN", "").strip()
        days, total, includes_private = fetch_contributions()
        profile = fetch_profile(token)
        language_bytes = fetch_language_bytes(token)
        active_days, longest = streak_stats(days)
        weeks = weekly_totals(days)
        langs, total_bytes = share_percentages(language_bytes)
        data = {
            "total": total,
            "includes_private": includes_private,
            "active_days": active_days,
            "longest": longest,
            "public_repos": profile["public_repos"],
            "weeks": weeks,
            "langs": langs,
            "total_bytes": total_bytes,
            "updated": date.today().strftime("%b %d, %Y"),
        }
        svg = render_svg(data)
        ET.fromstring(svg)
        write_atomic(OUTPUT, svg)
        print(
            f"Wrote {OUTPUT.relative_to(ROOT)} (contributions={total}, active_days={active_days}, "
            f"longest_streak={longest}, public_repos={profile['public_repos']}, "
            f"langs={', '.join(f'{name} {pct}%' for name, _b, pct in langs)})"
        )
        return 0
    except Exception as exc:  # noqa: BLE001 - keep the existing SVG safe on any failure
        print(f"GITHUB RECORD generation failed; existing SVG left untouched: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
