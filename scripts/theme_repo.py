#!/usr/bin/env python3
"""
Neo-Pharaonic Cyber-Cartouche — Unified Repository Theme Generator for Bassel1000.

Generates self-contained dual-theme (dark Obsidian & Gold / light Papyrus & Bronze)
SVG assets for any GitHub repository:
  - .github/assets/banner-dark.svg & banner-light.svg       (clean project-name-only animated Cyber-Cartouche)
  - .github/assets/plaque-dark.svg & plaque-light.svg       (bordered inscription frame)
  - .github/assets/sec-<slug>-dark.svg & sec-<slug>-light.svg (bordered section headers)
  - .github/assets/footer-dark.svg & footer-light.svg       (animated Pharaonic Horizon motion footer)

Usage:
  python neo_pharaonic_theme.py \
      --title "PHOENIX ROBOT" \
      --inscription "Autonomous AI fire-seeking, hazard assessment, and precision suppression mobile robot." \
      --sections "overview:I:Overview" "architecture:II:System Architecture" \
      --out-dir "./.github/assets"
"""

from __future__ import annotations

import argparse
import textwrap
from html import escape
from pathlib import Path
from urllib.parse import quote


def _pick_title_font_size(title: str) -> tuple[float, float]:
    """Return (font_size, letter_spacing) so any title fits cleanly inside the cartouche."""
    n = len(title)
    if n <= 12:
        return 34, 7.0
    if n <= 16:
        return 30, 5.8
    if n <= 22:
        return 24, 4.2
    if n <= 28:
        return 20, 3.0
    if n <= 36:
        return 17, 2.0
    return 14.5, 1.4


