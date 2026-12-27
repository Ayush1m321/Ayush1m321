#!/usr/bin/env python3
"""
Ayush Das — GitHub Profile README Asset Generator
("Orbital Command Deck" — Phone-First & Desktop-Crisp Edition)

Every SVG uses a compact 760px–820px viewBox with stacked / 2x2 responsive
card grids and bold typography so the README is effortlessly readable on
phones (360–430px) while staying razor-sharp on desktop GitHub (896px).

Zero hardcoded local paths; falls back directly to ../index.html.
World map data: Natural Earth 110m Land (public domain, Miller projection).
"""

from __future__ import annotations

import base64
import datetime as dt
import html
import io
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT_ARG = Path(sys.argv[sys.argv.index("--out") + 1]).resolve() if "--out" in sys.argv else None
ASSETS = OUT_ARG if OUT_ARG else (ROOT / "assets")
CERTS_OUT = ASSETS / "certs"
METRICS_OUT = ASSETS / "metrics"

PORTFOLIO_HTML = Path(sys.argv[sys.argv.index("--html") + 1]).resolve() if "--html" in sys.argv else (ROOT.parent / "index.html")
PORTRAIT_OVERRIDE = Path(sys.argv[sys.argv.index("--portrait") + 1]).resolve() if "--portrait" in sys.argv else None
MEDALS_OVERRIDE = Path(sys.argv[sys.argv.index("--medals") + 1]).resolve() if "--medals" in sys.argv else None
WORLD_PATH_FILE = Path(__file__).resolve().parent / "world_path.txt"

TARGET_DATE = dt.date(2027, 1, 9)
TODAY_IST = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date()
DAYS_LEFT = max(0, (TARGET_DATE - TODAY_IST).days)

FONT_SANS = "'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'Cascadia Code', 'JetBrains Mono', Consolas, 'Liberation Mono', ui-monospace, monospace"
FONT_SERIF = "Georgia, 'Palatino Linotype', serif"

THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "bg": "#05080F",
        "bg2": "#09101E",
        "surface": "#0B1322",
        "elevated": "#101B30",
        "border": "#1B2A45",
        "border_hi": "#2E4A73",
        "ink": "#F1F5F9",
        "ink_soft": "#CBD5E1",
        "muted": "#8DA2BD",
        "cyan": "#38BDF8",
        "indigo": "#818CF8",
        "emerald": "#34D399",
        "gold": "#F6C453",
        "ocean": "#070D19",
        "land_fill": "#132238",
        "land_stroke": "#2C4D78",
        "dot_land": "#38BDF8",
        "grid_line": "rgba(56,189,248,0.09)",
        "code_bg": "#060B14",
        "led_off": "#17253B",
        "badge_bg": "#0D182B",
        "glow_c": "0.24",
        "glow_i": "0.20",
        "btn_ink": "#05080F",
    },
    "light": {
        "bg": "#F3F6FB",
        "bg2": "#E7EEF8",
        "surface": "#FFFFFF",
        "elevated": "#ECF2FA",
        "border": "#CBD6E6",
        "border_hi": "#93AFD4",
        "ink": "#0B1220",
        "ink_soft": "#334155",
        "muted": "#4B5E75",
        "cyan": "#0284C7",
        "indigo": "#4F46E5",
        "emerald": "#047857",
        "gold": "#A16808",
        "ocean": "#EBF2FA",
        "land_fill": "#C9DAEE",
        "land_stroke": "#648BB8",
        "dot_land": "#0284C7",
        "grid_line": "rgba(2,132,199,0.11)",
        "code_bg": "#0B1220",
        "led_off": "#D3DFEE",
        "badge_bg": "#FFFFFF",
        "glow_c": "0.14",
        "glow_i": "0.12",
        "btn_ink": "#FFFFFF",
    },
}

PILLARS = [
    ("01", "ENGINEERING", "cyan", [
        ("Web Developing", "HTML5 · CSS3 · JS · TS · React"),
        ("App Developing", "Flutter · Dart · React Native · Firebase"),
        ("Creative Coding", "HTML5 Canvas · WebGL · Three.js"),
    ]),
    ("02", "VISUAL & 3D", "indigo", [
        ("Digital Art", "Illustration · Color Theory · Sketching"),
        ("UI / UX Design", "Figma · Design Tokens · A11y"),
        ("3D Modeling", "Blender · Meshes · Lighting · Render"),
    ]),
    ("03", "MOTION & VFX", "gold", [
        ("Motion & Scroll VFX", "Spring Physics · Scroll Canvas · GSAP"),
        ("After Effects Edit", "Compositing · Speed Ramps · VFX"),
        ("Game Logic 2D/3D", "C++ · Physics Loops · State Machines"),
    ]),
    ("04", "HARDWARE & SCIENCE", "emerald", [
        ("Circuit Design", "PCB Layout · Arduino · ESP32 · Sensors"),
        ("Science & Algos", "Python · C++ · C · Java · SQL"),
        ("AI & Next-Gen", "Automation · APIs · Prototyping · Node"),
    ]),
]

STACK_LANGS = [
    ("HTML5", 96), ("CSS3", 95), ("JavaScript", 94), ("Python", 92), ("TypeScript", 90),
    ("C++", 85), ("SQL", 82), ("Java", 80), ("C", 78), ("Bash", 76),
]
STACK_WEBAPP = [
    ("Tailwind CSS", 94), ("React", 93), ("Motion", 92), ("Vite", 90),
    ("REST APIs", 87), ("Next.js", 86), ("Node.js", 85), ("GSAP", 84),
    ("Flutter", 83), ("Dart", 81), ("Firebase", 81), ("React Native", 79),
]
STACK_CREATIVE = [
    ("VS Code", 95), ("HTML5 Canvas", 92), ("Git & GitHub", 89), ("Figma", 88),
    ("After Effects", 88), ("Circuit Design", 86), ("Blender", 84), ("FFmpeg", 84),
    ("Arduino / ESP32", 83), ("3D Modeling", 82), ("Linux", 77), ("Three.js", 75),
]

MARQUEE_1 = [
    ("JavaScript", "#F7DF1E"), ("TypeScript", "#3178C6"), ("Python", "#3776AB"),
    ("HTML5", "#E34F26"), ("CSS3", "#38BDF8"), ("C++", "#659AD2"),
    ("C", "#94A3B8"), ("Java", "#F59E0B"), ("SQL", "#60A5FA"),
    ("Bash", "#34D399"), ("React", "#61DAFB"), ("Next.js", "#94A3B8"),
    ("Node.js", "#68A063"), ("Vite", "#A78BFA"), ("Tailwind CSS", "#38BDF8"),
    ("Motion", "#7DD3FC"), ("GSAP", "#88CE02"),
]
MARQUEE_2 = [
    ("Flutter", "#54C5F8"), ("Dart", "#00B4AB"), ("React Native", "#61DAFB"),
    ("Firebase", "#FFCA28"), ("REST APIs", "#93C5FD"), ("HTML5 Canvas", "#38BDF8"),
    ("Three.js", "#C4B5FD"), ("Figma", "#F472B6"), ("Blender", "#FB923C"),
    ("After Effects", "#A78BFA"), ("Circuit Design", "#34D399"),
    ("Arduino / ESP32", "#2DD4BF"), ("3D Modeling", "#F97316"), ("FFmpeg", "#4ADE80"),
    ("Git & GitHub", "#94A3B8"), ("Linux", "#FBBF24"), ("VS Code", "#3B82F6"),
]

