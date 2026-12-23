"""Generate the animated SVG assets for the Scarlet Witch profile README.

Run from anywhere:  python scripts/gen_profile_assets.py
Outputs: assets/hero.svg, assets/hero-light.svg, assets/divider.svg
Pure standard library, no external fonts or scripts.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

NAME = "AAKANKSHA"
ROLE = "CS student \u00b7 Web &amp; Game Developer"
PILL = "\u2b21  SCARLET WITCH \u00b7 CODING THE MULTIVERSE  \u2b21"
FOOTER = "\u2726  REALITY IS REWRITABLE  \u2726"

DARK = dict(
    bg="#08030b", bg2="#1a0610", pattern="#ff4d6d", pattern_op="0.16",
    aura="#d7143a", aura_op="0.55",
    energy1="#d7143a", energy2="#ff5c77",
    shade="#08030b",
    ring="#d7143a", ring2="#ff5c77", ring_op="0.85",
    tile_dim_top="#3a0b1b", tile_dim_bot="#16040c", tile_dim_stroke="#5c1024",
    dim_letter="#ffb3c1",
    tile_top="#ff5c77", tile_mid="#d7143a", tile_bot="#8f0d28",
    tile_stroke="#ffd6e0", bright_letter="#ffffff",
    crown_top="#ffb3c1", crown_mid="#ff2d55", crown_bot="#8f0d28", crown_stroke="#ffd6e0",
    role="#ff8fa3", pill_bg="#1a0610", pill_stroke="#ff2d55", pill_text="#ffd6e0",
    footer="#ff8fa3", ember="#ff5c77", spark="#ffd6e0",
    tile_glow="drop-shadow(0 0 10px rgba(255,45,85,.9))",
    crown_glow="drop-shadow(0 0 18px rgba(255,45,85,.75)) drop-shadow(0 0 44px rgba(255,45,85,.35))",
    dim_opacity="0.55",
)

LIGHT = dict(
    bg="#fff6f2", bg2="#ffe9e4", pattern="#d7143a", pattern_op="0.10",
    aura="#ff8fa3", aura_op="0.5",
    energy1="#d7143a", energy2="#ff5c77",
    shade="#fff6f2",
    ring="#c9143a", ring2="#ff5c77", ring_op="0.75",
    tile_dim_top="#f7d4da", tile_dim_bot="#fbe6e7", tile_dim_stroke="#e8aab5",
    dim_letter="#b5707f",
    tile_top="#ff5c77", tile_mid="#d7143a", tile_bot="#8f0d28",
    tile_stroke="#ffffff", bright_letter="#ffffff",
    crown_top="#ff8fa3", crown_mid="#d7143a", crown_bot="#7c0d24", crown_stroke="#7c0d24",
    role="#a30d2c", pill_bg="#ffffff", pill_stroke="#d7143a", pill_text="#8f0d28",
    footer="#a30d2c", ember="#d7143a", spark="#d7143a",
    tile_glow="drop-shadow(0 0 8px rgba(215,20,58,.45))",
    crown_glow="drop-shadow(0 0 14px rgba(215,20,58,.45))",
    dim_opacity="0.7",
)

RUNES = ["{ }", ";", "&lt; &gt;", "=&gt;", "[ ]", "#", "&lt;/&gt;", "0x", "&amp;&amp;", "||", "()", "::"]


def make_hero(p: dict) -> str:
    # --- letter tiles -------------------------------------------------------
    tiles_dim, tiles_bright = [], []
    for i, ch in enumerate(NAME):
        x = 280 + i * 72
        cx = x + 32
        tiles_dim.append(
            f'    <rect x="{x}" y="158" width="64" height="72" rx="13" '
            f'fill="url(#tileDim)" stroke="{p["tile_dim_stroke"]}" stroke-width="2"/>'
        )
        tiles_dim.append(
            f'    <text x="{cx}" y="209" font-size="44" font-weight="700" '
            f'fill="{p["dim_letter"]}" text-anchor="middle">{ch}</text>'
        )
        delay = round(i * 0.36, 2)
        tiles_bright.append(
            f'    <g class="flash" style="animation-delay:{delay}s">'
            f'<rect x="{x}" y="158" width="64" height="72" rx="13" '
            f'fill="url(#tileBright)" stroke="{p["tile_stroke"]}" stroke-width="2.5"/>'
            f'<text x="{cx}" y="209" font-size="44" font-weight="700" '
            f'fill="{p["bright_letter"]}" text-anchor="middle">{ch}</text></g>'
        )

    # --- runes around the magic circle -------------------------------------
    runes = []
    for idx, sym in enumerate(RUNES):
        angle = idx * 30
        runes.append(
            f'      <text transform="rotate({angle}) translate(0,-152)" '
            f'font-size="17" fill="{p["ring2"]}" text-anchor="middle">{sym}</text>'
        )

    # --- rising embers ------------------------------------------------------
    ember_data = [
        (90, 420, 2.4, 6.2, -0.4), (180, 436, 1.6, 7.4, -2.2),
        (285, 428, 2.2, 6.8, -4.0), (380, 440, 1.5, 8.0, -5.3),
        (470, 430, 2.6, 6.0, -1.2), (560, 442, 1.8, 7.1, -3.4),
        (660, 438, 2.2, 6.6, -5.8), (760, 428, 1.6, 7.8, -2.8),
        (855, 440, 2.4, 6.4, -0.9), (950, 430, 1.7, 7.3, -4.7),
        (1050, 438, 2.5, 6.1, -1.8), (1130, 424, 1.6, 7.7, -3.9),
        (140, 300, 1.4, 8.4, -6.2), (1080, 310, 1.8, 8.8, -5.1),
    ]
    embers = "\n".join(
        f'    <circle class="ember" cx="{x}" cy="{y}" r="{r}" fill="{p["ember"]}" '
        f'style="animation-duration:{dur}s;animation-delay:{delay}s"/>'
        for x, y, r, dur, delay in ember_data
    )

    spark_data = [
        (300, 70, 1.0, 0.0), (880, 92, 0.8, 1.3), (150, 190, 0.7, 0.6),
        (1040, 210, 1.0, 1.9), (390, 380, 0.7, 2.4), (835, 372, 0.9, 1.1),
        (600, 392, 0.6, 0.4),
    ]
    sparks = "\n".join(
        f'    <path class="spark" d="M{x} {y-10*s} L{x+2.6*s} {y-2.6*s} L{x+10*s} {y} '
        f'L{x+2.6*s} {y+2.6*s} L{x} {y+10*s} L{x-2.6*s} {y+2.6*s} L{x-10*s} {y} '
        f'L{x-2.6*s} {y-2.6*s} Z" fill="{p["spark"]}" '
        f'style="animation-delay:{d}s"/>'
        for x, y, s, d in spark_data
    )

    # --- crown --------------------------------------------------------------
    crown = (
        f'    <g transform="translate(600 54)" filter="url(#crownGlow)">\n'
        f'      <g class="bob">\n'
        f'        <path d="M-56 22 L-64 -24 L-32 -6 L0 -40 L32 -6 L64 -24 L56 22 '
        f'Q0 38 -56 22 Z" fill="url(#crownGrad)" stroke="{p["crown_stroke"]}" stroke-width="2.6" stroke-linejoin="round"/>\n'
        f'        <circle cx="-64" cy="-24" r="5.5" fill="{p["crown_top"]}" stroke="{p["crown_stroke"]}" stroke-width="1.6"/>\n'
        f'        <circle cx="0" cy="-40" r="6.5" fill="{p["crown_top"]}" stroke="{p["crown_stroke"]}" stroke-width="1.6"/>\n'
        f'        <circle cx="64" cy="-24" r="5.5" fill="{p["crown_top"]}" stroke="{p["crown_stroke"]}" stroke-width="1.6"/>\n'
        f'        <path d="M-44 12 Q0 26 44 12" fill="none" stroke="{p["crown_stroke"]}" stroke-width="2" opacity=".75"/>\n'
        f'        <polygon points="0,-8 10,4 0,16 -10,4" fill="{p["crown_top"]}" stroke="{p["crown_stroke"]}" stroke-width="1.6"/>\n'
        f'      </g>\n'
        f'    </g>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 450" width="1200" height="450" role="img" aria-labelledby="title desc">
  <title id="title">Aakanksha \u2014 Scarlet Witch animated banner</title>
  <desc id="desc">A dark crimson chaos-magic banner with a floating crown, rotating rune circle, rising embers, glowing ribbons and the name AAKANKSHA lighting up letter by letter.</desc>
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p["bg"]}"/>
      <stop offset="0.55" stop-color="{p["bg2"]}"/>
      <stop offset="1" stop-color="{p["bg"]}"/>
    </linearGradient>
    <radialGradient id="aura">
      <stop offset="0" stop-color="{p["aura"]}" stop-opacity="{p["aura_op"]}"/>
      <stop offset="0.5" stop-color="{p["aura"]}" stop-opacity="0.18"/>
      <stop offset="1" stop-color="{p["aura"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="shade">
      <stop offset="0" stop-color="{p["shade"]}" stop-opacity="0.97"/>
      <stop offset="0.62" stop-color="{p["shade"]}" stop-opacity="0.82"/>
      <stop offset="1" stop-color="{p["shade"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="energy" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p["energy1"]}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{p["energy2"]}"/>
      <stop offset="1" stop-color="{p["energy1"]}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="tileDim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{p["tile_dim_top"]}"/>
      <stop offset="1" stop-color="{p["tile_dim_bot"]}"/>
    </linearGradient>
    <linearGradient id="tileBright" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{p["tile_top"]}"/>
      <stop offset="0.5" stop-color="{p["tile_mid"]}"/>
      <stop offset="1" stop-color="{p["tile_bot"]}"/>
    </linearGradient>
    <linearGradient id="crownGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{p["crown_top"]}"/>
      <stop offset="0.5" stop-color="{p["crown_mid"]}"/>
      <stop offset="1" stop-color="{p["crown_bot"]}"/>
    </linearGradient>
    <pattern id="hexPat" width="56" height="96" patternUnits="userSpaceOnUse">
      <path d="M28 2 L52 16 L52 44 L28 58 L4 44 L4 16 Z M28 38 L52 52 L52 80 L28 94 L4 80 L4 52 Z" fill="none" stroke="{p["pattern"]}" stroke-width="1"/>
    </pattern>
    <filter id="crownGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="8" flood-color="{p["crown_mid"]}" flood-opacity="0.65"/>
    </filter>
    <filter id="tileGlow" x="-50%" y="-50%" width="200%" height="220%">
      <feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="{p["tile_top"]}" flood-opacity="0.9"/>
    </filter>
    <clipPath id="frame"><rect width="1200" height="450" rx="18"/></clipPath>
  </defs>
  <style>
    .serif {{ font-family: Georgia, 'Times New Roman', serif; }}
    .sans {{ font-family: -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: 'Courier New', Courier, monospace; }}
    .flow {{ fill: none; stroke: url(#energy); stroke-linecap: round; stroke-dasharray: 240 180; animation: flow 10s linear infinite; }}
    .f2 {{ animation-duration: 13s; animation-direction: reverse; stroke-dasharray: 180 240; }}
    .f3 {{ animation-duration: 8s; stroke-dasharray: 140 260; }}
    .aura {{ animation: breathe 6s ease-in-out infinite; }}
    .flash {{ opacity: 0.10; animation: hit 5.8s ease-in-out infinite; }}
    .bob {{ animation: bob 4.2s ease-in-out infinite alternate; }}
    .ember {{ opacity: 0; animation: rise 7s linear infinite; }}
    .spark {{ opacity: 0.25; animation: twinkle 2.6s ease-in-out infinite; }}
    .footer {{ animation: breathe 3.6s ease-in-out infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -420; }} }}
    @keyframes breathe {{ 50% {{ opacity: 0.62; }} }}
    @keyframes hit {{
      0%, 6% {{ opacity: 0.10; }}
      14% {{ opacity: 1; }}
      38% {{ opacity: 1; }}
      52%, 100% {{ opacity: 0.10; }}
    }}
    @keyframes bob {{ from {{ transform: translateY(-4px); }} to {{ transform: translateY(5px); }} }}
    @keyframes rise {{
      0% {{ transform: translateY(0); opacity: 0; }}
      15% {{ opacity: 0.9; }}
      100% {{ transform: translateY(-250px); opacity: 0; }}
    }}
    @keyframes twinkle {{
      0%, 100% {{ opacity: 0.2; transform: scale(0.7); }}
      50% {{ opacity: 1; transform: scale(1.15); }}
    }}
  </style>

  <g clip-path="url(#frame)">
    <rect width="1200" height="450" fill="url(#bgGrad)"/>
    <rect width="1200" height="450" fill="url(#hexPat)" opacity="{p["pattern_op"]}"/>
    <ellipse class="aura" cx="600" cy="205" rx="530" ry="255" fill="url(#aura)"/>

    <!-- drifting energy wisps -->
    <path class="flow" stroke-width="2.6" d="M-40 360 C180 270 300 430 520 350 S900 240 1240 330"/>
    <path class="flow f2" stroke-width="1.6" d="M-40 110 C200 190 340 30 600 80 S980 190 1240 90"/>
    <path class="flow f3" stroke-width="1.2" d="M-40 392 C260 450 420 320 700 380 S1040 420 1240 270"/>

    <!-- magic circle (rotating) -->
    <g transform="translate(600 200)">
      <g opacity="{p["ring_op"]}">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="38s" repeatCount="indefinite"/>
        <circle r="180" fill="none" stroke="{p["ring"]}" stroke-width="2"/>
        <circle r="158" fill="none" stroke="{p["ring2"]}" stroke-width="1" stroke-dasharray="3 9"/>
        <g class="mono" fill="{p["ring2"]}" text-anchor="middle">
{chr(10).join(runes)}
        </g>
      </g>
      <g fill="none" stroke="{p["ring"]}" opacity="0.55">
        <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="26s" repeatCount="indefinite"/>
        <circle r="132" stroke-width="1.2"/>
        <circle r="74" stroke-width="0.9" stroke-dasharray="14 8"/>
        <path stroke-width="1.2" d="M0 -132 L114 66 L-114 66 Z M0 132 L-114 -66 L114 -66 Z"/>
      </g>
    </g>

    <ellipse cx="600" cy="205" rx="460" ry="128" fill="url(#shade)"/>

    <!-- rising embers -->
{embers}

    <!-- sparkles -->
{sparks}

    <!-- floating crown -->
{crown}

    <!-- name tiles: dim base + staggered glowing overlay -->
    <g class="serif">
{chr(10).join(tiles_dim)}
    </g>
    <g class="serif" filter="url(#tileGlow)">
{chr(10).join(tiles_bright)}
    </g>

    <!-- role -->
    <text class="sans" x="600" y="288" font-size="27" font-weight="600" fill="{p["role"]}" text-anchor="middle" letter-spacing="0.5">{ROLE}</text>

    <!-- tagline pill -->
    <rect x="357" y="306" width="486" height="42" rx="21" fill="{p["pill_bg"]}" stroke="{p["pill_stroke"]}" stroke-width="1.6"/>
    <text class="mono" x="600" y="333" font-size="15" font-weight="700" fill="{p["pill_text"]}" text-anchor="middle" letter-spacing="1.6">{PILL}</text>

    <!-- footer line -->
    <text class="mono footer" x="600" y="400" font-size="15" fill="{p["footer"]}" text-anchor="middle" letter-spacing="6">{FOOTER}</text>
  </g>
</svg>
'''


def make_divider() -> str:
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 44" width="1200" height="44" role="img" aria-label="Animated chaos magic divider">
  <defs>
    <linearGradient id="lineL" x1="0" y1="0" x2="600" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#d7143a" stop-opacity="0"/>
      <stop offset="0.75" stop-color="#ff2d55" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#ff8fa3" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="lineR" x1="600" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ff8fa3" stop-opacity="0.95"/>
      <stop offset="0.25" stop-color="#ff2d55" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#d7143a" stop-opacity="0"/>
    </linearGradient>
    <filter id="glow" x="-60%" y="-200%" width="220%" height="500%">
      <feDropShadow dx="0" dy="0" stdDeviation="5" flood-color="#ff2d55" flood-opacity="0.9"/>
    </filter>
    <filter id="soft" x="-60%" y="-200%" width="220%" height="500%">
      <feDropShadow dx="0" dy="0" stdDeviation="3" flood-color="#ff5c77" flood-opacity="0.8"/>
    </filter>
  </defs>
  <style>
    .pulse { animation: pulse 3s ease-in-out infinite; }
    .spin { animation: spin 14s linear infinite; transform-origin: 600px 22px; }
    @keyframes pulse { 0%,100% { opacity: .55; } 50% { opacity: 1; } }
    @keyframes spin { to { transform: rotate(360deg); } }
  </style>
  <line x1="20" y1="22" x2="560" y2="22" stroke="url(#lineL)" stroke-width="2" stroke-linecap="round"/>
  <line x1="640" y1="22" x2="1180" y2="22" stroke="url(#lineR)" stroke-width="2" stroke-linecap="round"/>

  <!-- travelling sparks on the lines -->
  <g filter="url(#soft)">
    <circle r="3" cy="22" fill="#ffd6e0">
      <animate attributeName="cx" values="120;560;120" dur="7s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;1;0" dur="7s" repeatCount="indefinite"/>
    </circle>
    <circle r="3" cy="22" fill="#ffd6e0">
      <animate attributeName="cx" values="1080;640;1080" dur="7s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;1;0" dur="7s" repeatCount="indefinite"/>
    </circle>
  </g>

  <!-- centre sigil -->
  <g transform="translate(600 22)" filter="url(#glow)">
    <g class="spin">
      <polygon points="0,-15 13,-7.5 13,7.5 0,15 -13,7.5 -13,-7.5" fill="#1a0610" stroke="#ff5c77" stroke-width="1.8"/>
      <polygon points="0,-9 7.8,-4.5 7.8,4.5 0,9 -7.8,4.5 -7.8,-4.5" fill="none" stroke="#ff8fa3" stroke-width="1.2" opacity=".8"/>
    </g>
    <path class="pulse" d="M0 -18 L0 -11 M0 18 L0 11 M-20 0 L-13 0 M20 0 L13 0" stroke="#ffd6e0" stroke-width="1.6" stroke-linecap="round"/>
    <circle r="3" fill="#ffd6e0" class="pulse"/>
  </g>
  <circle cx="570" cy="22" r="2.2" fill="#ff8fa3" class="pulse"/>
  <circle cx="630" cy="22" r="2.2" fill="#ff8fa3" class="pulse" style="animation-delay:.4s"/>
  <circle cx="548" cy="22" r="1.5" fill="#ff5c77" class="pulse" style="animation-delay:.8s"/>
  <circle cx="652" cy="22" r="1.5" fill="#ff5c77" class="pulse" style="animation-delay:1.2s"/>
</svg>
'''


(ASSETS / "hero.svg").write_text(make_hero(DARK), encoding="utf-8")
(ASSETS / "hero-light.svg").write_text(make_hero(LIGHT), encoding="utf-8")
(ASSETS / "divider.svg").write_text(make_divider(), encoding="utf-8")
print("Wrote assets/hero.svg, assets/hero-light.svg, assets/divider.svg")
