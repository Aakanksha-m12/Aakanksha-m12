#!/usr/bin/env python3
"""Original 'Scarlet Sorceress' silhouette art for Scarlet OS (420 x 440).

A stylised back-view sorceress: long auburn waves, glowing tiara, high-collared
crimson cloak, both hands raised and wreathed in hex sigils in front of a
crimson moon. Hand-built SVG only - no external images or fonts.
"""

from __future__ import annotations

from hud_common import (
    BLUSH, HOT, MUTED, ROSE, SCARLET, diamond, hexagon, tick_marks, window, write_svg,
)

W, H = 420, 440
ART_X, ART_Y, ART_W, ART_H = 16, 58, 388, 330

MOON_X, MOON_Y = 194, 126
LEFT_HAND = (67, 133)
RIGHT_HAND = (317, 133)

CROWN = (
    "M86 112 C100 128 118 146 132 166 C136 136 142 108 150 88 "
    "C160 112 170 148 176 172 C182 140 188 94 194 50 "
    "C200 94 206 140 212 172 C218 148 228 112 238 88 "
    "C246 108 252 136 256 166 C270 148 288 128 302 112 "
    "C312 148 306 190 286 208 C250 216 138 216 102 208 "
    "C80 190 76 148 86 112 Z"
)


def star4(cx: float, cy: float, r: float, fill: str, opacity: float = 0.9) -> str:
    k = r * 0.16
    return (
        f'<path d="M{cx} {cy - r} Q{cx + k} {cy - k} {cx + r} {cy} '
        f'Q{cx + k} {cy + k} {cx} {cy + r} Q{cx - k} {cy + k} {cx - r} {cy} '
        f'Q{cx - k} {cy - k} {cx} {cy - r} Z" fill="{fill}" opacity="{opacity}"/>'
    )