def render_banner_dark(title: str) -> str:
    t_esc = escape(title.upper())
    t_size, t_track = _pick_title_font_size(title)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 200" width="900" height="200" role="img" aria-label="{t_esc} — Neo-Pharaonic Cyber-Cartouche">
  <defs>
    <linearGradient id="bgDark" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#07080c"/>
      <stop offset="50%" stop-color="#0d1017"/>
      <stop offset="100%" stop-color="#090b10"/>
    </linearGradient>
    <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#9e7624"/>
      <stop offset="30%" stop-color="#e5be62"/>
      <stop offset="50%" stop-color="#f7df9c"/>
      <stop offset="70%" stop-color="#d4a843"/>
      <stop offset="100%" stop-color="#8c671d"/>
    </linearGradient>
    <linearGradient id="goldFade" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#d4a843" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#d4a843" stop-opacity="0.02"/>
    </linearGradient>
    <radialGradient id="sunGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#d4a843" stop-opacity="0.20"/>
      <stop offset="65%" stop-color="#d4a843" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#07080c" stop-opacity="0"/>
    </radialGradient>
    <style>
      .title {{ font-family: Georgia, 'Times New Roman', serif; font-weight: 700; font-size: {t_size}px; letter-spacing: {t_track}px; fill: url(#goldGrad); }}
      .pulse {{ animation: pulseGlow 3.2s ease-in-out infinite; }}
      .pulseDelay {{ animation: pulseGlow 3.2s ease-in-out 1.6s infinite; }}
      .trace {{ stroke-dasharray: 8 160; animation: flow 5s linear infinite; }}
      .traceRev {{ stroke-dasharray: 8 160; animation: flowRev 5s linear infinite; }}
      @keyframes pulseGlow {{
        0%, 100% {{ opacity: 0.35; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes flow {{
        0% {{ stroke-dashoffset: 168; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes flowRev {{
        0% {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 168; }}
      }}
    </style>
  </defs>

  <!-- Base Obsidian Canvas -->
  <rect width="900" height="200" rx="16" fill="url(#bgDark)" stroke="#3a2f1d" stroke-width="1.5"/>

  <!-- Subtle Horizon Pyramid Geometry -->
  <polygon points="450,16 575,198 325,198" fill="url(#goldFade)" opacity="0.22"/>
  <polygon points="195,95 290,198 100,198" fill="url(#goldFade)" opacity="0.13"/>
  <polygon points="705,95 800,198 610,198" fill="url(#goldFade)" opacity="0.13"/>
  <circle cx="450" cy="100" r="140" fill="url(#sunGlow)"/>

  <!-- Subtle Grid Lines -->
  <g stroke="#d4a843" stroke-opacity="0.06" stroke-width="1">
    <line x1="0" y1="50" x2="900" y2="50"/>
    <line x1="0" y1="150" x2="900" y2="150"/>
    <line x1="130" y1="0" x2="130" y2="200"/>
    <line x1="770" y1="0" x2="770" y2="200"/>
  </g>

  <!-- Left Circuit Wing -->
  <g fill="none" stroke="#d4a843" stroke-width="1.2" stroke-opacity="0.35">
    <path d="M 34 100 L 98 100 L 118 82 L 160 82"/>
    <path d="M 54 70 L 94 70 L 110 56 L 164 56"/>
    <path d="M 54 130 L 94 130 L 110 144 L 164 144"/>
  </g>
  <g fill="none" stroke="#f7df9c" stroke-width="1.8" stroke-linecap="round">
    <path class="trace" d="M 34 100 L 98 100 L 118 82 L 160 82"/>
    <path class="traceRev" d="M 54 130 L 94 130 L 110 144 L 164 144"/>
  </g>
  <circle class="pulse" cx="34" cy="100" r="3.2" fill="#f7df9c"/>
  <circle class="pulseDelay" cx="54" cy="70" r="2.6" fill="#d4a843"/>
  <circle class="pulse" cx="54" cy="130" r="2.6" fill="#d4a843"/>

  <!-- Right Circuit Wing -->
  <g fill="none" stroke="#d4a843" stroke-width="1.2" stroke-opacity="0.35">
    <path d="M 866 100 L 802 100 L 782 82 L 740 82"/>
    <path d="M 846 70 L 806 70 L 790 56 L 736 56"/>
    <path d="M 846 130 L 806 130 L 790 144 L 736 144"/>
  </g>
  <g fill="none" stroke="#f7df9c" stroke-width="1.8" stroke-linecap="round">
    <path class="trace" d="M 866 100 L 802 100 L 782 82 L 740 82"/>
    <path class="traceRev" d="M 846 130 L 806 130 L 790 144 L 736 144"/>
  </g>
  <circle class="pulseDelay" cx="866" cy="100" r="3.2" fill="#f7df9c"/>
  <circle class="pulse" cx="846" cy="70" r="2.6" fill="#d4a843"/>
  <circle class="pulseDelay" cx="846" cy="130" r="2.6" fill="#d4a843"/>

  <!-- Central Cyber-Cartouche Frame -->
  <rect x="160" y="32" width="580" height="136" rx="68" fill="#090b10" fill-opacity="0.90" stroke="url(#goldGrad)" stroke-width="2"/>
  <rect x="168" y="40" width="564" height="120" rx="60" fill="none" stroke="#d4a843" stroke-opacity="0.32" stroke-width="1" stroke-dasharray="4 4"/>
  <line x1="748" y1="64" x2="748" y2="136" stroke="url(#goldGrad)" stroke-width="3" stroke-linecap="round"/>
  <line x1="152" y1="64" x2="152" y2="136" stroke="url(#goldGrad)" stroke-width="3" stroke-linecap="round"/>

  <!-- Subtle Top & Bottom Diamond Ornaments -->
  <polygon points="450,53 455,59 450,65 445,59" fill="#d4a843"/>
  <line x1="365" y1="59" x2="438" y2="59" stroke="#d4a843" stroke-opacity="0.38" stroke-width="1"/>
  <line x1="462" y1="59" x2="535" y2="59" stroke="#d4a843" stroke-opacity="0.38" stroke-width="1"/>

  <polygon points="450,135 454,140 450,145 446,140" fill="#d4a843" opacity="0.75"/>
  <line x1="385" y1="140" x2="440" y2="140" stroke="#d4a843" stroke-opacity="0.30" stroke-width="1"/>
  <line x1="460" y1="140" x2="515" y2="140" stroke="#d4a843" stroke-opacity="0.30" stroke-width="1"/>

  <!-- Clean Project Title Only -->
  <text x="450" y="110" text-anchor="middle" class="title">{t_esc}</text>

  <!-- Corner Brackets -->
  <g stroke="#d4a843" stroke-opacity="0.6" stroke-width="1.5" fill="none">
    <path d="M 16 32 L 16 16 L 32 16"/>
    <path d="M 868 16 L 884 16 L 884 32"/>
    <path d="M 16 168 L 16 184 L 32 184"/>
    <path d="M 868 184 L 884 184 L 884 168"/>
  </g>
</svg>
"""


def render_banner_light(title: str) -> str:
    t_esc = escape(title.upper())
    t_size, t_track = _pick_title_font_size(title)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 200" width="900" height="200" role="img" aria-label="{t_esc} — Neo-Pharaonic Cyber-Cartouche">
  <defs>
    <linearGradient id="bgLight" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fbf8f1"/>
      <stop offset="50%" stop-color="#f6f1e7"/>
      <stop offset="100%" stop-color="#efe6d5"/>
    </linearGradient>
    <linearGradient id="bronzeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7c5208"/>
      <stop offset="30%" stop-color="#b88214"/>
      <stop offset="50%" stop-color="#d49b24"/>
      <stop offset="70%" stop-color="#9e6d0e"/>
      <stop offset="100%" stop-color="#6e4806"/>
    </linearGradient>
    <linearGradient id="sandFade" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#b88214" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#b88214" stop-opacity="0.01"/>
    </linearGradient>
    <style>
      .title {{ font-family: Georgia, 'Times New Roman', serif; font-weight: 700; font-size: {t_size}px; letter-spacing: {t_track}px; fill: url(#bronzeGrad); }}
      .pulse {{ animation: pulseGlow 3.2s ease-in-out infinite; }}
      .pulseDelay {{ animation: pulseGlow 3.2s ease-in-out 1.6s infinite; }}
      .trace {{ stroke-dasharray: 8 160; animation: flow 5s linear infinite; }}
      .traceRev {{ stroke-dasharray: 8 160; animation: flowRev 5s linear infinite; }}
      @keyframes pulseGlow {{
        0%, 100% {{ opacity: 0.4; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes flow {{
        0% {{ stroke-dashoffset: 168; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes flowRev {{
        0% {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 168; }}
      }}
    </style>
  </defs>

  <!-- Base Papyrus Canvas -->
  <rect width="900" height="200" rx="16" fill="url(#bgLight)" stroke="#d9ccb4" stroke-width="1.5"/>

  <!-- Subtle Horizon Pyramid Geometry -->
  <polygon points="450,16 575,198 325,198" fill="url(#sandFade)"/>
  <polygon points="195,95 290,198 100,198" fill="url(#sandFade)" opacity="0.65"/>
  <polygon points="705,95 800,198 610,198" fill="url(#sandFade)" opacity="0.65"/>

  <!-- Subtle Grid Lines -->
  <g stroke="#9e6d0e" stroke-opacity="0.08" stroke-width="1">
    <line x1="0" y1="50" x2="900" y2="50"/>
    <line x1="0" y1="150" x2="900" y2="150"/>
    <line x1="130" y1="0" x2="130" y2="200"/>
    <line x1="770" y1="0" x2="770" y2="200"/>
  </g>

  <!-- Left Circuit Wing -->
  <g fill="none" stroke="#9e6d0e" stroke-width="1.2" stroke-opacity="0.38">
    <path d="M 34 100 L 98 100 L 118 82 L 160 82"/>
    <path d="M 54 70 L 94 70 L 110 56 L 164 56"/>
    <path d="M 54 130 L 94 130 L 110 144 L 164 144"/>
  </g>
  <g fill="none" stroke="#b88214" stroke-width="1.8" stroke-linecap="round">
    <path class="trace" d="M 34 100 L 98 100 L 118 82 L 160 82"/>
    <path class="traceRev" d="M 54 130 L 94 130 L 110 144 L 164 144"/>
  </g>
  <circle class="pulse" cx="34" cy="100" r="3.2" fill="#9e6d0e"/>
  <circle class="pulseDelay" cx="54" cy="70" r="2.6" fill="#b88214"/>
  <circle class="pulse" cx="54" cy="130" r="2.6" fill="#b88214"/>

  <!-- Right Circuit Wing -->
  <g fill="none" stroke="#9e6d0e" stroke-width="1.2" stroke-opacity="0.38">
    <path d="M 866 100 L 802 100 L 782 82 L 740 82"/>
    <path d="M 846 70 L 806 70 L 790 56 L 736 56"/>
    <path d="M 846 130 L 806 130 L 790 144 L 736 144"/>
  </g>
  <g fill="none" stroke="#b88214" stroke-width="1.8" stroke-linecap="round">
    <path class="trace" d="M 866 100 L 802 100 L 782 82 L 740 82"/>
    <path class="traceRev" d="M 846 130 L 806 130 L 790 144 L 736 144"/>
  </g>
  <circle class="pulseDelay" cx="866" cy="100" r="3.2" fill="#9e6d0e"/>
  <circle class="pulse" cx="846" cy="70" r="2.6" fill="#b88214"/>
  <circle class="pulseDelay" cx="846" cy="130" r="2.6" fill="#b88214"/>

  <!-- Central Cyber-Cartouche Frame -->
  <rect x="160" y="32" width="580" height="136" rx="68" fill="#fbf8f1" fill-opacity="0.94" stroke="url(#bronzeGrad)" stroke-width="2"/>
  <rect x="168" y="40" width="564" height="120" rx="60" fill="none" stroke="#b88214" stroke-opacity="0.35" stroke-width="1" stroke-dasharray="4 4"/>
  <line x1="748" y1="64" x2="748" y2="136" stroke="url(#bronzeGrad)" stroke-width="3" stroke-linecap="round"/>
  <line x1="152" y1="64" x2="152" y2="136" stroke="url(#bronzeGrad)" stroke-width="3" stroke-linecap="round"/>

  <!-- Subtle Top & Bottom Diamond Ornaments -->
  <polygon points="450,53 455,59 450,65 445,59" fill="#b88214"/>
  <line x1="365" y1="59" x2="438" y2="59" stroke="#b88214" stroke-opacity="0.35" stroke-width="1"/>
  <line x1="462" y1="59" x2="535" y2="59" stroke="#b88214" stroke-opacity="0.35" stroke-width="1"/>

  <polygon points="450,135 454,140 450,145 446,140" fill="#b88214" opacity="0.75"/>
  <line x1="385" y1="140" x2="440" y2="140" stroke="#b88214" stroke-opacity="0.30" stroke-width="1"/>
  <line x1="460" y1="140" x2="515" y2="140" stroke="#b88214" stroke-opacity="0.30" stroke-width="1"/>

  <!-- Clean Project Title Only -->
  <text x="450" y="110" text-anchor="middle" class="title">{t_esc}</text>

  <!-- Corner Brackets -->
  <g stroke="#b88214" stroke-opacity="0.6" stroke-width="1.5" fill="none">
    <path d="M 16 32 L 16 16 L 32 16"/>
    <path d="M 868 16 L 884 16 L 884 32"/>
    <path d="M 16 168 L 16 184 L 32 184"/>
    <path d="M 868 184 L 884 184 L 884 168"/>
  </g>
</svg>
"""


def render_plaque(text: str, dark: bool = True) -> str:
    """Render an animated Neo-Pharaonic bordered inscription plaque around 1-2 lines of text."""
    lines = textwrap.wrap(text.strip(), width=82)[:2]
    if not lines:
        lines = ["Engineered by Bassel Elbahnasy."]
    height = 76 if len(lines) == 2 else 62

    if dark:
        bg1, bg2 = "#0d1017", "#07080c"
        border, accent, hi, text_col, dash_op = "#3a2f1d", "#d4a843", "#f7df9c", "#e7e5e4", "0.28"
        grad_stops = (
            '<stop offset="0%" stop-color="#8c671d" stop-opacity="0.25"/>'
            '<stop offset="50%" stop-color="#f7df9c" stop-opacity="0.95"/>'
            '<stop offset="100%" stop-color="#8c671d" stop-opacity="0.25"/>'
        )
    else:
        bg1, bg2 = "#fbf8f1", "#f3ead9"
        border, accent, hi, text_col, dash_op = "#d9ccb4", "#9e6d0e", "#b88214", "#292524", "0.32"
        grad_stops = (
            '<stop offset="0%" stop-color="#b88214" stop-opacity="0.25"/>'
            '<stop offset="50%" stop-color="#8a5d0b" stop-opacity="0.95"/>'
            '<stop offset="100%" stop-color="#b88214" stop-opacity="0.25"/>'
        )

    if len(lines) == 1:
        text_nodes = f'  <text x="450" y="36" text-anchor="middle" class="copy">{escape(lines[0])}</text>'
    else:
        text_nodes = (
            f'  <text x="450" y="31" text-anchor="middle" class="copy">{escape(lines[0])}</text>\n'
            f'  <text x="450" y="51" text-anchor="middle" class="copy">{escape(lines[1])}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" width="900" height="{height}" role="img" aria-label="{escape(text)}">
  <defs>
    <linearGradient id="plaqueBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="plaqueEdge" x1="0%" y1="0%" x2="100%" y2="0%">
      {grad_stops}
    </linearGradient>
    <style>
      .copy {{ font-family: Georgia, 'Times New Roman', serif; font-style: italic; font-size: 13.5px; letter-spacing: 0.4px; fill: {text_col}; }}
      .pulse {{ animation: pulseGlow 3.2s ease-in-out infinite; }}
      .pulseDelay {{ animation: pulseGlow 3.2s ease-in-out 1.6s infinite; }}
      .glint {{ stroke-dasharray: 28 760; animation: glide 5.5s linear infinite; }}
      .glintRev {{ stroke-dasharray: 28 760; animation: glideRev 5.5s linear infinite; }}
      @keyframes pulseGlow {{
        0%, 100% {{ opacity: 0.35; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes glide {{
        0% {{ stroke-dashoffset: 788; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes glideRev {{
        0% {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 788; }}
      }}
    </style>
  </defs>

  <!-- Outer & Inner Designed Border -->
  <rect x="2" y="2" width="896" height="{height - 4}" rx="12" fill="url(#plaqueBg)" stroke="{border}" stroke-width="1.2"/>
  <rect x="10" y="9" width="880" height="{height - 18}" rx="8" fill="none" stroke="{accent}" stroke-opacity="{dash_op}" stroke-width="1" stroke-dasharray="4 4"/>
  <line x1="60" y1="2" x2="840" y2="2" stroke="url(#plaqueEdge)" stroke-width="1.5"/>
  <line x1="60" y1="{height - 2}" x2="840" y2="{height - 2}" stroke="url(#plaqueEdge)" stroke-width="1.5"/>
  <line class="glint" x1="60" y1="2" x2="840" y2="2" stroke="{hi}" stroke-width="1.8" stroke-linecap="round"/>
  <line class="glintRev" x1="60" y1="{height - 2}" x2="840" y2="{height - 2}" stroke="{hi}" stroke-width="1.8" stroke-linecap="round"/>

  <!-- Left & Right Cartouche Corner Brackets -->
  <g stroke="{accent}" stroke-width="1.6" fill="none" opacity="0.85">
    <path d="M 18 22 L 18 12 L 28 12"/>
    <path d="M 872 12 L 882 12 L 882 22"/>
    <path d="M 18 {height - 22} L 18 {height - 12} L 28 {height - 12}"/>
    <path d="M 872 {height - 12} L 882 {height - 12} L 882 {height - 22}"/>
  </g>

  <!-- Pulsing Flanking Diamonds -->
  <polygon class="pulse" points="34,{height // 2 - 4} 38,{height // 2} 34,{height // 2 + 4} 30,{height // 2}" fill="{hi}"/>
  <polygon class="pulseDelay" points="866,{height // 2 - 4} 870,{height // 2} 866,{height // 2 + 4} 862,{height // 2}" fill="{hi}"/>

  <!-- Inscription Text -->
{text_nodes}
</svg>
"""


def render_section_header(numeral: str, label: str, dark: bool = True) -> str:
    """Render an animated 900x46 Neo-Pharaonic bordered section header bar."""
    num_esc = escape(numeral.upper())
    lbl_esc = escape(label.upper())

    if dark:
        bg1, bg2 = "#0d1017", "#07080c"
        border, accent, hi, title_col = "#3a2f1d", "#d4a843", "#f7df9c", "#f3efe6"
        top_edge = (
            '<stop offset="0%" stop-color="#e5be62" stop-opacity="0.95"/>'
            '<stop offset="45%" stop-color="#d4a843" stop-opacity="0.45"/>'
            '<stop offset="100%" stop-color="#d4a843" stop-opacity="0.05"/>'
        )
    else:
        bg1, bg2 = "#fbf8f1", "#f3ead9"
        border, accent, hi, title_col = "#d9ccb4", "#9e6d0e", "#b88214", "#292524"
        top_edge = (
            '<stop offset="0%" stop-color="#8a5d0b" stop-opacity="0.95"/>'
            '<stop offset="45%" stop-color="#b88214" stop-opacity="0.45"/>'
            '<stop offset="100%" stop-color="#b88214" stop-opacity="0.05"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 46" width="900" height="46" role="img" aria-label="{num_esc} · {lbl_esc}">
  <defs>
    <linearGradient id="secBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="secEdge" x1="0%" y1="0%" x2="100%" y2="0%">
      {top_edge}
    </linearGradient>
    <style>
      .num {{ font-family: ui-monospace, 'Cascadia Code', monospace; font-size: 10.5px; font-weight: 700; letter-spacing: 2.8px; fill: {accent}; }}
      .secTitle {{ font-family: Georgia, 'Times New Roman', serif; font-size: 15px; font-weight: 700; letter-spacing: 3px; fill: {title_col}; }}
      .pulse {{ animation: pulseGlow 3.2s ease-in-out infinite; }}
      .pulseDelay {{ animation: pulseGlow 3.2s ease-in-out 1.6s infinite; }}
      .trace {{ stroke-dasharray: 12 220; animation: flow 4.2s linear infinite; }}
      .topGlint {{ stroke-dasharray: 22 860; animation: topFlow 6s linear infinite; }}
      @keyframes pulseGlow {{
        0%, 100% {{ opacity: 0.4; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes flow {{
        0% {{ stroke-dashoffset: 232; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes topFlow {{
        0% {{ stroke-dashoffset: 882; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
    </style>
  </defs>

  <!-- Designed Frame -->
  <rect x="1" y="2" width="898" height="42" rx="8" fill="url(#secBg)" stroke="{border}" stroke-width="1.2"/>
  <rect x="1" y="2" width="5" height="42" rx="2.5" fill="{accent}"/>
  <line x1="16" y1="2" x2="884" y2="2" stroke="url(#secEdge)" stroke-width="1.4"/>
  <line class="topGlint" x1="16" y1="2" x2="884" y2="2" stroke="{hi}" stroke-width="1.6" stroke-linecap="round"/>

  <!-- Left Pulsing Diamond & Numeral -->
  <polygon class="pulse" points="24,18 29,23 24,28 19,23" fill="{hi}"/>
  <text x="40" y="27" class="num">{num_esc}</text>
  <line x1="78" y1="13" x2="78" y2="33" stroke="{accent}" stroke-opacity="0.35" stroke-width="1"/>

  <!-- Section Title -->
  <text x="94" y="28" class="secTitle">{lbl_esc}</text>

  <!-- Right Animated Circuit Trace & Corner Bracket -->
  <g fill="none" stroke="{accent}" stroke-width="1.1" stroke-opacity="0.32">
    <path d="M 670 23 L 760 23 L 774 15 L 848 15"/>
    <path d="M 730 23 L 750 31 L 848 31"/>
  </g>
  <path class="trace" fill="none" stroke="{hi}" stroke-width="1.7" stroke-linecap="round" d="M 670 23 L 760 23 L 774 15 L 848 15"/>
  <circle class="pulseDelay" cx="848" cy="15" r="2.5" fill="{hi}"/>
  <circle class="pulse" cx="848" cy="31" r="2.2" fill="{accent}"/>
  <g stroke="{accent}" stroke-opacity="0.65" stroke-width="1.3" fill="none">
    <path d="M 874 10 L 886 10 L 886 22"/>
    <path d="M 874 36 L 886 36 L 886 24"/>
  </g>
</svg>
"""


def render_footer_dark(caption: str = "CRAFTED IN EGYPT  ·  BASSEL1000.GITHUB.IO") -> str:
    """Animated Neo-Pharaonic motion footer matching the top banner."""
    cap_esc = escape(caption.upper())
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 108" width="900" height="108" role="img" aria-label="Pharaonic Horizon Motion Footer — {cap_esc}">
  <defs>
    <linearGradient id="horizonDark" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#07080c"/>
      <stop offset="50%" stop-color="#0d1017"/>
      <stop offset="100%" stop-color="#090b10"/>
    </linearGradient>
    <linearGradient id="goldHorizon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#d4a843" stop-opacity="0"/>
      <stop offset="25%" stop-color="#d4a843" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#f7df9c" stop-opacity="0.95"/>
      <stop offset="75%" stop-color="#d4a843" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#d4a843" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="sunFooterDark" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f7df9c" stop-opacity="0.32"/>
      <stop offset="60%" stop-color="#d4a843" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#07080c" stop-opacity="0"/>
    </radialGradient>
    <style>
      .foot {{ font-family: ui-monospace, 'Cascadia Code', monospace; font-size: 10px; letter-spacing: 3.5px; fill: #d4a843; opacity: 0.88; }}
      .pulse {{ animation: pulseGlow 3.2s ease-in-out infinite; }}
      .pulseDelay {{ animation: pulseGlow 3.2s ease-in-out 1.6s infinite; }}
      .sunBreath {{ animation: sunPulse 4.5s ease-in-out infinite; }}
      .trace {{ stroke-dasharray: 10 260; animation: flow 4.6s linear infinite; }}
      .traceRev {{ stroke-dasharray: 10 260; animation: flowRev 4.6s linear infinite; }}
      @keyframes pulseGlow {{
        0%, 100% {{ opacity: 0.35; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes sunPulse {{
        0%, 100% {{ opacity: 0.55; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes flow {{
        0% {{ stroke-dashoffset: 270; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes flowRev {{
        0% {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 270; }}
      }}
    </style>
  </defs>

  <!-- Base Obsidian Frame -->
  <rect width="900" height="108" rx="14" fill="url(#horizonDark)" stroke="#3a2f1d" stroke-width="1.3"/>

  <!-- Left Animated Circuit Wing -->
  <g fill="none" stroke="#d4a843" stroke-width="1.1" stroke-opacity="0.35">
    <path d="M 46 54 L 160 54 L 182 72 L 330 72"/>
    <path d="M 74 34 L 148 34 L 168 54 L 310 54"/>
  </g>
  <g fill="none" stroke="#f7df9c" stroke-width="1.7" stroke-linecap="round">
    <path class="trace" d="M 46 54 L 160 54 L 182 72 L 330 72"/>
    <path class="traceRev" d="M 74 34 L 148 34 L 168 54 L 310 54"/>
  </g>
  <circle class="pulse" cx="46" cy="54" r="3" fill="#f7df9c"/>
  <circle class="pulseDelay" cx="74" cy="34" r="2.4" fill="#d4a843"/>

  <!-- Right Animated Circuit Wing -->
  <g fill="none" stroke="#d4a843" stroke-width="1.1" stroke-opacity="0.35">
    <path d="M 854 54 L 740 54 L 718 72 L 570 72"/>
    <path d="M 826 34 L 752 34 L 732 54 L 590 54"/>
  </g>
  <g fill="none" stroke="#f7df9c" stroke-width="1.7" stroke-linecap="round">
    <path class="trace" d="M 854 54 L 740 54 L 718 72 L 570 72"/>
    <path class="traceRev" d="M 826 34 L 752 34 L 732 54 L 590 54"/>
  </g>
  <circle class="pulseDelay" cx="854" cy="54" r="3" fill="#f7df9c"/>
  <circle class="pulse" cx="826" cy="34" r="2.4" fill="#d4a843"/>

  <!-- Breathing Sun Disc -->
  <circle class="sunBreath" cx="450" cy="48" r="40" fill="url(#sunFooterDark)"/>
  <circle class="sunBreath" cx="450" cy="48" r="15" fill="none" stroke="#e5be62" stroke-width="1.2" opacity="0.7"/>

  <!-- Pyramid Silhouettes -->
  <polygon points="350,72 402,22 454,72" fill="#0d1017" stroke="#d4a843" stroke-opacity="0.50" stroke-width="1.1"/>
  <polygon points="446,72 498,22 550,72" fill="#0d1017" stroke="#d4a843" stroke-opacity="0.50" stroke-width="1.1"/>
  <polygon points="402,72 450,28 498,72" fill="#090b10" stroke="#f7df9c" stroke-opacity="0.80" stroke-width="1.3"/>

  <!-- Horizon Line & Flowing Pulse -->
  <line x1="60" y1="72" x2="840" y2="72" stroke="url(#goldHorizon)" stroke-width="1.2"/>

  <!-- Clean Caption -->
  <text x="450" y="93" text-anchor="middle" class="foot">{cap_esc}</text>

  <!-- Corner Brackets -->
  <g stroke="#d4a843" stroke-opacity="0.55" stroke-width="1.4" fill="none">
    <path d="M 14 26 L 14 14 L 26 14"/>
    <path d="M 874 14 L 886 14 L 886 26"/>
    <path d="M 14 82 L 14 94 L 26 94"/>
    <path d="M 874 94 L 886 94 L 886 82"/>
  </g>
</svg>
"""


def render_footer_light(caption: str = "CRAFTED IN EGYPT  ·  BASSEL1000.GITHUB.IO") -> str:
    """Animated Neo-Pharaonic motion footer (Papyrus & Bronze light theme)."""
    cap_esc = escape(caption.upper())
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 108" width="900" height="108" role="img" aria-label="Pharaonic Horizon Motion Footer — {cap_esc}">
  <defs>
    <linearGradient id="horizonLight" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fbf8f1"/>
      <stop offset="50%" stop-color="#f6f1e7"/>
      <stop offset="100%" stop-color="#efe6d5"/>
    </linearGradient>
    <linearGradient id="bronzeHorizon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#b88214" stop-opacity="0"/>
      <stop offset="25%" stop-color="#b88214" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#8a5d0b" stop-opacity="0.9"/>
      <stop offset="75%" stop-color="#b88214" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#b88214" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="sunFooterLight" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#b88214" stop-opacity="0.24"/>
      <stop offset="65%" stop-color="#b88214" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#fbf8f1" stop-opacity="0"/>
    </radialGradient>
    <style>
      .foot {{ font-family: ui-monospace, 'Cascadia Code', monospace; font-size: 10px; letter-spacing: 3.5px; fill: #8a5d0b; }}
      .pulse {{ animation: pulseGlow 3.2s ease-in-out infinite; }}
      .pulseDelay {{ animation: pulseGlow 3.2s ease-in-out 1.6s infinite; }}
      .sunBreath {{ animation: sunPulse 4.5s ease-in-out infinite; }}
      .trace {{ stroke-dasharray: 10 260; animation: flow 4.6s linear infinite; }}
      .traceRev {{ stroke-dasharray: 10 260; animation: flowRev 4.6s linear infinite; }}
      @keyframes pulseGlow {{
        0%, 100% {{ opacity: 0.4; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes sunPulse {{
        0%, 100% {{ opacity: 0.55; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes flow {{
        0% {{ stroke-dashoffset: 270; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes flowRev {{
        0% {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 270; }}
      }}
    </style>
  </defs>

  <!-- Base Papyrus Frame -->
  <rect width="900" height="108" rx="14" fill="url(#horizonLight)" stroke="#d9ccb4" stroke-width="1.3"/>

  <!-- Left Animated Circuit Wing -->
  <g fill="none" stroke="#9e6d0e" stroke-width="1.1" stroke-opacity="0.38">
    <path d="M 46 54 L 160 54 L 182 72 L 330 72"/>
    <path d="M 74 34 L 148 34 L 168 54 L 310 54"/>
  </g>
  <g fill="none" stroke="#b88214" stroke-width="1.7" stroke-linecap="round">
    <path class="trace" d="M 46 54 L 160 54 L 182 72 L 330 72"/>
    <path class="traceRev" d="M 74 34 L 148 34 L 168 54 L 310 54"/>
  </g>
  <circle class="pulse" cx="46" cy="54" r="3" fill="#9e6d0e"/>
  <circle class="pulseDelay" cx="74" cy="34" r="2.4" fill="#b88214"/>

  <!-- Right Animated Circuit Wing -->
  <g fill="none" stroke="#9e6d0e" stroke-width="1.1" stroke-opacity="0.38">
    <path d="M 854 54 L 740 54 L 718 72 L 570 72"/>
    <path d="M 826 34 L 752 34 L 732 54 L 590 54"/>
  </g>
  <g fill="none" stroke="#b88214" stroke-width="1.7" stroke-linecap="round">
    <path class="trace" d="M 854 54 L 740 54 L 718 72 L 570 72"/>
    <path class="traceRev" d="M 826 34 L 752 34 L 732 54 L 590 54"/>
  </g>
  <circle class="pulseDelay" cx="854" cy="54" r="3" fill="#9e6d0e"/>
  <circle class="pulse" cx="826" cy="34" r="2.4" fill="#b88214"/>

  <!-- Breathing Sun Disc -->
  <circle class="sunBreath" cx="450" cy="48" r="40" fill="url(#sunFooterLight)"/>
  <circle class="sunBreath" cx="450" cy="48" r="15" fill="none" stroke="#9e6d0e" stroke-width="1.2" opacity="0.7"/>

  <!-- Pyramid Silhouettes -->
  <polygon points="350,72 402,22 454,72" fill="#f6f1e7" stroke="#b88214" stroke-opacity="0.50" stroke-width="1.1"/>
  <polygon points="446,72 498,22 550,72" fill="#f6f1e7" stroke="#b88214" stroke-opacity="0.50" stroke-width="1.1"/>
  <polygon points="402,72 450,28 498,72" fill="#fbf8f1" stroke="#8a5d0b" stroke-opacity="0.80" stroke-width="1.3"/>

  <!-- Horizon Line -->
  <line x1="60" y1="72" x2="840" y2="72" stroke="url(#bronzeHorizon)" stroke-width="1.2"/>

  <!-- Clean Caption -->
  <text x="450" y="93" text-anchor="middle" class="foot">{cap_esc}</text>

  <!-- Corner Brackets -->
  <g stroke="#b88214" stroke-opacity="0.55" stroke-width="1.4" fill="none">
    <path d="M 14 26 L 14 14 L 26 14"/>
    <path d="M 874 14 L 886 14 L 886 26"/>
    <path d="M 14 82 L 14 94 L 26 94"/>
    <path d="M 874 94 L 886 94 L 886 82"/>
  </g>
</svg>
"""


def make_badge(label: str, message: str, logo: str = "", url: str = "") -> str:
    """Create a unified Neo-Pharaonic gold-on-obsidian for-the-badge shield."""
    lbl = quote(label.replace("-", "--").replace("_", "__"))
    msg = quote(message.replace("-", "--").replace("_", "__"))
    params = "style=for-the-badge&labelColor=d4a843&logoColor=0d1017"
    if logo:
        params += f"&logo={quote(logo)}"
    img = f"https://img.shields.io/badge/{lbl}-{msg}-0d1017?{params}"
    if url:
        return f"[![{label}]({img})]({url})"
    return f"![{label}]({img})"


def generate_assets(
    out_dir: Path,
    title: str,
    inscription: str = "",
    sections: list[tuple[str, str, str]] | None = None,
    footer_caption: str = "CRAFTED IN EGYPT  ·  BASSEL1000.GITHUB.IO",
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "banner-dark.svg").write_text(render_banner_dark(title), encoding="utf-8")
    (out_dir / "banner-light.svg").write_text(render_banner_light(title), encoding="utf-8")
    (out_dir / "footer-dark.svg").write_text(render_footer_dark(footer_caption), encoding="utf-8")
    (out_dir / "footer-light.svg").write_text(render_footer_light(footer_caption), encoding="utf-8")

    if inscription:
        (out_dir / "plaque-dark.svg").write_text(render_plaque(inscription, dark=True), encoding="utf-8")
        (out_dir / "plaque-light.svg").write_text(render_plaque(inscription, dark=False), encoding="utf-8")

    if sections:
        for slug, numeral, label in sections:
            (out_dir / f"sec-{slug}-dark.svg").write_text(render_section_header(numeral, label, dark=True), encoding="utf-8")
            (out_dir / f"sec-{slug}-light.svg").write_text(render_section_header(numeral, label, dark=False), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Neo-Pharaonic Cyber-Cartouche SVG theme assets for a Bassel1000 repo.")
    parser.add_argument("--title", required=True, help="Repository display title (e.g. 'PHOENIX ROBOT')")
    parser.add_argument("--inscription", default="", help="Optional bordered inscription plaque text")
    parser.add_argument("--sections", nargs="*", default=[], help="Optional bordered section headers as slug:numeral:Title")
    parser.add_argument("--footer-caption", default="CRAFTED IN EGYPT  ·  BASSEL1000.GITHUB.IO", help="Footer caption (use 'CRAFTED IN EGYPT' for team/forked repos)")
    parser.add_argument("--out-dir", default=".github/assets", help="Output directory for SVG files")
    args = parser.parse_args()

    parsed_sections = []
    for item in args.sections:
        parts = item.split(":", 2)
        if len(parts) == 3:
            parsed_sections.append((parts[0], parts[1], parts[2]))

    out = Path(args.out_dir)
    generate_assets(out, args.title, args.inscription, parsed_sections, footer_caption=args.footer_caption)
    count = len(list(out.glob("*.svg")))
    print(f"Generated {count} Neo-Pharaonic theme SVGs in {out.resolve()}")


if __name__ == "__main__":
    main()