# Miller-projected hubs in original 1200x476 map coordinates (transformed inside viewBox crop!)
ORIGIN_HUB = ("Khowai, Tripura", 881.9, 237.8)
GLOBAL_HUBS = [
    ("Bengaluru", 838.8, 261.5, -18, 26, "cyan"),
    ("Singapore", 919.5, 285.6, 0, 26, "emerald"),
    ("Tokyo", 1029.8, 211.5, -2, -16, "cyan"),
    ("Sydney", 1065.4, 361.1, -6, 24, "indigo"),
    ("Dubai", 770.1, 235.3, -18, 24, "gold"),
    ("London", 599.6, 171.5, -12, -16, "indigo"),
    ("New York", 372.2, 199.5, 0, -16, "cyan"),
    ("San Francisco", 223.2, 206.6, 0, 24, "emerald"),
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def png_b64(img: Image.Image) -> str:
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def _extract_data_uri(html_text: str, marker: str) -> Image.Image:
    idx = html_text.find(marker)
    if idx == -1:
        raise ValueError(f"Could not locate marker {marker!r}")
    start = idx + len(marker)
    end = html_text.find('"', start)
    _, b64 = html_text[start:end].split(",", 1)
    return Image.open(io.BytesIO(base64.b64decode(b64)))


def prepare_media() -> Dict[str, str]:
    CERTS_OUT.mkdir(parents=True, exist_ok=True)
    METRICS_OUT.mkdir(parents=True, exist_ok=True)
    html_text = PORTFOLIO_HTML.read_text(encoding="utf-8") if PORTFOLIO_HTML.exists() else ""

    if PORTRAIT_OVERRIDE and PORTRAIT_OVERRIDE.exists():
        p = Image.open(PORTRAIT_OVERRIDE).convert("RGBA")
    else:
        p = _extract_data_uri(html_text, 'id="hero-portrait" src="').convert("RGBA")
    arr = np.array(p)
    ys, xs = np.where(arr[:, :, 3] > 20)
    top, left, right = int(ys.min()), int(xs.min()), int(xs.max())
    span_h = int(ys.max()) - top
    bottom = min(int(ys.max()), top + int(span_h * 0.54))
    pad = max(8, round(p.width * 0.02))
    p_crop = p.crop((max(0, left - pad), max(0, top - pad), min(p.width, right + pad), min(p.height, bottom)))
    target_h = 360
    target_w = round(p_crop.width * target_h / p_crop.height)
    p_res = p_crop.resize((target_w, target_h), Image.Resampling.LANCZOS)
    portrait_uri = f"data:image/png;base64,{png_b64(p_res)}"
    print(f"Portrait aperture: {p_res.size} -> {len(portrait_uri)//1024} KB b64")

    if MEDALS_OVERRIDE and MEDALS_OVERRIDE.exists():
        m = Image.open(MEDALS_OVERRIDE).convert("RGBA")
        m_arr = np.array(m)
        mid = m.width // 2
        raw_medals = []
        for key, x0, x1 in [("medal_district", 0, mid), ("medal_state", mid, m.width)]:
            sub = m_arr[:, x0:x1, :]
            mys, mxs = np.where(sub[:, :, 3] > 20)
            mc = Image.fromarray(
                sub[max(0, int(mys.min())):min(sub.shape[0], int(mys.max()) + 1),
                    max(0, int(mxs.min()) - 6):min(sub.shape[1], int(mxs.max()) + 7)],
                "RGBA",
            )
            raw_medals.append((key, mc))
    else:
        raw_medals = [
            ("medal_district", _extract_data_uri(html_text, 'medalDistrict: "').convert("RGBA")),
            ("medal_state", _extract_data_uri(html_text, 'medalState: "').convert("RGBA")),
        ]
    medals_uris: Dict[str, str] = {}
    for key, mc in raw_medals:
        mh = 276
        mw = round(mc.width * mh / mc.height)
        mr = mc.resize((mw, mh), Image.Resampling.LANCZOS)
        uri = f"data:image/png;base64,{png_b64(mr)}"
        medals_uris[key] = uri
        medals_uris[f"{key}_w"] = str(mw)
        medals_uris[f"{key}_h"] = str(mh)
        print(f"{key}: {mr.size} -> {len(uri)//1024} KB b64")

    cert_map = [
        ('certKhowai3rd: "', "cert-khowai-3rd.jpg", 960),
        ('cert52Kvs: "', "cert-52-kvs.jpg", 960),
        ('cert51Kvs: "', "cert-51-kvs.jpg", 960),
        ('cert32District: "', "cert-32-district.jpg", 860),
        ('cert32State: "', "cert-32-state.jpg", 860),
    ]
    for marker, dst_name, max_w in cert_map:
        dst = CERTS_OUT / dst_name
        im = _extract_data_uri(html_text, marker).convert("RGB")
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.Resampling.LANCZOS)
        im.save(dst, format="JPEG", quality=82, optimize=True, progressive=True)

    return {
        "portrait": portrait_uri,
        "portrait_w": str(target_w),
        "portrait_h": str(target_h),
        **medals_uris,
    }


def hud_brackets(x: float, y: float, w: float, h: float, color: str, size: float = 14, sw: float = 1.8, op: float = 0.65) -> str:
    return (
        f'<g fill="none" stroke="{color}" stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="square">'
        f'<path d="M{x} {y+size} V{y} H{x+size}"/>'
        f'<path d="M{x+w-size} {y} H{x+w} V{y+size}"/>'
        f'<path d="M{x} {y+h-size} V{y+h} H{x+size}"/>'
        f'<path d="M{x+w-size} {y+h} H{x+w} V{y+h-size}"/>'
        f"</g>"
    )


def svg_wrap(w: int, h: int, label: str, defs: str, styles: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}">\n'
        f"<defs>\n{defs}\n</defs>\n"
        f"<style><![CDATA[\n{styles}\n"
        f"@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; transition: none !important; }} }}\n"
        f"]]></style>\n"
        f"{body}\n</svg>\n"
    )


