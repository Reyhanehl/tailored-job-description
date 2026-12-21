# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Reyhaneh Laam
"""Generate the README graphics of Tailored Job Description.

Writes into this folder:
    banner-light.png, banner-dark.png   README banner (rendered by Chrome, so Persian text looks right on every computer)
    social-preview.png                  1280 x 640 image for GitHub Settings > Social preview (used by LinkedIn and Telegram)
    badge-*-light.svg, badge-*-dark.svg  the badge pills, same style as Tailored Resume

Run from the repository root:  python -I -X utf8 docs/assets/build_assets.py
Needs Google Chrome or Microsoft Edge. Set the CHROME environment variable to its path if it is not found.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

OUT = Path(__file__).resolve().parent

# ---------------------------------------------------------------- colours
THEMES = {
    "light": dict(card="#f0fdfa", stroke="#0d9488", band="#0d9488", title_bar="#134e4a", chip="#5eead4",
                  line="#cbd5e1", ghost="#94a3b8", name="#111827", tag="#374151", fa="#4b5563", meta="#6b7280"),
    "dark":  dict(card="#042f2e", stroke="#2dd4bf", band="#0d9488", title_bar="#ccfbf1", chip="#14b8a6",
                  line="#475569", ghost="#64748b", name="#f9fafb", tag="#d1d5db", fa="#cbd5e1", meta="#9ca3af"),
}
CHECK = "#10b981"
FONT = "'Segoe UI', Tahoma, Helvetica, Arial, sans-serif"

NAME = "Tailored Job Description"
TAG_EN = "One clear, honest ad for each job."
TAG_FA = "برای هر شغل، یک آگهی روشن و صادقانه"
META = "Persian job ads&nbsp;&nbsp;·&nbsp;&nbsp;Runs in your own AI chat&nbsp;&nbsp;·&nbsp;&nbsp;No install"


def glyph(t):
    """A job-ad card: header band, one job title, one highlighted main job, task lines,
    two faded pills for work that belongs to another job, and the check badge of Tailored Resume."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="128" height="148" viewBox="0 0 128 148">
  <rect x="1.5" y="1.5" width="112" height="138" rx="12" fill="{t['card']}" stroke="{t['stroke']}" stroke-width="3"/>
  <path d="M1.5 13.5 Q1.5 1.5 13.5 1.5 H101.5 Q113.5 1.5 113.5 13.5 V24 H1.5 Z" fill="{t['band']}"/>
  <circle cx="15" cy="13" r="5" fill="#ffffff" fill-opacity="0.9"/>
  <rect x="25" y="10.5" width="34" height="5" rx="2.5" fill="#ffffff" fill-opacity="0.75"/>
  <rect x="14" y="34" width="70" height="9" rx="4.5" fill="{t['title_bar']}"/>
  <rect x="14" y="51" width="58" height="11" rx="5.5" fill="{t['chip']}"/>
  <rect x="14" y="70" width="86" height="4" rx="2" fill="{t['line']}"/>
  <rect x="14" y="80" width="78" height="4" rx="2" fill="{t['line']}"/>
  <rect x="14" y="90" width="82" height="4" rx="2" fill="{t['line']}"/>
  <rect x="14.5" y="104.5" width="30" height="9" rx="4.5" fill="none" stroke="{t['ghost']}" stroke-width="1.5" stroke-dasharray="3 2.5"/>
  <rect x="50.5" y="104.5" width="24" height="9" rx="4.5" fill="none" stroke="{t['ghost']}" stroke-width="1.5" stroke-dasharray="3 2.5"/>
  <circle cx="106" cy="124" r="20" fill="{CHECK}"/>
  <path d="M96 124 L103 131 L116 116" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''