def extra_defs() -> str:
    lx, ly = LEFT_HAND
    rx, ry = RIGHT_HAND
    return f"""
    <clipPath id="artClip"><rect x="{ART_X}" y="{ART_Y}" width="{ART_W}" height="{ART_H}" rx="12"/></clipPath>

    <radialGradient id="artBg" cx="{MOON_X}" cy="{MOON_Y + 10}" r="260" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#4A0D1E"/>
      <stop offset="0.45" stop-color="#240812"/>
      <stop offset="0.82" stop-color="#0E040B"/>
      <stop offset="1" stop-color="#060206"/>
    </radialGradient>
    <radialGradient id="moonGrad" cx="0.5" cy="0.42" r="0.62">
      <stop offset="0" stop-color="#FFE3EA" stop-opacity="0.98"/>
      <stop offset="0.32" stop-color="#FF7A92" stop-opacity="0.92"/>
      <stop offset="0.68" stop-color="#D7143A" stop-opacity="0.72"/>
      <stop offset="0.9" stop-color="#7C0D24" stop-opacity="0.42"/>
      <stop offset="1" stop-color="#4A0D1E" stop-opacity="0.2"/>
    </radialGradient>
    <radialGradient id="handHalo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#FFE3EA" stop-opacity="0.8"/>
      <stop offset="0.4" stop-color="#FF5C77" stop-opacity="0.45"/>
      <stop offset="1" stop-color="#FF2D55" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hairBase" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#4A120F"/>
      <stop offset="0.55" stop-color="#26090A"/>
      <stop offset="1" stop-color="#140406"/>
    </linearGradient>
    <linearGradient id="hairLock" x1="0.1" y1="0" x2="0.5" y2="1">
      <stop offset="0" stop-color="#B73A25"/>
      <stop offset="0.3" stop-color="#7C2118"/>
      <stop offset="0.68" stop-color="#41100D"/>
      <stop offset="1" stop-color="#180407"/>
    </linearGradient>
    <linearGradient id="hairLockR" x1="0.9" y1="0" x2="0.5" y2="1">
      <stop offset="0" stop-color="#9E2C1D"/>
      <stop offset="0.35" stop-color="#641713"/>
      <stop offset="0.72" stop-color="#350C0C"/>
      <stop offset="1" stop-color="#160407"/>
    </linearGradient>
    <linearGradient id="sleeveGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7E1630"/>
      <stop offset="0.55" stop-color="#450B1A"/>
      <stop offset="1" stop-color="#1C0409"/>
    </linearGradient>
    <linearGradient id="cloakGrad" x1="0.15" y1="0" x2="0.85" y2="1">
      <stop offset="0" stop-color="#8C122E"/>
      <stop offset="0.4" stop-color="#5E0E22"/>
      <stop offset="0.78" stop-color="#330812"/>
      <stop offset="1" stop-color="#1A0409"/>
    </linearGradient>
    <linearGradient id="collarGrad" x1="0" y1="0" x2="0.8" y2="1">
      <stop offset="0" stop-color="#C41B3A"/>
      <stop offset="0.55" stop-color="#8B1028"/>
      <stop offset="1" stop-color="#450814"/>
    </linearGradient>
    <linearGradient id="tiaraGrad" x1="0.1" y1="0" x2="0.85" y2="1">
      <stop offset="0" stop-color="#FFF7F9"/>
      <stop offset="0.3" stop-color="#FFD6E0"/>
      <stop offset="0.58" stop-color="#FF8FA3"/>
      <stop offset="0.82" stop-color="#FF3B5C"/>
      <stop offset="1" stop-color="#A50F31"/>
    </linearGradient>
    <linearGradient id="skinGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFE9DE"/>
      <stop offset="0.5" stop-color="#F0AE9E"/>
      <stop offset="1" stop-color="#B26A67"/>
    </linearGradient>
    <radialGradient id="gemGrad" cx="0.4" cy="0.32" r="0.72">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="0.5" stop-color="#FFC2CE"/>
      <stop offset="1" stop-color="#FF3B5C"/>
    </radialGradient>
    <radialGradient id="vignette" cx="0.5" cy="0.46" r="0.76">
      <stop offset="0.62" stop-color="#000000" stop-opacity="0"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0.55"/>
    </radialGradient>

    <filter id="bigGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="14"/>
    </filter>
    <filter id="softGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="4"/>
    </filter>
    <filter id="tiaraGlow" x="-50%" y="-80%" width="200%" height="260%">
      <feDropShadow dx="0" dy="0" stdDeviation="1.6" flood-color="#FF2D55" flood-opacity="0.9"/>
    </filter>
    <filter id="sigilGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feDropShadow dx="0" dy="0" stdDeviation="1.6" flood-color="#FF2D55" flood-opacity="0.85"/>
    </filter>

    <!-- fingertip-up open hand, wrist near local (0, 18) -->
    <g id="hand">
      <path d="M-7 4 C-10 -6 -11 -12 -11.5 -16 M-2.5 2 C-3.5 -8 -3.8 -16 -3.4 -23 M2.5 2 C3.5 -8 3.8 -17 3.4 -24 M7 4 C9.5 -4 10.8 -11 11.2 -16"
            fill="none" stroke="url(#skinGrad)" stroke-width="4.3" stroke-linecap="round"/>
      <path d="M-8 12 C-13 10 -16 5 -17 0" fill="none" stroke="url(#skinGrad)" stroke-width="4.1" stroke-linecap="round"/>
      <ellipse cx="0" cy="8" rx="10.2" ry="11.4" fill="url(#skinGrad)"/>
      <path d="M-8 5 C-3 1 3 1 8 5" fill="none" stroke="#FFE3EA" stroke-width="1" opacity="0.4" stroke-linecap="round"/>
      <path d="M-11 -2 C-7 2 7 2 11 -2" fill="none" stroke="#8E3F42" stroke-width="0.9" opacity="0.4" stroke-linecap="round"/>
    </g>

    <!-- rotating hex sigil worn by each hand -->
    <g id="handSigil">
      <circle r="27" fill="none" stroke="{SCARLET}" stroke-width="1.1" opacity="0.85"/>
      <circle r="21" fill="none" stroke="{HOT}" stroke-width="1" stroke-dasharray="2 6" opacity="0.75"/>
      {hexagon(0, 0, 24, fill="none", stroke=ROSE, stroke_width="1.1", opacity="0.8")}
      {hexagon(0, 0, 13, fill="none", stroke=BLUSH, stroke_width="1", opacity="0.75")}
      {diamond(0, 0, 4.2, fill="#FFFFFF", opacity="0.95")}
      {diamond(0, -27, 3, fill=ROSE)}
      {diamond(0, 27, 3, fill=ROSE)}
      {diamond(-27, 0, 3, fill=HOT)}
      {diamond(27, 0, 3, fill=HOT)}
    </g>
    """


