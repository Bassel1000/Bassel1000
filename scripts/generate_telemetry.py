#!/usr/bin/env python3
"""Generate dual-theme Neo-Pharaonic GitHub Telemetry SVGs (dark & light) using only stdlib."""

import json
import os
import urllib.request
from datetime import datetime, timezone

USERNAME = os.environ.get("GITHUB_USERNAME", "Bassel1000")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = os.environ.get("OUT_DIR", "assets")

LANG_PALETTE_DARK = ["#f7df9c", "#e5be62", "#c99732", "#9e7624", "#6e541c"]
LANG_PALETTE_LIGHT = ["#8a5d0b", "#b88214", "#cc941d", "#9e6d0e", "#c4a35a"]


def gh_get(url: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-telemetry-generator",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_metrics():
    user = gh_get(f"https://api.github.com/users/{USERNAME}")
    repos = gh_get(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner&sort=updated"
    )

    public_repos = user.get("public_repos", len(repos))
    followers = user.get("followers", 0)
    created_year = (user.get("created_at") or "2021")[:4]
    total_stars = sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))

    lang_bytes: dict[str, int] = {}
    for repo in repos:
        if repo.get("fork"):
            continue
        langs_url = repo.get("languages_url")
        if not langs_url:
            continue
        try:
            langs = gh_get(langs_url)
            for lang, count in langs.items():
                lang_bytes[lang] = lang_bytes.get(lang, 0) + int(count)
        except Exception:
            lang = repo.get("language")
            if lang:
                lang_bytes[lang] = lang_bytes.get(lang, 0) + 1

    total_bytes = sum(lang_bytes.values()) or 1
    top_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:5]
    lang_pcts = [(name, round((cnt / total_bytes) * 100, 1)) for name, cnt in top_langs]

    return {
        "public_repos": public_repos,
        "total_stars": total_stars,
        "followers": followers,
        "created_year": created_year,
        "languages": lang_pcts,
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    }