def write_svg(path: Path, content: str) -> None:
    ET.fromstring(content.encode("utf-8"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# 1. PHONE-FIRST HERO (760x392 -> huge crisp portrait + legible text on phone!)
# ---------------------------------------------------------------------------
def build_hero(theme_name: str, media: Dict[str, str]) -> str:
    t = THEMES[theme_name]
    W, H = 760, 412
    pw, ph = int(media["portrait_w"]), int(media["portrait_h"])
    ax, ay, aw, ah, ch = 30, 58, 224, 246, 22
    ap_poly = (
        f"{ax+ch},{ay} {ax+aw-ch},{ay} {ax+aw},{ay+ch} {ax+aw},{ay+ah-ch} "
        f"{ax+aw-ch},{ay+ah} {ax+ch},{ay+ah} {ax},{ay+ah-ch} {ax},{ay+ch}"
    )
    draw_h = 238
    draw_w = round(pw * draw_h / ph)
    px = ax + (aw - draw_w) // 2
    py = ay + ah - draw_h + 4

    defs = f"""
    <linearGradient id="hd-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{t['bg']}"/><stop offset="55%" stop-color="{t['bg2']}"/><stop offset="100%" stop-color="{t['bg']}"/></linearGradient>
    <radialGradient id="hd-gl-c" cx="20%" cy="46%" r="40%"><stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{t['glow_c']}"/><stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/></radialGradient>
    <radialGradient id="hd-gl-i" cx="84%" cy="22%" r="42%"><stop offset="0%" stop-color="{t['indigo']}" stop-opacity="{t['glow_i']}"/><stop offset="100%" stop-color="{t['indigo']}" stop-opacity="0"/></radialGradient>
    <linearGradient id="hd-ap-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{t['elevated']}"/><stop offset="100%" stop-color="{t['bg']}"/></linearGradient>
    <linearGradient id="hd-btn" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{t['cyan']}"/><stop offset="100%" stop-color="{t['indigo']}"/></linearGradient>
    <linearGradient id="hd-scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/><stop offset="50%" stop-color="{t['cyan']}" stop-opacity="0.34"/><stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/></linearGradient>
    <pattern id="hd-grid" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0 L0 0 0 44" fill="none" stroke="{t['grid_line']}" stroke-width="1"/></pattern>
    <clipPath id="hd-clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
    <clipPath id="hd-ap-clip"><polygon points="{ap_poly}"/></clipPath>
    """
    styles = f"""
    .sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }} .serif {{ font-family: {FONT_SERIF}; font-style: italic; }}
    @keyframes scanAp {{ 0% {{ transform: translateY(-20px); opacity: 0; }} 15%, 85% {{ opacity: 0.9; }} 100% {{ transform: translateY(250px); opacity: 0; }} }}
    @keyframes rotSlow {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @keyframes feed1 {{ 0%, 29% {{ opacity: 1; }} 34%, 96% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
    @keyframes feed2 {{ 0%, 31% {{ opacity: 0; }} 36%, 62% {{ opacity: 1; }} 67%, 100% {{ opacity: 0; }} }}
    @keyframes feed3 {{ 0%, 64% {{ opacity: 0; }} 69%, 95% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    @keyframes fadeR {{ from {{ opacity: 0; transform: translateX(10px); }} to {{ opacity: 1; transform: translateX(0); }} }}
    .sc-ap {{ animation: scanAp 4.6s ease-in-out infinite; }}
    .orb {{ transform-origin: 142px 181px; animation: rotSlow 28s linear infinite; }}
    .pl {{ animation: pulse 2s ease-in-out infinite; }}
    .f1 {{ animation: feed1 9s ease-in-out infinite; }} .f2 {{ animation: feed2 9s ease-in-out infinite; }} .f3 {{ animation: feed3 9s ease-in-out infinite; }}
    .fr {{ opacity: 0; animation: fadeR 0.65s cubic-bezier(0.22,1,0.36,1) 0.1s forwards; }}
    """
    body = f"""
    <g clip-path="url(#hd-clip)">
      <rect width="{W}" height="{H}" rx="20" fill="url(#hd-bg)"/>
      <rect width="{W}" height="{H}" fill="url(#hd-grid)"/>
      <rect width="{W}" height="{H}" fill="url(#hd-gl-c)"/>
      <rect width="{W}" height="{H}" fill="url(#hd-gl-i)"/>

      <!-- Top telemetry bar -->
      <line x1="0" y1="36" x2="{W}" y2="36" stroke="{t['border']}" stroke-width="1"/>
      <text class="mono" x="24" y="23" font-size="11.5" font-weight="600" letter-spacing="1.2" fill="{t['cyan']}">COMMAND_DECK // AYUSH1M321</text>
      <text class="mono" x="{W-24}" y="23" text-anchor="end" font-size="11.5" font-weight="600" fill="{t['emerald']}">TRIPURA, IN · IST</text>

      <!-- Targeting ring behind aperture -->
      <g class="orb" fill="none"><circle cx="142" cy="181" r="134" stroke="{t['indigo']}" stroke-width="1.2" stroke-opacity="0.34" stroke-dasharray="6 9"/><circle cx="276" cy="181" r="4" fill="{t['cyan']}"/><circle cx="8" cy="181" r="3.2" fill="{t['gold']}"/></g>

      <!-- Left Biometric Portrait Aperture -->
      <polygon points="{ap_poly}" fill="url(#hd-ap-bg)" stroke="{t['cyan']}" stroke-width="2" stroke-opacity="0.75"/>
      <g clip-path="url(#hd-ap-clip)">
        <image href="{media['portrait']}" x="{px}" y="{py}" width="{draw_w}" height="{draw_h}" preserveAspectRatio="xMidYMax meet"/>
        <rect class="sc-ap" x="{ax}" y="{ay}" width="{aw}" height="22" fill="url(#hd-scan)"/>
      </g>
      <rect x="44" y="286" width="196" height="26" rx="13" fill="{t['badge_bg']}" fill-opacity="0.94" stroke="{t['emerald']}" stroke-opacity="0.7" stroke-width="1.2"/>
      <circle class="pl" cx="62" cy="299" r="4" fill="{t['emerald']}"/>
      <text class="mono" x="75" y="303" font-size="10.8" font-weight="700" letter-spacing="0.8" fill="{t['emerald']}">VERIFIED · 16+ · IN</text>

      <!-- Right Column (outer <g> holds translate, inner <g> runs CSS animation) -->
      <g transform="translate(278, 56)"><g class="fr">
        <rect width="232" height="26" rx="13" fill="{t['surface']}" stroke="{t['indigo']}" stroke-opacity="0.55"/>
        <text class="mono" x="116" y="17" text-anchor="middle" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="{t['indigo']}">ORBITAL PROFILE · v2026</text>

        <text class="sans" x="0" y="76" font-size="52" font-weight="700" letter-spacing="-1.4" fill="{t['ink']}">Ayush Das</text>
        <text class="sans" x="0" y="110" font-size="21" font-weight="600" fill="{t['ink_soft']}">Code. Circuits. <tspan class="serif" fill="{t['cyan']}" font-size="24">Visual Systems.</tspan></text>

        <!-- Teaser pitch (2 clean bold lines) -->
        <text class="sans" x="0" y="144" font-size="15.2" fill="{t['muted']}">Quick telemetry brief. Full PixelReveal canvas, scroll</text>
        <text class="sans" x="0" y="165" font-size="15.2" fill="{t['muted']}">reel &amp; twine gallery live on my interactive portfolio.</text>

        <!-- Pill stat trio -->
        <rect x="0" y="184" width="138" height="32" rx="8" fill="{t['surface']}" stroke="{t['cyan']}" stroke-opacity="0.45"/>
        <text class="mono" x="69" y="204.5" text-anchor="middle" font-size="12" font-weight="700" fill="{t['cyan']}">12 SKILLS</text>

        <rect x="150" y="184" width="138" height="32" rx="8" fill="{t['surface']}" stroke="{t['emerald']}" stroke-opacity="0.45"/>
        <text class="mono" x="219" y="204.5" text-anchor="middle" font-size="12" font-weight="700" fill="{t['emerald']}">34+ TOOLS</text>

        <rect x="300" y="184" width="152" height="32" rx="8" fill="{t['surface']}" stroke="{t['gold']}" stroke-opacity="0.5"/>
        <text class="mono" x="376" y="204.5" text-anchor="middle" font-size="12" font-weight="700" fill="{t['gold']}">2 GOLD · 5+1</text>

        <!-- Big thumb-friendly CTA -->
        <rect x="0" y="232" width="452" height="48" rx="14" fill="url(#hd-btn)"/>
        <text class="sans" x="226" y="262" text-anchor="middle" font-size="17" font-weight="700" fill="{t['btn_ink']}">Explore Interactive Portfolio  ↗</text>
      </g></g>

      <!-- Full-width bottom CLI status strip (large crisp font on phones!) -->
      <rect x="30" y="346" width="700" height="44" rx="11" fill="{t['code_bg']}" stroke="{t['border_hi']}" stroke-width="1.2"/>
      <text class="mono" x="48" y="373" font-size="14.5" font-weight="700" fill="{t['emerald']}">$</text>
      <g class="mono" font-size="13.8" font-weight="600" fill="#E2E8F0">
        <text class="f1" x="68" y="373">web/app → React · TypeScript · Flutter · Node.js · Firebase</text>
        <text class="f2" x="68" y="373">visual  → After Effects VFX · Blender 3D · Arduino / PCB</text>
        <text class="f3" x="68" y="373">honors  → 2× Gold Medals · Next Cert 09 Jan 2027 (T−{DAYS_LEFT}D)</text>
      </g>

      <rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="20" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
      {hud_brackets(14, 44, W-28, H-56, t['cyan'], size=16, sw=1.8, op=0.62)}
    </g>
    """
    return svg_wrap(W, H, "Ayush Das — Orbital Command Deck Hero (Mobile Optimized)", defs, styles, body)


# ---------------------------------------------------------------------------
# 2. ANIMATED WORLD MAP (Compact 960x484 viewBox -> HUGE city labels on phone!)
# ---------------------------------------------------------------------------
def build_world_map(theme_name: str, land_path: str) -> str:
    t = THEMES[theme_name]
    W, H = 960, 468
    sx, sy = W / 1200.0, H / 476.0
    # Use inner <g transform="scale(0.8, 0.983)">? Better: transform projected points cleanly in Python?
    # Even cleaner: wrap entire 1200x476 map coordinates in nested <svg viewBox="30 48 1140 374" ...>
    ox, oy = ORIGIN_HUB[1], ORIGIN_HUB[2]
    grat = [f'<line x1="{gx}" y1="62" x2="{gx}" y2="418" stroke="{t["grid_line"]}" stroke-width="1.1"/>' for gx in range(46, 1155, 110)]
    grat += [f'<line x1="46" y1="{gy}" x2="1154" y2="{gy}" stroke="{t["grid_line"]}" stroke-width="1.1"/>' for gy in range(82, 418, 62)]

    arcs_svg, hubs_svg = [], []
    for i, (name, hx, hy, lx, ly, ckey) in enumerate(GLOBAL_HUBS):
        col = t[ckey]
        mx = (ox + hx) / 2.0
        my = min(oy, hy) - min(135.0, max(32.0, math.hypot(hx - ox, hy - oy) * 0.28))
        d = f"M{ox:.1f},{oy:.1f} Q{mx:.1f},{my:.1f} {hx:.1f},{hy:.1f}"
        dur, delay, pid = 2.8 + (i % 4) * 0.55, i * 0.42, f"arc-{i}"
        arcs_svg.append(
            f'<path id="{pid}" d="{d}" fill="none" stroke="{col}" stroke-width="1.6" stroke-opacity="0.28" stroke-dasharray="5 5"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.8" stroke-opacity="0.92" stroke-dasharray="48 900" stroke-linecap="round">'
            f'<animate attributeName="stroke-dashoffset" from="48" to="-900" dur="{dur:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite"/></path>'
            f'<circle r="4.6" fill="{col}"><animateMotion dur="{dur:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite" rotate="auto"><mpath href="#{pid}"/></animateMotion></circle>'
        )
        anchor = "middle" if lx == 0 else ("start" if lx > 0 else "end")
        hubs_svg.append(
            f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="5" fill="none" stroke="{col}" stroke-width="1.8">'
            f'<animate attributeName="r" values="5;16;5" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.9;0;0.9" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="5.2" fill="{col}" stroke="{t["ocean"]}" stroke-width="1.8"/>'
            f'<text class="mono" x="{hx+lx:.1f}" y="{hy+ly:.1f}" text-anchor="{anchor}" font-size="14.5" font-weight="700" fill="{t["ink"]}" stroke="{t["ocean"]}" stroke-width="4.5" paint-order="stroke" stroke-linejoin="round">{esc(name)}</text>'
        )
    sat_path = "M46,336 C320,82 780,74 1154,300"
    defs = f"""
    <linearGradient id="wm-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{t['surface']}"/><stop offset="100%" stop-color="{t['ocean']}"/></linearGradient>
    <radialGradient id="wm-orig-glow" cx="74%" cy="52%" r="25%"><stop offset="0%" stop-color="{t['gold']}" stop-opacity="0.3"/><stop offset="60%" stop-color="{t['cyan']}" stop-opacity="0.09"/><stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/></radialGradient>
    <linearGradient id="wm-radar" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/><stop offset="50%" stop-color="{t['cyan']}" stop-opacity="0.12"/><stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/></linearGradient>
    <pattern id="wm-land-dots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="3.5" cy="3.5" r="1.4" fill="{t['dot_land']}" fill-opacity="0.5"/></pattern>
    <clipPath id="wm-clip"><rect x="18" y="60" width="924" height="352" rx="14"/></clipPath>
    """
    styles = f"""
    .sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}
    @keyframes radarX {{ 0% {{ transform: translateX(-180px); }} 100% {{ transform: translateX(1320px); }} }}
    @keyframes ping {{ 0% {{ r: 8; opacity: 0.95; }} 100% {{ r: 44; opacity: 0; }} }}
    .rdr {{ animation: radarX 9.5s linear infinite; }}
    .p1 {{ animation: ping 2.6s ease-out infinite; }} .p2 {{ animation: ping 2.6s ease-out 0.86s infinite; }} .p3 {{ animation: ping 2.6s ease-out 1.72s infinite; }}
    """
    body = f"""
    <rect width="{W}" height="{H}" rx="20" fill="url(#wm-bg)" stroke="{t['border']}" stroke-width="1.5"/>
    <text class="mono" x="26" y="38" font-size="14" font-weight="700" letter-spacing="1.4" fill="{t['cyan']}">// GLOBAL SIGNAL WORLD MAP</text>
    <text class="mono" x="{W-26}" y="38" text-anchor="end" font-size="13" font-weight="700" fill="{t['gold']}">24.07°N, 91.60°E · TRIPURA, IN</text>

    <g clip-path="url(#wm-clip)">
      <rect x="18" y="60" width="924" height="352" rx="14" fill="{t['ocean']}" stroke="{t['border']}" stroke-width="1.2"/>
      <svg x="18" y="60" width="924" height="352" viewBox="36 56 1128 368" preserveAspectRatio="xMidYMid meet">
        {"".join(grat)}
        <rect x="42" y="58" width="1116" height="364" fill="url(#wm-orig-glow)"/>
        <path d="{land_path}" fill="{t['land_fill']}" stroke="{t['land_stroke']}" stroke-width="1.1" stroke-linejoin="round"/>
        <path d="{land_path}" fill="url(#wm-land-dots)"/>
        <line x1="46" y1="289" x2="1154" y2="289" stroke="{t['gold']}" stroke-opacity="0.26" stroke-width="1.3" stroke-dasharray="7 7"/>
        <rect class="rdr" x="0" y="54" width="150" height="370" fill="url(#wm-radar)"/>
        <path id="sat-orbit" d="{sat_path}" fill="none" stroke="{t['indigo']}" stroke-width="1.4" stroke-opacity="0.38" stroke-dasharray="4 8"/>
        <g><circle r="7" fill="{t['indigo']}" opacity="0.35"/><circle r="3.6" fill="{t['ink']}"/><animateMotion dur="15s" repeatCount="indefinite" rotate="auto"><mpath href="#sat-orbit"/></animateMotion></g>
        {"".join(arcs_svg)}{"".join(hubs_svg)}
        <circle class="p1" cx="{ox:.1f}" cy="{oy:.1f}" r="8" fill="none" stroke="{t['gold']}" stroke-width="2.4"/>
        <circle class="p2" cx="{ox:.1f}" cy="{oy:.1f}" r="8" fill="none" stroke="{t['cyan']}" stroke-width="1.8"/>
        <circle class="p3" cx="{ox:.1f}" cy="{oy:.1f}" r="8" fill="none" stroke="{t['gold']}" stroke-width="1.5"/>
        <circle cx="{ox:.1f}" cy="{oy:.1f}" r="9" fill="{t['gold']}" stroke="{t['ocean']}" stroke-width="2.6"/>
        <g transform="translate({ox-110:.1f}, {oy-112:.1f})">
          <line x1="110" y1="104" x2="110" y2="48" stroke="{t['gold']}" stroke-width="2" stroke-dasharray="4 3"/>
          <rect width="220" height="48" rx="10" fill="{t['badge_bg']}" fill-opacity="0.97" stroke="{t['gold']}" stroke-width="2"/>
          <text class="mono" x="110" y="21" text-anchor="middle" font-size="13.5" font-weight="700" fill="{t['gold']}">★ KHOWAI, TRIPURA</text>
          <text class="mono" x="110" y="38" text-anchor="middle" font-size="11.2" fill="{t['ink_soft']}">HOME BASE · INDIA</text>
        </g>
      </svg>
    </g>

    <g class="mono" font-size="12.5" font-weight="600" fill="{t['muted']}">
      <circle cx="34" cy="441" r="5" fill="{t['gold']}"/><text x="48" y="445">Tripura, IN</text>
      <circle cx="176" cy="441" r="5" fill="{t['cyan']}"/><text x="190" y="445">Global Nodes</text>
      <circle cx="332" cy="441" r="5" fill="{t['indigo']}"/><text x="346" y="445">Orbital Feed</text>
      <text x="{W-26}" y="445" text-anchor="end" fill="{t['emerald']}">● AVAILABLE WORLDWIDE · REMOTE</text>
    </g>
    {hud_brackets(10, 10, W-20, H-20, t['cyan'], size=16, sw=1.8, op=0.55)}
    """
    return svg_wrap(W, H, "Animated World Map — Live Signal Arcs from Khowai, Tripura, India", defs, styles, body)


# ---------------------------------------------------------------------------
# 3. PHONE-CRISP RAILS (760x48 with bold 13px labels)
# ---------------------------------------------------------------------------
RAILS = [
    ("00", "00 // GLOBAL WORLD MAP", "cyan"),
    ("01", "01 // LIVE PORTFOLIO TEASER", "indigo"),
    ("02", "02 // 12 CAPABILITY PILLARS", "cyan"),
    ("03", "03 // 34-TOOL STACK MATRIX", "emerald"),
    ("04", "04 // MEDALS & CERTIFICATES", "gold"),
    ("05", "05 // LIVE GITHUB TELEMETRY", "emerald"),
]


def build_rail(idx: str, label: str, ckey: str, theme_name: str) -> str:
    t = THEMES[theme_name]
    acc = t[ckey]
    W, H = 760, 48
    defs = f'<linearGradient id="rl3-{idx}" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{acc}" stop-opacity="0"/><stop offset="50%" stop-color="{acc}" stop-opacity="1"/><stop offset="100%" stop-color="{acc}" stop-opacity="0"/></linearGradient>'
    styles = f'.mono {{ font-family: {FONT_MONO}; }} @keyframes pkt {{ 0% {{ transform: translateX(0); opacity: 0; }} 10%, 90% {{ opacity: 1; }} 100% {{ transform: translateX(680px); opacity: 0; }} }} .p {{ animation: pkt 3.8s linear -{int(idx)*0.55:.1f}s infinite; }}'
    body = f"""
    <line x1="16" y1="24" x2="{W-16}" y2="24" stroke="{t['border']}" stroke-width="1.4"/>
    <g class="p"><rect x="0" y="22" width="80" height="4" rx="2" fill="url(#rl3-{idx})"/><circle cx="40" cy="24" r="3.6" fill="{acc}"/></g>
    <rect x="190" y="7" width="380" height="34" rx="17" fill="{t['surface']}" stroke="{acc}" stroke-opacity="0.55" stroke-width="1.3"/>
    <circle cx="214" cy="24" r="4.2" fill="{acc}"/>
    <text class="mono" x="380" y="28.5" text-anchor="middle" font-size="13.2" font-weight="700" letter-spacing="1.2" fill="{t['ink']}">{esc(label)}</text>
    <text class="mono" x="546" y="28.5" text-anchor="middle" font-size="13.5" font-weight="700" fill="{acc}">↓</text>
    """
    return svg_wrap(W, H, label, defs, styles, body)


# ---------------------------------------------------------------------------
# 4. PORTFOLIO TEASER — 3 STACKED FULL-WIDTH CARDS (Huge & effortless on phone!)
# ---------------------------------------------------------------------------
def build_portfolio_teaser(theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 760, 412
    cards = [
        ("PixelReveal Canvas", "Scatter &amp; morph mosaic pixels sampled live from my portrait using your cursor.", t["cyan"], "px"),
        ("Scroll-Scrubbed Studio Reel", "60fps rAF-lerped reel scrubbing smoothly forward &amp; reverse as you scroll.", t["indigo"], "reel"),
        ("Twine Polaroid Gallery", "Swinging hemp clothesline with pendulum physics &amp; zoomable certificates.", t["gold"], "twine"),
    ]
    styles = f"""
    .sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}
    @keyframes swayT {{ 0%, 100% {{ transform: rotate(-4deg); }} 50% {{ transform: rotate(4deg); }} }}
    @keyframes scrub {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(52px); }} }}
    @keyframes pxB {{ 0%, 100% {{ opacity: 0.25; }} 50% {{ opacity: 0.95; }} }}
    .swT {{ transform-origin: 48px 10px; animation: swayT 3.2s ease-in-out infinite; }}
    .scB {{ animation: scrub 3.6s ease-in-out infinite; }}
    .pb1 {{ animation: pxB 2.2s ease-in-out infinite; }} .pb2 {{ animation: pxB 2.2s ease-in-out 0.7s infinite; }}
    """
    out = []
    for i, (title, desc, col, kind) in enumerate(cards):
        cy = 62 + i * 112
        if kind == "px":
            icon = f'<rect x="8" y="8" width="18" height="18" rx="3" fill="{col}" class="pb1"/><rect x="32" y="8" width="18" height="18" rx="3" fill="{col}" opacity="0.4"/><rect x="56" y="8" width="18" height="18" rx="3" fill="{t["gold"]}" class="pb2"/><rect x="8" y="32" width="18" height="18" rx="3" fill="{col}" opacity="0.7"/><rect x="32" y="32" width="18" height="18" rx="3" fill="{t["emerald"]}" class="pb2"/><rect x="56" y="32" width="18" height="18" rx="3" fill="{col}" class="pb1"/>'
        elif kind == "reel":
            icon = f'<rect x="4" y="12" width="76" height="36" rx="8" fill="none" stroke="{col}" stroke-width="2"/><line x1="14" y1="30" x2="70" y2="30" stroke="{t["border_hi"]}" stroke-width="4" stroke-linecap="round"/><rect class="scB" x="12" y="21" width="8" height="18" rx="3" fill="{col}"/>'
        else:
            icon = f'<path d="M4 12 Q42 26 80 10" fill="none" stroke="{t["gold"]}" stroke-width="2.6"/><g class="swT"><rect x="32" y="14" width="32" height="38" rx="4" fill="#F4F1EA" stroke="{t["gold"]}" stroke-width="1.6"/></g>'
        out.append(
            f'<g transform="translate(24, {cy})">'
            f'<rect width="712" height="98" rx="14" fill="{t["bg"]}" stroke="{col}" stroke-opacity="0.45" stroke-width="1.3"/>'
            f'<rect x="0" y="16" width="4" height="66" rx="2" fill="{col}"/>'
            f'<text class="mono" x="24" y="28" font-size="11" font-weight="700" letter-spacing="1.2" fill="{col}">ONLY ON LIVE PORTFOLIO  ↗</text>'
            f'<text class="sans" x="24" y="55" font-size="22" font-weight="700" fill="{t["ink"]}">{esc(title)}</text>'
            f'<text class="sans" x="24" y="79" font-size="14.2" fill="{t["muted"]}">{desc}</text>'
            f'<g transform="translate(604, 19)">{icon}</g>'
            f'</g>'
        )
    body = f"""
    <rect width="{W}" height="{H}" rx="20" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
    <text class="mono" x="26" y="38" font-size="13.5" font-weight="700" letter-spacing="1.4" fill="{t['indigo']}">// TAP TO UNLOCK ON LIVE SITE</text>
    <text class="mono" x="{W-26}" y="38" text-anchor="end" font-size="12.5" font-weight="700" fill="{t['cyan']}">ayush1m321.github.io  ↗</text>
    {"".join(out)}
    {hud_brackets(10, 10, W-20, H-20, t['indigo'], size=14, sw=1.6, op=0.5)}
    """
    return svg_wrap(W, H, "What's Inside the Live Portfolio — Teaser Preview", "", styles, body)


# ---------------------------------------------------------------------------
# 5. CAPABILITIES — 2x2 GRID (Big readable cards on both phone & desktop!)
# ---------------------------------------------------------------------------
def build_capabilities(theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 760, 522
    styles = f".sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }} @keyframes dp {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }} .dp {{ animation: dp 2.4s ease-in-out infinite; }}"
    cards = []
    for i, (num, heading, ckey, items) in enumerate(PILLARS):
        col = t[ckey]
        gx = 24 + (i % 2) * 364
        gy = 58 + (i // 2) * 224
        rows = [
            f'<rect x="14" y="{54+ri*49}" width="320" height="42" rx="9" fill="{t["elevated"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="14" y="{62+ri*49}" width="3.5" height="26" rx="1.8" fill="{col}"/>'
            f'<text class="sans" x="28" y="{73+ri*49}" font-size="14.8" font-weight="700" fill="{t["ink"]}">{esc(nm)}</text>'
            f'<text class="mono" x="28" y="{89+ri*49}" font-size="10.8" fill="{t["muted"]}">{esc(tl)}</text>'
            for ri, (nm, tl) in enumerate(items)
        ]
        cards.append(
            f'<g transform="translate({gx}, {gy})">'
            f'<rect width="348" height="208" rx="14" fill="{t["bg"]}" stroke="{col}" stroke-opacity="0.44" stroke-width="1.2"/>'
            f'<circle class="dp" cx="22" cy="26" r="4.5" fill="{col}"/>'
            f'<text class="mono" x="36" y="30.5" font-size="13" font-weight="700" letter-spacing="1.0" fill="{col}">{num} · {esc(heading)}</text>'
            f'<line x1="14" y1="44" x2="334" y2="44" stroke="{t["border"]}" stroke-width="1"/>'
            + "".join(rows) + "</g>"
        )
    body = f"""
    <rect width="{W}" height="{H}" rx="20" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
    <text class="mono" x="26" y="36" font-size="13.5" font-weight="700" letter-spacing="1.4" fill="{t['cyan']}">// 12 CORE CAPABILITIES</text>
    <text class="mono" x="{W-26}" y="36" text-anchor="end" font-size="11.5" fill="{t['muted']}">ART · CODE · VFX · PCB</text>
    {"".join(cards)}
    {hud_brackets(10, 10, W-20, H-20, t['cyan'], size=14, sw=1.6, op=0.5)}
    """
    return svg_wrap(W, H, "12 Core Capabilities in 2x2 Grid", "", styles, body)


# ---------------------------------------------------------------------------
# 6. MARQUEE + 34-TOOL LED STACK HUB (2-column + full-width bottom = readable!)
# ---------------------------------------------------------------------------
def build_marquee(theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 760, 118

    def track(items, y, cls):
        pw, gap = 166, 12
        stride = pw + gap
        tw = len(items) * stride
        out = [
            f'<rect x="{rep*tw+i*stride}" y="{y}" width="{pw}" height="40" rx="20" fill="{t["elevated"]}" stroke="{t["border"]}" stroke-width="1.2"/>'
            f'<circle cx="{rep*tw+i*stride+20}" cy="{y+20}" r="5" fill="{dc}"/>'
            f'<text class="mono" x="{rep*tw+i*stride+34}" y="{y+25}" font-size="13.8" font-weight="700" fill="{t["ink_soft"]}">{esc(nm)}</text>'
            for rep in range(2) for i, (nm, dc) in enumerate(items)
        ]
        return f'<g class="{cls}">{"".join(out)}</g>', tw

    t1, w1 = track(MARQUEE_1, 13, "mq1")
    t2, w2 = track(MARQUEE_2, 65, "mq2")
    defs = f'<linearGradient id="mql" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{t["bg"]}"/><stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0"/></linearGradient><linearGradient id="mqr" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{t["bg"]}" stop-opacity="0"/><stop offset="100%" stop-color="{t["bg"]}"/></linearGradient><clipPath id="mqc"><rect width="{W}" height="{H}" rx="16"/></clipPath>'
    styles = f'.mono {{ font-family: {FONT_MONO}; }} @keyframes ml {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{w1}px); }} }} @keyframes mr {{ from {{ transform: translateX(-{w2}px); }} to {{ transform: translateX(0); }} }} .mq1 {{ animation: ml 36s linear infinite; }} .mq2 {{ animation: mr 40s linear infinite; }}'
    return svg_wrap(W, H, "Animated Dual-Row Tech Marquee", defs, styles, f'<g clip-path="url(#mqc)"><rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.3"/>{t1}{t2}<rect width="60" height="{H}" fill="url(#mql)"/><rect x="{W-60}" width="60" height="{H}" fill="url(#mqr)"/></g>')


def build_stack_hub(theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 760, 694
    styles = f".sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}"

    def render_row(x_off, y, name, lvl, col, name_x=16, led_x=154, pct_x=332):
        lit = round(lvl / 10)
        leds = "".join(f'<rect x="{x_off+led_x+k*13}" y="{y+1:.1f}" width="9.5" height="9.5" rx="2" fill="{col if k<lit else t["led_off"]}" opacity="{0.95 if k<lit else 0.72}"/>' for k in range(10))
        return f'<text class="sans" x="{x_off+name_x}" y="{y+10:.1f}" font-size="13.8" font-weight="700" fill="{t["ink"]}">{esc(name)}</text>{leds}<text class="mono" x="{x_off+pct_x}" y="{y+10:.1f}" text-anchor="end" font-size="12" font-weight="700" fill="{t["muted"]}">{lvl}%</text>'

    # Top row: Languages (10) left + Web & App (12) right
    top_left = [render_row(24, 114 + ri * 28, nm, lv, t["cyan"], led_x=154, pct_x=332) for ri, (nm, lv) in enumerate(STACK_LANGS)]
    top_right = [render_row(388, 114 + ri * 28, nm, lv, t["indigo"], led_x=154, pct_x=332) for ri, (nm, lv) in enumerate(STACK_WEBAPP)]
    # Bottom full-width 2x6 card: Creative, 3D & Hardware (12)
    bot_items = [render_row(24 + (i // 6) * 356, 514 + (i % 6) * 26, nm, lv, t["emerald"], led_x=156, pct_x=336) for i, (nm, lv) in enumerate(STACK_CREATIVE)]

    body = f"""
    <rect width="{W}" height="{H}" rx="20" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
    <text class="mono" x="26" y="36" font-size="13.5" font-weight="700" letter-spacing="1.4" fill="{t['emerald']}">// LED TELEMETRY · ALL 34 TOOLS</text>
    <text class="mono" x="{W-26}" y="36" text-anchor="end" font-size="11.5" fill="{t['muted']}">10-SEG LEVEL</text>

    <!-- Languages Card -->
    <rect x="24" y="56" width="348" height="394" rx="14" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
    <circle cx="46" cy="80" r="4.5" fill="{t['cyan']}"/>
    <text class="mono" x="60" y="85" font-size="12.5" font-weight="700" fill="{t['cyan']}">LANGUAGES · 10</text>
    <line x1="40" y1="98" x2="356" y2="98" stroke="{t['border']}"/>
    {"".join(top_left)}

    <!-- Web & App Card -->
    <rect x="388" y="56" width="348" height="394" rx="14" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
    <circle cx="410" cy="80" r="4.5" fill="{t['indigo']}"/>
    <text class="mono" x="424" y="85" font-size="12.5" font-weight="700" fill="{t['indigo']}">WEB &amp; APP · 12</text>
    <line x1="404" y1="98" x2="720" y2="98" stroke="{t['border']}"/>
    {"".join(top_right)}

    <!-- Creative, 3D & Hardware Full-Width Card -->
    <rect x="24" y="464" width="712" height="210" rx="14" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.2"/>
    <circle cx="46" cy="488" r="4.5" fill="{t['emerald']}"/>
    <text class="mono" x="60" y="493" font-size="12.5" font-weight="700" fill="{t['emerald']}">CREATIVE, 3D &amp; HARDWARE · 12</text>
    <line x1="40" y1="504" x2="720" y2="504" stroke="{t['border']}"/>
    {"".join(bot_items)}

    {hud_brackets(10, 10, W-20, H-20, t['emerald'], size=14, sw=1.6, op=0.45)}
    """
    return svg_wrap(W, H, "34-Tool LED Telemetry Matrix (Mobile Optimized)", "", styles, body)


# ---------------------------------------------------------------------------
# 7. HONORS MEDALS VAULT (Compact 760x392 -> big shiny medals on phones!)
# ---------------------------------------------------------------------------
def build_medals(theme_name: str, media: Dict[str, str]) -> str:
    t = THEMES[theme_name]
    W, H = 760, 392
    mw_d, mh_d = int(media["medal_district_w"]), int(media["medal_district_h"])
    mw_s, mh_s = int(media["medal_state_w"]), int(media["medal_state_h"])
    defs = f'<linearGradient id="m3-bg" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{t["bg"]}"/><stop offset="50%" stop-color="{t["surface"]}"/><stop offset="100%" stop-color="{t["bg"]}"/></linearGradient><linearGradient id="m3-gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#FFF" stop-opacity="0"/><stop offset="50%" stop-color="#FFF7D6" stop-opacity="0.52"/><stop offset="100%" stop-color="#FFF" stop-opacity="0"/></linearGradient><clipPath id="gcl3"><circle cx="0" cy="{round(mh_d*0.76)}" r="{round(mw_d*0.45)}"/></clipPath><clipPath id="gcr3"><circle cx="0" cy="{round(mh_s*0.76)}" r="{round(mw_s*0.45)}"/></clipPath>'
    styles = f'.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }} @keyframes swL {{ 0%, 100% {{ transform: rotate(-2.4deg); }} 50% {{ transform: rotate(2.4deg); }} }} @keyframes swR {{ 0%, 100% {{ transform: rotate(2.2deg); }} 50% {{ transform: rotate(-2.2deg); }} }} @keyframes swp {{ 0% {{ transform: translateX(-160px) skewX(-20deg); }} 55%, 100% {{ transform: translateX(200px) skewX(-20deg); }} }} .ml {{ transform-origin: 0 0; animation: swL 4.6s ease-in-out infinite; }} .mr {{ transform-origin: 0 0; animation: swR 5.1s ease-in-out -1.5s infinite; }} .gl {{ animation: swp 4.2s ease-in-out infinite; }} .gr {{ animation: swp 4.7s ease-in-out 1.4s infinite; }}'

    def pod(cx, uri, mw, mh, cls, gcls, gclip, tag, title, acc):
        return f'<g transform="translate({cx}, 56)"><circle cx="0" cy="0" r="7" fill="{t["gold"]}" stroke="#784E0A" stroke-width="2"/><g class="{cls}"><image href="{uri}" x="{-mw//2}" y="0" width="{mw}" height="{mh}" preserveAspectRatio="xMidYMin meet"/><g clip-path="url(#{gclip})"><rect class="{gcls}" x="-28" y="{round(mh*0.76)-76}" width="48" height="152" fill="url(#m3-gl)"/></g></g></g><text class="mono" x="{cx}" y="352" text-anchor="middle" font-size="11.2" font-weight="700" fill="{acc}">{esc(tag)}</text><text class="sans" x="{cx}" y="372" text-anchor="middle" font-size="14.5" font-weight="700" fill="{t["ink"]}">{esc(title)}</text>'

    body = f"""
    <rect width="{W}" height="{H}" rx="20" fill="url(#m3-bg)" stroke="{t['border']}" stroke-width="1.5"/>
    <text class="mono" x="26" y="34" font-size="13" font-weight="700" letter-spacing="1.4" fill="{t['gold']}">// 2 GOLD SCIENCE MEDALS</text>
    <text class="mono" x="{W-26}" y="34" text-anchor="end" font-size="11.5" font-weight="700" fill="{t['cyan']}">NEXT: 09 JAN · T−{DAYS_LEFT}D</text>
    <line x1="60" y1="56" x2="{W-60}" y2="56" stroke="{t['gold']}" stroke-width="2.2" stroke-opacity="0.5"/>
    {pod(165, media['medal_district'], mw_d, mh_d, "ml", "gl", "gcl3", "GOLD · BLUE RIBBON", "32nd District CSC 2026", t['cyan'])}
    {pod(595, media['medal_state'], mw_s, mh_s, "mr", "gr", "gcr3", "GOLD · YELLOW RIBBON", "32nd State CSC 2026", t['gold'])}
    <g transform="translate(274, 114)">
      <rect width="212" height="174" rx="14" fill="{t['surface']}" stroke="{t['gold']}" stroke-opacity="0.5" stroke-width="1.4"/>
      <text class="mono" x="106" y="32" text-anchor="middle" font-size="10.8" font-weight="700" letter-spacing="1.2" fill="{t['gold']}">SCIENCE HONORS</text>
      <text class="sans" x="106" y="68" text-anchor="middle" font-size="25" font-weight="700" fill="{t['ink']}">2 Gold</text>
      <text class="mono" x="106" y="92" text-anchor="middle" font-size="11.2" fill="{t['cyan']}">3rd · BVP 2026–27</text>
      <text class="mono" x="106" y="111" text-anchor="middle" font-size="11.2" fill="{t['muted']}">2× KVS Regional</text>
      <rect x="20" y="128" width="172" height="30" rx="8" fill="{t['elevated']}" stroke="{t['gold']}" stroke-opacity="0.55"/>
      <text class="mono" x="106" y="147.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="{t['gold']}">NEXT: 09 JAN 2027</text>
    </g>
    {hud_brackets(10, 10, W-20, H-20, t['gold'], size=14, sw=1.6, op=0.5)}
    """
    return svg_wrap(W, H, "Dual Gold Science Medals Vault (Mobile Optimized)", defs, styles, body)


def build_upcoming_cert(theme_name: str) -> str:
    """Matches exact portrait aspect ratio of cert-32-state.jpg (860x1240 ≈ 0.694) -> ZERO stretch!"""
    t = THEMES[theme_name]
    W, H = 430, 620
    status = f"T−{DAYS_LEFT:02d} DAYS" if DAYS_LEFT > 0 else "UNLOCKED!"
    defs = f'<linearGradient id="up3" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{t["surface"]}"/><stop offset="100%" stop-color="{t["elevated"]}"/></linearGradient><clipPath id="uc3"><rect width="{W}" height="{H}" rx="20"/></clipPath>'
    styles = f'.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }} @keyframes ring3 {{ 0% {{ r: 52; opacity: 0.72; }} 100% {{ r: 96; opacity: 0; }} }} .rg {{ animation: ring3 2.4s ease-out infinite; }}'
    body = f"""
    <g clip-path="url(#uc3)">
      <rect width="{W}" height="{H}" rx="20" fill="url(#up3)" stroke="{t['gold']}" stroke-opacity="0.65" stroke-width="2.6" stroke-dasharray="12 7"/>
      <rect x="75" y="42" width="280" height="38" rx="19" fill="{t['elevated']}" stroke="{t['gold']}" stroke-opacity="0.65" stroke-width="1.6"/>
      <text class="mono" x="215" y="66" text-anchor="middle" font-size="14.5" font-weight="700" letter-spacing="1.4" fill="{t['gold']}">NEXT DROP: 09 JAN 2027</text>
      <circle class="rg" cx="215" cy="240" r="52" fill="none" stroke="{t['gold']}" stroke-width="2.4"/>
      <circle cx="215" cy="240" r="56" fill="{t['elevated']}" stroke="{t['gold']}" stroke-width="2.4"/>
      <g transform="translate(215, 240) scale(1.6)" fill="none" stroke="{t['gold']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M-12 -14 h24 v12 c0 9-5 14-12 14 s-12-5-12-14 z"/><path d="M-12 -10 h-6 c0 7 2 10 6 10"/><path d="M12 -10 h6 c0 7-2 10-6 10"/><line x1="0" y1="12" x2="0" y2="19"/><line x1="-9" y1="19" x2="9" y2="19"/></g>
      <text class="mono" x="215" y="362" text-anchor="middle" font-size="13.8" font-weight="700" letter-spacing="1.4" fill="{t['cyan']}">VAULT SLOT #06</text>
      <text class="sans" x="215" y="406" text-anchor="middle" font-size="32" font-weight="700" fill="{t['ink']}">Next Certificate</text>
      <text class="sans" x="215" y="438" text-anchor="middle" font-size="18.5" fill="{t['muted']}">Arriving 09 January 2027</text>
      <rect x="52" y="476" width="326" height="82" rx="16" fill="{t['bg']}" stroke="{t['gold']}" stroke-opacity="0.6" stroke-width="1.8"/>
      <text class="mono" x="215" y="520" text-anchor="middle" font-size="34" font-weight="700" fill="{t['gold']}">{esc(status)}</text>
      <text class="mono" x="215" y="544" text-anchor="middle" font-size="12.2" letter-spacing="1.2" fill="{t['muted']}">DAILY ACTIONS COUNTDOWN</text>
      {hud_brackets(14, 14, W-28, H-28, t['gold'], size=18, sw=2.0, op=0.6)}
    </g>
    """
    return svg_wrap(W, H, f"Upcoming Certificate — 09 January 2027 ({status})", defs, styles, body)


# ---------------------------------------------------------------------------
# 8. METRICS PLACEHOLDERS + PHONE-CRISP FOOTER
# ---------------------------------------------------------------------------
def build_metrics_placeholder(title: str, subtitle: str, badge: str, theme_name: str, kind: str) -> str:
    t = THEMES[theme_name]
    W, H = (760, 196) if kind == "snake" else (560, 234)
    defs = f'<linearGradient id="mps-{kind}" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{t["cyan"]}" stop-opacity="0"/><stop offset="50%" stop-color="{t["cyan"]}" stop-opacity="0.12"/><stop offset="100%" stop-color="{t["cyan"]}" stop-opacity="0"/></linearGradient><clipPath id="mpc-{kind}"><rect width="{W}" height="{H}" rx="16"/></clipPath>'
    styles = f'.mono {{ font-family: {FONT_MONO}; }} .sans {{ font-family: {FONT_SANS}; }} @keyframes sp_{kind} {{ 0% {{ transform: translateX(-140px); opacity: 0; }} 25%, 75% {{ opacity: 1; }} 100% {{ transform: translateX({W+140}px); opacity: 0; }} }} .sp {{ animation: sp_{kind} 5.4s ease-in-out infinite; }}'
    if kind == "iso":
        motif = "".join(f'<rect x="{250+c*34}" y="{198-((c*19+25)%72)}" width="22" height="{(c*19+25)%72}" rx="4" fill="{t["emerald"] if c%3 else t["cyan"]}" opacity="0.78"/>' for c in range(8))
    elif kind == "langs":
        segs = [(0, 146, "#E34F26", "HTML"), (152, 92, "#38BDF8", "CSS"), (250, 88, "#F7DF1E", "JS"), (344, 72, "#3178C6", "TS"), (422, 84, "#3776AB", "PY")]
        motif = "".join(f'<rect x="{26+x}" y="142" width="{w}" height="18" rx="5" fill="{c}"/>' for x, w, c, _ in segs) + "".join(f'<text class="mono" x="{28+x}" y="182" font-size="12.5" font-weight="700" fill="{t["muted"]}">{l}</text>' for x, w, c, l in segs)
    elif kind == "habits":
        pts = " ".join(f"{30+i*35},{202-[16,28,22,42,56,46,64,50,68,54,40,30,26,38,48][i]}" for i in range(15))
        motif = f'<polyline points="{pts}" fill="none" stroke="{t["indigo"]}" stroke-width="3.2" stroke-linejoin="round"/>'
    elif kind == "terminal":
        motif = f'<rect x="26" y="116" width="508" height="94" rx="10" fill="{t["code_bg"]}" stroke="{t["border"]}"/><text class="mono" x="42" y="144" font-size="13.5" fill="{t["emerald"]}">$ metrics --user Ayush1m321</text><text class="mono" x="42" y="168" font-size="12.2" fill="#94A3B8">&gt; Repo: Ayush1m321/ayush-portfolio (1★)</text><text class="mono" x="42" y="192" font-size="12.2" fill="#38BDF8">&gt; ayush1m321.github.io/ayush-portfolio</text>'
    else:
        motif = "".join(f'<rect x="{26+c*23}" y="{118+r*21}" width="18" height="15" rx="3.5" fill="{t["emerald"] if (r==1 and 8<=c<=22) else (t["cyan"] if (c*3+r)%7==0 else t["elevated"])}" opacity="0.86"/>' for r in range(3) for c in range(31))
    body = f'<g clip-path="url(#mpc-{kind})"><rect width="{W}" height="{H}" rx="16" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.4"/><rect x="26" y="22" width="186" height="26" rx="13" fill="{t["elevated"]}" stroke="{t["border_hi"]}"/><text class="mono" x="119" y="39" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1.0" fill="{t["cyan"]}">{esc(badge)}</text><text class="sans" x="26" y="76" font-size="24" font-weight="700" fill="{t["ink"]}">{esc(title)}</text><text class="mono" x="26" y="99" font-size="12.5" fill="{t["muted"]}">{esc(subtitle)}</text>{motif}<rect class="sp" x="0" y="0" width="110" height="{H}" fill="url(#mps-{kind})"/>{hud_brackets(10, 10, W-20, H-20, t["cyan"], size=13, sw=1.5, op=0.4)}</g>'
    return svg_wrap(W, H, title, defs, styles, body)


def build_footer(theme_name: str) -> str:
    t = THEMES[theme_name]
    W, H = 760, 186
    defs = f'<linearGradient id="ft3" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{t["cyan"]}"/><stop offset="50%" stop-color="{t["indigo"]}"/><stop offset="100%" stop-color="{t["emerald"]}"/></linearGradient>'
    styles = f".sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }} @keyframes fb {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }} .fb {{ animation: fb 2s infinite; }}"
    body = f"""
    <rect width="{W}" height="{H}" rx="20" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
    <rect width="{W}" height="4" rx="2" fill="url(#ft3)"/>
    <circle class="fb" cx="38" cy="40" r="5" fill="{t['emerald']}"/>
    <text class="mono" x="54" y="45" font-size="12.2" font-weight="700" letter-spacing="1.2" fill="{t['emerald']}">OPEN TO BUILD · TRIPURA, IN (IST)</text>
    <text class="sans" x="30" y="88" font-size="28" font-weight="700" letter-spacing="-0.6" fill="{t['ink']}">Want the full interactive experience?</text>
    <text class="sans" x="30" y="122" font-size="26" font-weight="700" fill="{t['cyan']}">Visit ayush1m321.github.io  ↗</text>
    <text class="mono" x="30" y="158" font-size="12.5" fill="{t['muted']}"><tspan fill="{t['gold']}">dasayush538@gmail.com</tspan>  ·  © 2026 Ayush Das</text>
    {hud_brackets(10, 10, W-20, H-20, t['cyan'], size=14, sw=1.6, op=0.5)}
    """
    return svg_wrap(W, H, "Ayush Das Footer — Visit Interactive Portfolio", defs, styles, body)


def main() -> int:
    print(f"Building Phone-First Orbital Command assets in {ASSETS} (T-{DAYS_LEFT}D)...")
    media = prepare_media()
    land_path = WORLD_PATH_FILE.read_text(encoding="utf-8").strip()
    for theme in ("dark", "light"):
        write_svg(ASSETS / f"hero-{theme}.svg", build_hero(theme, media))
        write_svg(ASSETS / f"world-map-{theme}.svg", build_world_map(theme, land_path))
        for idx, lbl, ckey in RAILS:
            write_svg(ASSETS / f"rail-{idx}-{theme}.svg", build_rail(idx, lbl, ckey, theme))
        write_svg(ASSETS / f"portfolio-teaser-{theme}.svg", build_portfolio_teaser(theme))
        write_svg(ASSETS / f"capabilities-{theme}.svg", build_capabilities(theme))
        write_svg(ASSETS / f"stack-marquee-{theme}.svg", build_marquee(theme))
        write_svg(ASSETS / f"stack-hub-{theme}.svg", build_stack_hub(theme))
        write_svg(ASSETS / f"medals-{theme}.svg", build_medals(theme, media))
        write_svg(ASSETS / f"cert-upcoming-{theme}.svg", build_upcoming_cert(theme))
        write_svg(ASSETS / f"footer-{theme}.svg", build_footer(theme))
        write_svg(METRICS_OUT / f"isocalendar-{theme}.svg", build_metrics_placeholder("Isometric Commit Calendar", "Via .github/workflows/metrics.yml", "LOWLIGHTER/METRICS", theme, "iso"))
        write_svg(METRICS_OUT / f"languages-{theme}.svg", build_metrics_placeholder("Languages Activity", "Via .github/workflows/metrics.yml", "LIVE REPO SCAN", theme, "langs"))
        write_svg(METRICS_OUT / f"habits-{theme}.svg", build_metrics_placeholder("Coding Habits & Rhythm", "Via .github/workflows/metrics.yml", "HABITS PLUGIN", theme, "habits"))
        write_svg(METRICS_OUT / f"terminal-{theme}.svg", build_metrics_placeholder("Terminal Snapshot", "Via .github/workflows/metrics.yml", "TERMINAL TEMPLATE", theme, "terminal"))
        write_svg(METRICS_OUT / f"snake-{theme}.svg", build_metrics_placeholder("Contribution Grid Snake", "Daily via .github/workflows/snake.yml (Platane/snk)", "PLATANE/SNK", theme, "snake"))
    total = sum(f.stat().st_size for f in ASSETS.rglob("*") if f.is_file())
    cnt = sum(1 for f in ASSETS.rglob("*.svg"))
    print(f"SUCCESS! {cnt} XML-validated SVGs + 5 optimized certs = {total/(1024*1024):.2f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