def extra_style() -> str:
    return """
    .flow { stroke-dasharray: 18 150; animation: flowDash 4.6s linear infinite; }
    .flow2 { stroke-dasharray: 14 140; animation: flowDash 6.2s linear infinite reverse; }
    .pulseRing { animation: sigilBreathe 5.4s ease-in-out infinite; }
    @keyframes flowDash { to { stroke-dashoffset: -168; } }
    @keyframes sigilBreathe {
      0%, 100% { opacity: 0.78; }
      50% { opacity: 1; }
    }
"""


def spark(cx: float, cy: float, r: float, delay: float) -> str:
    return f"""
    <g transform="translate({cx} {cy})">
      <g class="float" style="animation-delay:{delay}s">
        <circle r="{r * 2.2:.1f}" fill="{SCARLET}" opacity="0.2" filter="url(#softGlow)"/>
        {hexagon(0, 0, r, fill="#FF2D55", fill_opacity="0.12", stroke=HOT, stroke_width="1.3")}
        {hexagon(0, 0, r * 0.46 + 1.4, fill=BLUSH, opacity="0.92")}
      </g>
    </g>"""


def sigil_at(cx: float, cy: float, scale: float, duration: str) -> str:
    return f"""
    <circle cx="{cx}" cy="{cy}" r="{34 * scale:.1f}" fill="url(#handHalo)" class="pulseRing"/>
    <g transform="translate({cx} {cy}) scale({scale})">
      <g class="spin" style="animation-duration:{duration}">
        <use href="#handSigil" filter="url(#sigilGlow)"/>
      </g>
    </g>"""