def render_svg(data: dict, theme: str) -> str:
    dark = theme == "dark"
    bg_outer = "#07080c" if dark else "#f6f1e7"
    bg_card = "#0d1017" if dark else "#fbf8f1"
    border = "#3a2f1d" if dark else "#d9ccb4"
    gold = "#d4a843" if dark else "#b88214"
    gold_bright = "#f7df9c" if dark else "#8a5d0b"
    text_main = "#f3efe6" if dark else "#1c1917"
    text_muted = "#94a3b8" if dark else "#57534e"
    track_bg = "#171c26" if dark else "#ebe1cf"
    palette = LANG_PALETTE_DARK if dark else LANG_PALETTE_LIGHT

    # Build stacked horizontal bar + legend rows for top 5 languages
    bar_x = 468
    bar_y = 82
    bar_w = 392
    bar_h = 10

    langs = data["languages"] or [
        ("Python", 52.0),
        ("C++", 18.0),
        ("TypeScript", 14.0),
        ("Verilog", 9.0),
        ("Jupyter Notebook", 7.0),
    ]
    pct_sum = sum(p for _, p in langs) or 100.0

    segments = []
    cursor = bar_x
    for idx, (name, pct) in enumerate(langs):
        seg_w = max(4.0, (pct / pct_sum) * bar_w)
        if idx == len(langs) - 1:
            seg_w = max(4.0, (bar_x + bar_w) - cursor)
        color = palette[idx % len(palette)]
        segments.append(
            f'<rect x="{cursor:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{color}"/>'
        )
        cursor += seg_w

    rows = []
    for idx, (name, pct) in enumerate(langs):
        y = 116 + idx * 21
        color = palette[idx % len(palette)]
        fill_w = max(6.0, (pct / max(langs[0][1], 1.0)) * 165.0)
        safe_name = (
            name.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        )
        rows.append(
            f'''    <circle cx="474" cy="{y - 4}" r="3.5" fill="{color}"/>
    <text x="486" y="{y}" class="langName">{safe_name}</text>
    <rect x="642" y="{y - 8}" width="165" height="6" rx="3" fill="{track_bg}"/>
    <rect x="642" y="{y - 8}" width="{fill_w:.1f}" height="6" rx="3" fill="{color}"/>
    <text x="860" y="{y}" text-anchor="end" class="langPct">{pct:.1f}%</text>'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 225" width="900" height="225" role="img" aria-label="Bassel1000 Neo-Pharaonic Telemetry">
  <defs>
    <clipPath id="barClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5"/>
    </clipPath>
    <linearGradient id="accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{gold}" stop-opacity="0.15"/>
      <stop offset="50%" stop-color="{gold_bright}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{gold}" stop-opacity="0.15"/>
    </linearGradient>
    <style>
      .headerTitle {{ font-family: Georgia, 'Times New Roman', serif; font-size: 11px; letter-spacing: 5px; fill: {gold}; }}
      .panelKicker {{ font-family: ui-monospace, 'Cascadia Code', monospace; font-size: 10px; letter-spacing: 3px; fill: {gold}; }}
      .metricVal {{ font-family: Georgia, 'Times New Roman', serif; font-size: 24px; font-weight: 700; fill: {text_main}; }}
      .metricLbl {{ font-family: ui-monospace, 'Cascadia Code', monospace; font-size: 9.5px; letter-spacing: 1.8px; fill: {text_muted}; }}
      .langName {{ font-family: 'Segoe UI', system-ui, sans-serif; font-size: 11.5px; fill: {text_main}; }}
      .langPct {{ font-family: ui-monospace, 'Cascadia Code', monospace; font-size: 10.5px; fill: {gold}; }}
      .syncMeta {{ font-family: ui-monospace, 'Cascadia Code', monospace; font-size: 9px; letter-spacing: 1.5px; fill: {text_muted}; }}
      .pulse {{ animation: blink 2.6s ease-in-out infinite; }}
      @keyframes blink {{ 0%, 100% {{ opacity: 0.35; }} 50% {{ opacity: 1; }} }}
    </style>
  </defs>

  <rect width="900" height="225" rx="14" fill="{bg_outer}" stroke="{border}" stroke-width="1.2"/>

  <!-- Top Header -->
  <text x="450" y="27" text-anchor="middle" class="headerTitle">OBELISK TELEMETRY  ·  LIVE GITHUB SIGNAL</text>
  <line x1="60" y1="39" x2="840" y2="39" stroke="url(#accentLine)" stroke-width="1"/>

  <!-- Left Panel: GitHub Signal Metrics -->
  <rect x="24" y="52" width="406" height="150" rx="10" fill="{bg_card}" stroke="{border}" stroke-width="1.2"/>
  <path d="M 40 52 L 414 52" stroke="{gold}" stroke-width="2" stroke-opacity="0.8"/>
  <text x="44" y="75" class="panelKicker">SIGNAL METRICS</text>
  <circle class="pulse" cx="352" cy="71" r="3.2" fill="{gold_bright}"/>
  <text x="362" y="75" class="syncMeta">SYNCED</text>

  <!-- 2x2 Metric Grid -->
  <text x="44" y="114" class="metricVal">{data["public_repos"]}</text>
  <text x="44" y="130" class="metricLbl">PUBLIC REPOS</text>

  <text x="234" y="114" class="metricVal">{data["total_stars"]}</text>
  <text x="234" y="130" class="metricLbl">TOTAL STARS</text>

  <line x1="44" y1="143" x2="410" y2="143" stroke="{gold}" stroke-opacity="0.18" stroke-width="1"/>

  <text x="44" y="174" class="metricVal">{data["followers"]}</text>
  <text x="44" y="190" class="metricLbl">FOLLOWERS</text>

  <text x="234" y="174" class="metricVal">{data["created_year"]}</text>
  <text x="234" y="190" class="metricLbl">ACTIVE SINCE</text>

  <!-- Right Panel: Language Spectrum -->
  <rect x="446" y="52" width="430" height="150" rx="10" fill="{bg_card}" stroke="{border}" stroke-width="1.2"/>
  <path d="M 462 52 L 860 52" stroke="{gold}" stroke-width="2" stroke-opacity="0.8"/>
  <text x="468" y="74" class="panelKicker">LANGUAGE SPECTRUM</text>
  <text x="860" y="74" text-anchor="end" class="syncMeta">{data["updated"]}</text>

  <!-- Combined Spectrum Bar -->
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{track_bg}"/>
  <g clip-path="url(#barClip)">
    {"".join(segments)}
  </g>

  <!-- Per-Language Rows -->
{chr(10).join(rows)}
</svg>
'''


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    data = fetch_metrics()
    for theme in ("dark", "light"):
        path = os.path.join(OUT_DIR, f"telemetry-{theme}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render_svg(data, theme))
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