def banner_html(t):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;background:transparent;width:840px;height:190px;overflow:hidden}}
.wrap{{position:relative;width:840px;height:190px;font-family:{FONT}}}
.g{{position:absolute;left:44px;top:21px}}
.txt{{position:absolute;left:205px;top:30px}}
.name{{font-size:42px;font-weight:700;color:{t['name']};line-height:1.05;letter-spacing:-0.3px}}
.en{{font-size:19px;color:{t['tag']};margin-top:10px}}
.fa{{font-size:19px;color:{t['fa']};margin-top:6px;display:inline-block;direction:rtl}}
.meta{{font-size:14px;color:{t['meta']};margin-top:9px}}
</style></head><body><div class="wrap">
<div class="g">{glyph(t)}</div>
<div class="txt"><div class="name">{NAME}</div><div class="en">{TAG_EN}</div>
<div><span class="fa" dir="rtl">{TAG_FA}</span></div><div class="meta">{META}</div></div>
</div></body></html>'''


def social_html():
    t = THEMES["light"]
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;width:1280px;height:640px;overflow:hidden}}
body{{background:#f8fafc;font-family:{FONT}}}
.bar{{position:absolute;left:0;top:0;width:1280px;height:14px;background:{t['band']}}}
.g{{position:absolute;left:110px;top:170px;transform:scale(2);transform-origin:0 0}}
.txt{{position:absolute;left:420px;top:178px;width:800px}}
.name{{font-size:64px;font-weight:700;color:{t['name']};line-height:1.05;letter-spacing:-0.5px}}
.en{{font-size:30px;color:{t['tag']};margin-top:22px}}
.fa{{font-size:32px;color:{t['fa']};margin-top:12px;display:inline-block;direction:rtl}}
.meta{{font-size:22px;color:{t['meta']};margin-top:26px}}
.foot{{position:absolute;left:110px;bottom:48px;font-size:22px;color:#6b7280}}
.foot b{{color:{t['stroke']};font-weight:600}}
</style></head><body><div class="bar"></div>
<div class="g">{glyph(t)}</div>
<div class="txt"><div class="name">{NAME}</div><div class="en">{TAG_EN}</div>
<div><span class="fa" dir="rtl">{TAG_FA}</span></div><div class="meta">{META}</div></div>
<div class="foot"><b>github.com/Reyhanehl/tailored-job-description</b>&nbsp;&nbsp;·&nbsp;&nbsp;For marketing, growth and performance roles&nbsp;&nbsp;·&nbsp;&nbsp;CC BY 4.0</div>
</body></html>'''


# ---------------------------------------------------------------- badges (Tailored Resume style)
BADGES = [
    ("License", "CC BY 4.0", "license", ("#57606a", "#aeb8c2")),
    ("Chat", "Persian or English", "languages", ("#0f766e", "#5eead4")),
    ("Runs in", "Your own AI chat", "works", ("#7c5cd6", "#b7a4f2")),
    ("Status", "v0.2.0 draft", "status", ("#b45309", "#fbbf24")),
    ("Setup", "No API key, no install", "setup", ("#c2703d", "#e0a175")),
]
BADGE_THEMES = {
    "light": dict(bg="#eef2f7", bgop="0.85", stroke="#d3dce6", label="#5b6b7c", hi="0.35"),
    "dark": dict(bg="#1c2632", bgop="0.92", stroke="#3a4a5d", label="#93a5b9", hi="0.08"),
}
CH, PAD, GAP, H, R = 6.6, 13, 9, 30, 11


def badges():
    for label, value, slug, accents in BADGES:
        lw, vw = int(len(label) * CH), int(len(value) * CH)
        total = PAD + lw + GAP + vw + PAD
        for theme, t in BADGE_THEMES.items():
            accent = accents[0] if theme == "light" else accents[1]
            svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="{H}" viewBox="0 0 {total} {H}" role="img" aria-label="{label}: {value}">
  <defs>
    <linearGradient id="hi" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="{t['hi']}"/>
      <stop offset="0.55" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{total - 1}" height="{H - 1}" rx="{R}" fill="{t['bg']}" fill-opacity="{t['bgop']}" stroke="{t['stroke']}"/>
  <rect x="1" y="1" width="{total - 2}" height="{H // 2}" rx="{R - 1}" fill="url(#hi)"/>
  <g font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="12">
    <text x="{PAD}" y="19.5" fill="{t['label']}">{label}</text>
    <text x="{PAD + lw + GAP}" y="19.5" font-weight="600" fill="{accent}">{value}</text>
  </g>
</svg>
'''
            (OUT / f"badge-{slug}-{theme}.svg").write_text(svg, encoding="utf-8", newline="\n")
            print("wrote", f"badge-{slug}-{theme}.svg")


# ---------------------------------------------------------------- rendering
def find_browser():
    candidates = [os.environ.get("CHROME", ""),
                  r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                  r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                  shutil.which("google-chrome") or "", shutil.which("chromium") or ""]
    for c in candidates:
        if c and Path(c).exists():
            return c
    sys.exit("Chrome or Edge not found. Set the CHROME environment variable to its path.")


def render(html, out, w, h, transparent, scale=2):
    browser = find_browser()
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "page.html"
        page.write_text(html, encoding="utf-8")
        args = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--force-device-scale-factor={scale}",
                f"--window-size={w},{h}", f"--user-data-dir={Path(d) / 'profile'}", f"--screenshot={out}", page.as_uri()]
        if transparent:
            args.insert(4, "--default-background-color=00000000")
        subprocess.run(args, check=True, capture_output=True, timeout=120)
    print("wrote", out.name)


if __name__ == "__main__":
    badges()
    for theme, t in THEMES.items():
        render(banner_html(t), OUT / f"banner-{theme}.png", 840, 190, transparent=True)
    render(social_html(), OUT / "social-preview.png", 1280, 640, transparent=False, scale=1)  # exactly 1280 x 640, under GitHub's 1 MB limit