def artwork() -> str:
    lx, ly = LEFT_HAND
    rx, ry = RIGHT_HAND

    halo = f"""
    <circle cx="{MOON_X}" cy="{MOON_Y}" r="150" fill="{SCARLET}" opacity="0.34" filter="url(#bigGlow)"/>
    <circle cx="{MOON_X}" cy="{MOON_Y}" r="82" fill="url(#moonGrad)"/>
    <g class="spin" style="animation-duration:110s" opacity="0.9">
      <g transform="translate({MOON_X} {MOON_Y})">
        <circle r="104" fill="none" stroke="{SCARLET}" stroke-width="1.2" opacity="0.62"/>
        <circle r="94" fill="none" stroke="{ROSE}" stroke-width="1" stroke-dasharray="2 9" opacity="0.55"/>
        {tick_marks(0, 0, 106, 114, 24, stroke=ROSE, stroke_width="1.2", opacity="0.6")}
      </g>
    </g>
    <g class="spin rev" style="animation-duration:80s" opacity="0.5">
      <g transform="translate({MOON_X} {MOON_Y})">
        <polygon points="0,-92 80,46 -80,46" fill="none" stroke="{HOT}" stroke-width="1"/>
        <polygon points="0,92 80,-46 -80,-46" fill="none" stroke="{HOT}" stroke-width="1"/>
      </g>
    </g>"""

    ribbons = f"""
    <g fill="none" stroke-linecap="round">
      <path d="M54 108 C28 82 26 44 54 22" stroke="{SCARLET}" stroke-width="7" opacity="0.22" filter="url(#softGlow)"/>
      <path d="M54 108 C28 82 26 44 54 22" stroke="{ROSE}" stroke-width="2" opacity="0.8"/>
      <path class="flow" d="M54 108 C28 82 26 44 54 22" stroke="#FFF1F4" stroke-width="1.1" opacity="0.9"/>

      <path d="M334 108 C360 82 362 44 334 22" stroke="{SCARLET}" stroke-width="7" opacity="0.22" filter="url(#softGlow)"/>
      <path d="M334 108 C360 82 362 44 334 22" stroke="{ROSE}" stroke-width="2" opacity="0.8"/>
      <path class="flow2" d="M334 108 C360 82 362 44 334 22" stroke="#FFF1F4" stroke-width="1.1" opacity="0.9"/>

      <path d="M38 238 C20 272 34 304 78 324" stroke="{SCARLET}" stroke-width="7" opacity="0.2" filter="url(#softGlow)"/>
      <path d="M38 238 C20 272 34 304 78 324" stroke="{HOT}" stroke-width="1.8" opacity="0.72"/>
      <path class="flow2" d="M38 238 C20 272 34 304 78 324" stroke="#FFF1F4" stroke-width="1" opacity="0.85"/>

      <path d="M350 238 C368 272 354 304 310 324" stroke="{SCARLET}" stroke-width="7" opacity="0.2" filter="url(#softGlow)"/>
      <path d="M350 238 C368 272 354 304 310 324" stroke="{HOT}" stroke-width="1.8" opacity="0.72"/>
      <path class="flow" d="M350 238 C368 272 354 304 310 324" stroke="#FFF1F4" stroke-width="1" opacity="0.85"/>
    </g>"""

    arms = f"""
    <!-- raised arms: dark sleeves with lit cuffs -->
    <g fill="none" stroke-linecap="round">
      <path d="M148 214 C124 216 104 212 95 198 C88 186 82 164 72 146" stroke="#2A0810" stroke-width="30"/>
      <path d="M148 214 C124 216 104 212 95 198 C88 186 82 164 72 146" stroke="url(#sleeveGrad)" stroke-width="24.5"/>
      <path d="M142 205 C122 206 108 202 100 191 C94 181 89 166 82 152" stroke="{ROSE}" stroke-width="1.9" opacity="0.62"/>
      <path d="M240 214 C264 216 284 212 293 198 C300 186 306 164 316 146" stroke="#2A0810" stroke-width="30"/>
      <path d="M240 214 C264 216 284 212 293 198 C300 186 306 164 316 146" stroke="url(#sleeveGrad)" stroke-width="24.5"/>
      <path d="M246 205 C266 206 280 202 288 191 C294 181 299 166 306 152" stroke="{ROSE}" stroke-width="1.9" opacity="0.62"/>
    </g>
    <!-- rose-gold cuffs -->
    <path d="M75 157 L89 149" stroke="{ROSE}" stroke-width="5.2" stroke-linecap="round"/>
    <path d="M313 157 L299 149" stroke="{ROSE}" stroke-width="5.2" stroke-linecap="round"/>
    <circle cx="82" cy="153" r="2.4" fill="{BLUSH}"/>
    <circle cx="306" cy="153" r="2.4" fill="{BLUSH}"/>

    <!-- open hands -->
    <use href="#hand" transform="translate({lx} 142) rotate(-20) scale(0.96)"/>
    <use href="#hand" transform="translate({rx} 142) rotate(20) scale(0.96)"/>
    {sigil_at(lx - 2, ly + 2, 1.02, "26s")}
    {sigil_at(rx + 2, ry + 2, 1.02, "30s")}
    """

    cloak = f"""
    <!-- high collar wings behind the shoulders -->
    <path d="M162 198 C143 190 126 172 122 146 C134 156 148 164 156 170 C162 178 168 186 172 194 Z"
          fill="url(#collarGrad)" stroke="{ROSE}" stroke-width="0.9" stroke-opacity="0.55" stroke-linejoin="round"/>
    <path d="M226 198 C245 190 262 172 266 146 C254 156 240 164 232 170 C226 178 220 186 216 194 Z"
          fill="url(#collarGrad)" stroke="{ROSE}" stroke-width="0.9" stroke-opacity="0.55" stroke-linejoin="round"/>
    <path d="M128 156 C132 172 142 186 156 196" fill="none" stroke="{BLUSH}" stroke-width="1.1" opacity="0.5" stroke-linecap="round"/>
    <path d="M260 156 C256 172 246 186 232 196" fill="none" stroke="{BLUSH}" stroke-width="1.1" opacity="0.5" stroke-linecap="round"/>

    <!-- flowing cloak back -->
    <path d="M132 208 C116 202 100 204 86 214 C92 222 96 232 96 244 C88 274 80 302 74 332 L314 332 C306 300 298 272 290 244 C290 232 294 222 300 214 C286 204 270 202 256 208 C244 196 226 188 210 186 L178 186 C162 188 144 196 132 208 Z"
          fill="url(#cloakGrad)"/>
    <path d="M132 208 C116 202 100 204 86 214 C92 222 96 232 96 244" fill="none" stroke="{ROSE}" stroke-width="1.8" opacity="0.72" stroke-linecap="round"/>
    <path d="M256 208 C272 202 288 204 300 214 C294 222 290 232 290 244" fill="none" stroke="{ROSE}" stroke-width="1.8" opacity="0.72" stroke-linecap="round"/>
    <path d="M132 208 C144 196 162 188 178 186 M256 208 C244 196 226 188 210 186" fill="none" stroke="{HOT}" stroke-width="1.2" opacity="0.4" stroke-linecap="round"/>

    <!-- lit fold on the stage-left side -->
    <path d="M160 214 C150 244 142 284 138 332 L160 332 C162 288 170 248 180 214 Z" fill="#9A1733" opacity="0.28"/>
    <path d="M118 250 C110 276 104 304 100 332 M270 250 C278 276 284 304 288 332 M150 240 C144 268 140 300 140 332 M238 240 C244 268 248 300 248 332 M194 266 V332"
          fill="none" stroke="#3D0713" stroke-width="1.4" opacity="0.6" stroke-linecap="round"/>

    <!-- back filigree + gem -->
    <path d="M158 220 C172 230 184 238 194 240 M230 220 C216 230 204 238 194 240" fill="none" stroke="{ROSE}" stroke-width="1.2" opacity="0.62" stroke-linecap="round"/>
    {diamond(194, 244, 7.4, fill="url(#gemGrad)", stroke=BLUSH, stroke_width="1")}
    {diamond(194, 228, 3.6, fill=ROSE, opacity="0.9")}
    """

    hair = f"""
    <!-- hair base -->
    <path d="M194 92 C170 92 155 112 155 138 C155 164 148 190 146 222 L146 306 L242 306 L242 222 C240 190 233 164 233 138 C233 112 218 92 194 92 Z" fill="url(#hairBase)"/>

    <!-- five flowing locks (left outer to right outer) -->
    <path d="M184 100 C160 108 150 132 154 158 C158 182 136 204 132 232 C128 258 146 280 118 314 C142 306 158 288 160 262 C162 238 174 216 174 190 C174 160 176 128 192 104 Z" fill="url(#hairLock)"/>
    <path d="M190 102 C174 122 172 152 171 180 C170 208 154 230 156 258 C158 282 148 304 140 320 C158 312 172 294 176 270 C180 246 186 224 187 194 C188 164 190 134 198 106 Z" fill="url(#hairLock)"/>
    <path d="M194 100 C184 122 186 154 188 182 C190 212 178 242 184 272 C188 294 192 310 196 326 C200 310 206 292 202 268 C198 240 208 212 203 184 C200 154 204 124 194 100 Z" fill="url(#hairLock)"/>
    <path d="M198 102 C214 122 216 152 217 180 C218 208 234 230 232 260 C230 284 240 304 248 320 C230 312 216 294 212 270 C208 246 202 224 201 194 C200 164 198 134 190 106 Z" fill="url(#hairLockR)"/>
    <path d="M204 100 C228 108 238 132 234 158 C230 182 252 204 254 232 C258 258 242 280 268 314 C246 306 230 288 228 262 C226 238 214 216 214 190 C214 160 212 128 196 104 Z" fill="url(#hairLockR)"/>

    <!-- crown-of-head sheen + strand glints -->
    <path d="M164 118 C168 104 180 96 194 96 C208 96 220 104 224 118" fill="none" stroke="#C2462D" stroke-width="1.6" opacity="0.5" stroke-linecap="round"/>
    <g fill="none" stroke-linecap="round">
      <path d="M170 114 C160 136 158 160 152 182" stroke="#E8754F" stroke-width="1.3" opacity="0.45"/>
      <path d="M182 118 C176 142 174 168 168 192" stroke="#F08A62" stroke-width="1.1" opacity="0.35"/>
      <path d="M194 114 C190 142 192 170 190 198" stroke="#E8754F" stroke-width="1.3" opacity="0.4"/>
      <path d="M212 118 C220 142 220 168 226 192" stroke="#F08A62" stroke-width="1.1" opacity="0.32"/>
      <path d="M224 112 C234 134 234 160 242 182" stroke="#E8754F" stroke-width="1.3" opacity="0.45"/>
      <path d="M156 200 C146 232 146 262 140 288" stroke="#C2462D" stroke-width="1.2" opacity="0.35"/>
      <path d="M232 200 C244 232 242 264 250 288" stroke="#C2462D" stroke-width="1.2" opacity="0.32"/>
    </g>
    <!-- rim light from the moon -->
    <path d="M166 102 C154 114 153 134 154 152 C155 166 152 178 148 190" fill="none" stroke="{ROSE}" stroke-width="1.7" opacity="0.66" stroke-linecap="round"/>
    <path d="M222 102 C234 114 235 134 234 152 C233 166 236 178 240 190" fill="none" stroke="{HOT}" stroke-width="1.4" opacity="0.5" stroke-linecap="round"/>
    """

    tiara = f"""
    <g filter="url(#tiaraGlow)" transform="translate(194 86) scale(0.35) translate(-194 -133)">
      <path d="{CROWN}" fill="url(#tiaraGrad)" stroke="{BLUSH}" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M104 190 C144 203 244 203 284 190 L279 205 C244 217 144 217 109 205 Z" fill="#FFB3C1" stroke="#FFF7F9" stroke-width="1.6" stroke-linejoin="round"/>
      {diamond(194, 116, 10, fill="url(#gemGrad)", stroke="#FFF7F9", stroke_width="1.6")}
      {diamond(150, 124, 5.4, fill="#FFF4F6")}
      {diamond(238, 124, 5.4, fill="#FFF4F6")}
    </g>
    {star4(194, 50, 7.5, "#FFFFFF", 0.95)}
    {star4(194, 50, 2.8, "#FFE8ED", 0.95)}
    """

    sparks = [
        spark(38, 178, 9, -0.5), spark(352, 176, 9, -2.3), spark(112, 68, 6.5, -3.5),
        spark(278, 66, 6.5, -1.2), spark(28, 94, 5, -4.0), spark(360, 86, 5, -2.8),
        spark(44, 288, 6, -1.7), spark(346, 292, 6, -3.1),
    ]
    stars = [
        star4(98, 98, 7, "#FFE8ED", 0.85), star4(292, 94, 7, "#FFE8ED", 0.85),
        star4(52, 140, 4.6, BLUSH, 0.8), star4(336, 140, 4.6, BLUSH, 0.8),
        star4(160, 46, 4.6, BLUSH, 0.75), star4(232, 44, 5.4, BLUSH, 0.8),
        star4(70, 206, 3.6, ROSE, 0.7), star4(322, 208, 3.6, ROSE, 0.7),
    ]
    embers = [
        (28, 326, 2.0, -0.4), (60, 328, 1.5, -2.2), (108, 326, 2.1, -4.1), (160, 326, 1.6, -1.3),
        (232, 326, 1.8, -3.4), (288, 328, 1.5, -5.2), (336, 326, 2.0, -0.9), (364, 326, 1.3, -3.7),
    ]
    ember_svg = "".join(
        f'<circle class="ember" style="animation-delay:{d}s" cx="{x}" cy="{y}" r="{r}" fill="{BLUSH}"/>'
        for x, y, r, d in embers
    )

    return f"""
    <g clip-path="url(#artClip)">
      <rect x="{ART_X}" y="{ART_Y}" width="{ART_W}" height="{ART_H}" fill="url(#artBg)"/>
      <g transform="translate({ART_X} {ART_Y})">
        {halo}
        {ribbons}
        {arms}
        {cloak}
        {hair}
        {tiara}
        {''.join(sparks)}
        {''.join(stars)}
        {ember_svg}
      </g>
      <rect x="{ART_X}" y="{ART_Y}" width="{ART_W}" height="{ART_H}" fill="url(#vignette)"/>
    </g>

    <g fill="none" stroke="{ROSE}" stroke-width="1.6" opacity="0.8" stroke-linecap="round">
      <path d="M26 76V68h8"/><path d="M386 68h8v8"/><path d="M26 370v8h8"/><path d="M386 378h8v-8"/>
    </g>
    {diamond(108, 414, 3, fill=ROSE)}
    <text x="210" y="418" text-anchor="middle" class="mono" font-size="12.8" letter-spacing="2.4" fill="{MUTED}">SCARLET SORCERESS</text>
    {diamond(312, 414, 3, fill=ROSE)}
    """


def build() -> str:
    desc = (
        "Original silhouette art of a Scarlet Sorceress seen from behind: long auburn waves, a "
        "glowing rose-gold tiara, a high-collared crimson cloak and both hands raised inside "
        "turning hex sigils, framed by a crimson moon and scarlet energy ribbons."
    )
    return window(
        W, H,
        "Scarlet Sorceress — original silhouette art",
        desc,
        "SIGIL.SVG",
        "ART_01",
        extra_defs(), extra_style(), artwork(),
        glow=(0.5, 0.26, 0.28),
    )


if __name__ == "__main__":
    print(write_svg("avatar-frame.svg", build()))
