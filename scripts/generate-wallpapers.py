#!/usr/bin/env python3
"""Generate, adapt, and frame all 15 native 2880x1800 (16:10) retro-cyber WebP
wallpaper plates for "CHESTER_PUNK 2077" (`chesterpunk-2077`) Omarchy 4.6+ theme.

Architecture:
  - Canvas: 2880x1800 (16:10) matte Raisin Black (#272932) -> Night City Shadow
    (#13141a) with subtle micro-scanline & concrete grain.
  - Inner Artwork Viewport: 2720x1530 (exact 16:9 ratio, zero stretching/cropping)
    placed at (80, 112) with razor-sharp retro-cyber vector framing via librsvg.
  - Palette Frame Accents:
      * Neon Yellow (#FDF500) primary brackets, plate index & active rail bar
      * Blood Red (#710000) secondary outer border, hazard ticks & grit trim
      * Electric Cyan (#37EBF3) & Keppel (#1AC5B0) telemetry accents
      * Glitch Purple/Pink/Magenta (#9370DB / #E455AE / #CB1DCD) divider & glow
      * Pale Silver / Ash Bone (#D1C5C0 / #EFE7E3) crisp typography & watermark
  - Outputs:
      * 15 native 2880x1800 WebP masters in `backgrounds/01-*.webp` .. `15-*.webp`
      * 15 crisp 960x600 gallery previews in `assets/preview-01-*.webp` .. `15-*.webp`

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
    --source-dir /path/to/raw-plates
"""

from __future__ import annotations

import argparse
import concurrent.futures
import io
import math
import subprocess
import xml.sax.saxutils as sax
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageOps

WIDTH = 2880
HEIGHT = 1800

# Exact 16:9 artwork viewport inside 2880x1800 (16:10) retro-cyber bezel
ART_W = 2720
ART_H = 1530
ART_X = (WIDTH - ART_W) // 2  # 80
ART_Y = 112                   # 112 top rail, 158 bottom rail

# CHESTER_PUNK 2077 Palette
SHADOW_BG = "#13141a"
DARK_CONCRETE = "#1b1d24"
RAISIN_BLACK = "#272932"
OVERPASS_GRAY = "#343745"
BLOOD_RED = "#710000"
NEON_YELLOW = "#fdf500"
KEPPEL_CYAN = "#1ac5b0"
ELECTRIC_CYAN = "#37ebf3"
NEURAL_PURPLE = "#9370db"
GLITCH_PINK = "#e455ae"
HYPER_MAGENTA = "#cb1dcd"
ASH_BONE = "#d1c5c0"
WARM_BONE = "#efe7e3"
CONCRETE_DUST = "#8e868c"


@dataclass(frozen=True)
class PlateSpec:
    num: int
    source_stem: str
    slug: str
    title: str
    subtitle: str
    era_tag: str
    accent_hex: str
    grade_strength: float = 0.0
    overlay_mode: str = "none"  # "none" | "p11_alley" | "p13_mural" | "p15_rebellion"


PLATES: list[PlateSpec] = [
    PlateSpec(1,  "plate-01", "01-hybrid-soldier-2077",   "HYBRID SOLDIER 2077",   "WINGED CYBER STENCIL  •  NIGHT CITY RAIN CONCRETE",   "HYBRID THEORY",      NEON_YELLOW),
    PlateSpec(2,  "plate-02", "02-meteora-overpass",      "METEORA OVERPASS",      "AEROSOL STENCIL RUNNER  •  NEON FOG EXPRESSWAY",      "METEORA",            GLITCH_PINK),
    PlateSpec(3,  "plate-03", "03-reanimation-mech",      "REANIMATION MECH",      "MECHA-WINGED SILHOUETTE  •  CYBERNETIC HUD DRIPS",    "REANIMATION",        ELECTRIC_CYAN),
    PlateSpec(4,  "plate-04", "04-night-city-soundwave",  "NIGHT CITY SOUNDWAVE",  "AUDIO EQUALIZER SPIKES  •  INDUSTRIAL HEX BEACON",    "ACOUSTIC TELEMETRY", ELECTRIC_CYAN),
    PlateSpec(5,  "plate-05", "05-the-hunting-party",     "THE HUNTING PARTY",     "KABUKI DISTRICT OVERLOOK  •  HIGH-VOLTAGE GRAFFITI",  "THE HUNTING PARTY",  NEON_YELLOW),
    PlateSpec(6,  "plate-06", "06-in-the-end-holo",       "IN THE END HOLO",       "MONUMENTAL NIGHT CITY HOLO-MEMORIAL  •  FOR CHESTER", "IN MEMORIAM",        ELECTRIC_CYAN),
    PlateSpec(7,  "plate-07", "07-papercut-glitch",       "PAPERCUT GLITCH",       "WHEATPASTE POSTER RIPS  •  MAGENTA PCB OVERLAYS",     "HYBRID THEORY",      HYPER_MAGENTA),
    PlateSpec(8,  "plate-08", "08-crawling-in-the-wires", "CRAWLING IN THE WIRES", "NEURAL PATCH CONDUITS  •  NEON URBAN CONCRETE",       "NEURAL NET",         NEURAL_PURPLE),
    PlateSpec(9,  "plate-09", "09-one-step-closer",       "ONE STEP CLOSER",       "HIGH-VOLTAGE SUBSTATION  •  HAZARD STENCIL GRIT",     "HIGH VOLTAGE",       NEON_YELLOW),
    PlateSpec(10, "plate-10", "10-from-zero-horizon",     "FROM ZERO HORIZON",     "NIGHT CITY DAWN VISTA  •  RAIN-STREAKED SCAFFOLDING", "FROM ZERO",          GLITCH_PINK),
    PlateSpec(11, "plate-11", "11-breaking-the-habit",    "BREAKING THE HABIT",    "ANIME-CYBERPUNK ALLEYWAY  •  DRIPPING STENCIL ART",   "METEORA",            ELECTRIC_CYAN, grade_strength=0.30, overlay_mode="none"),
    PlateSpec(12, "plate-12", "12-chess-piece-rebel",     "CHESS PIECE REBEL",     "ROOFTOP STENCIL TRIBUTE  •  CYBERNETIC KING LEDGE",   "MINUTES TO MIDNIGHT", NEON_YELLOW),
    PlateSpec(13, "plate-13", "13-hybrid-theory-graffiti","HYBRID THEORY GRAFFITI","URBAN STREET MURAL  •  WINGS, BARCODE & SPLATTER",    "STREET MURAL",       NEON_YELLOW,   grade_strength=0.40, overlay_mode="none"),
    PlateSpec(14, "plate-14", "14-faint-scanline",        "FAINT SCANLINE",        "RETRO-FUTURISTIC CRT STATION  •  OSCILLOSCOPE HUD",   "METEORA",            KEPPEL_CYAN),
    PlateSpec(15, "plate-15", "15-night-city-rebellion",  "NIGHT CITY REBELLION",  "PANORAMIC MEGASTRUCTURES  •  2077 UNDERGROUND",       "NIGHT CITY 2077",    HYPER_MAGENTA, grade_strength=0.26, overlay_mode="none"),
]


def build_cyber_backdrop() -> Image.Image:
    """Create the matte Raisin Black (#272932) -> Night City Shadow (#13141a)
    vignetted architectural concrete base with micro-scanline grain."""
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)
    nx = (xx - WIDTH * 0.5) / (WIDTH * 0.5)
    ny = (yy - HEIGHT * 0.5) / (HEIGHT * 0.5)

    dist = np.sqrt((nx * 0.94) ** 2 + (ny * 1.04) ** 2)
    t = np.clip(dist / 1.18, 0.0, 1.0)
    t_s = t * t * (3.0 - 2.0 * t)

    c_mid = np.array([39.0, 41.0, 50.0], dtype=np.float32)   # #272932
    c_edge = np.array([19.0, 20.0, 26.0], dtype=np.float32)  # #13141a

    base = c_mid * (1.0 - t_s[:, :, None]) + c_edge * t_s[:, :, None]

    # Subtle CRT micro-scanline modulation & matte concrete micro-grain
    rng = np.random.default_rng(2077)
    grain = rng.normal(0.0, 1.15, (HEIGHT, WIDTH, 1)).astype(np.float32)
    scan = (np.sin(yy * math.pi * 0.5) * 0.85)[:, :, None]

    rgb = np.clip(base + grain + scan, 0, 255).astype(np.uint8)
    return Image.fromarray(rgb, mode="RGB").convert("RGBA")


def harmonize_to_chesterpunk(img: Image.Image, strength: float) -> Image.Image:
    """Gently harmonize an adapted high-res source image to the CHESTER_PUNK 2077
    palette (raisin-black shadows, neon yellow / electric cyan / glitch magenta
    color energy, crisp contrast) without losing photographic/art detail."""
    if strength <= 0.0:
        return img

    arr = np.asarray(img.convert("RGB"), dtype=np.float32) / 255.0
    lum = 0.2126 * arr[:, :, 0] + 0.7152 * arr[:, :, 1] + 0.0722 * arr[:, :, 2]

    # Pull deep shadows gently toward Raisin Black (#272932 -> 0.153, 0.161, 0.196)
    shadow_w = np.clip((0.32 - lum) / 0.32, 0.0, 1.0)[:, :, None] * strength * 0.65
    raisin = np.array([39 / 255.0, 41 / 255.0, 50 / 255.0], dtype=np.float32)
    arr = arr * (1.0 - shadow_w) + raisin * shadow_w

    # Push warm highlights gently toward Neon Yellow (#FDF500) and cool midtones toward Cyan/Magenta
    warm_mask = np.clip((arr[:, :, 0] - arr[:, :, 2]) * 1.4, 0.0, 1.0) * np.clip((lum - 0.35) / 0.65, 0.0, 1.0)
    cool_mask = np.clip((arr[:, :, 2] - arr[:, :, 0]) * 1.3, 0.0, 1.0) * np.clip((lum - 0.18) / 0.82, 0.0, 1.0)

    yellow = np.array([253 / 255.0, 245 / 255.0, 0.0], dtype=np.float32)
    cyan = np.array([55 / 255.0, 235 / 255.0, 243 / 255.0], dtype=np.float32)

    arr = arr * (1.0 - warm_mask[:, :, None] * strength * 0.32) + yellow * (warm_mask[:, :, None] * strength * 0.32)
    arr = arr * (1.0 - cool_mask[:, :, None] * strength * 0.24) + cyan * (cool_mask[:, :, None] * strength * 0.24)

    out = Image.fromarray(np.clip(arr * 255.0, 0, 255).astype(np.uint8), mode="RGB")
    out = ImageEnhance.Contrast(out).enhance(1.0 + strength * 0.18)
    out = ImageEnhance.Color(out).enhance(1.0 + strength * 0.14)
    return out


def render_svg_layer(svg_text: str, w: int, h: int) -> Image.Image:
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(w), "-h", str(h), "--format=png"],
        input=svg_text.encode("utf-8"),
        capture_output=True,
        check=True,
    )
    return Image.open(io.BytesIO(proc.stdout)).convert("RGBA")


def broken_hex_svg(cx: float, cy: float, r: float, stroke: str, sw: float, opacity: float = 1.0) -> str:
    """Iconic Linkin Park-inspired broken-ring geometric hexagon (pure geometry)."""
    segs = []
    for k in range(6):
        if k == 1:
            continue
        a0 = math.radians(k * 60.0 - 90.0)
        a1 = math.radians((k + 1) * 60.0 - 90.0)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        segs.append(
            f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="square" stroke-opacity="{opacity}"/>'
        )
    return "\n    ".join(segs)


def build_adapted_overlay_svg(mode: str) -> str | None:
    """Subtle, razor-sharp cyberpunk stencil / HUD graphic overlays for the 3
    adapted Wallhaven plates (Plates 11, 13, 15) so they carry cohesive
    Linkin Park x Cyberpunk 2077 visual DNA."""
    if mode == "none":
        return None

    body = ""
    if mode == "p11_alley":
        # Stylized neon-glowing LP broken-hex stencil + winged silhouette + dripping neon streaks on alley walls
        body = f"""
        <g opacity="0.82">
          <!-- Subtle neon scanline haze -->
          <rect x="0" y="0" width="{ART_W}" height="{ART_H}" fill="{RAISIN_BLACK}" fill-opacity="0.10"/>
          <!-- Glowing Broken-Hex Cyber Stencil projected on left concrete alley facade -->
          <g transform="translate(360, 440) skewY(11)">
            {broken_hex_svg(0, 0, 128, HYPER_MAGENTA, 10, 0.34)}
            {broken_hex_svg(0, 0, 128, NEON_YELLOW, 4.5, 0.88)}
            {broken_hex_svg(0, 0, 86, ELECTRIC_CYAN, 3.0, 0.78)}
            <!-- Paint drip streaks -->
            <line x1="-68" y1="95" x2="-68" y2="210" stroke="{NEON_YELLOW}" stroke-width="4" stroke-opacity="0.62" stroke-linecap="round"/>
            <line x1="-22" y1="118" x2="-22" y2="260" stroke="{BLOOD_RED}" stroke-width="5.5" stroke-opacity="0.72" stroke-linecap="round"/>
            <line x1="48" y1="98" x2="48" y2="195" stroke="{GLITCH_PINK}" stroke-width="3.5" stroke-opacity="0.66" stroke-linecap="round"/>
          </g>
          <!-- Subtle cyber wing stencil accent on right facade -->
          <g transform="translate(2320, 470) skewY(-10)" opacity="0.72">
            <path d="M 0,0 L -140,-75 L -95,-12 L -165,-18 L -80,35 L -130,68 L -28,58 Z"
                  fill="{NEON_YELLOW}" fill-opacity="0.14" stroke="{ELECTRIC_CYAN}" stroke-width="3.2"/>
            <path d="M 0,0 L 140,-75 L 95,-12 L 165,-18 L 80,35 L 130,68 L 28,58 Z"
                  fill="{GLITCH_PINK}" fill-opacity="0.14" stroke="{NEON_YELLOW}" stroke-width="3.2"/>
          </g>
        </g>
        """
    elif mode == "p13_mural":
        # Stencil cyber wings + barcode cyberware strip + neon yellow paint splatter accents
        bars = []
        widths = [8, 4, 14, 5, 10, 4, 18, 6, 4, 12, 8, 5, 16, 4, 10, 6, 14, 4, 8]
        bx = 160
        for idx, bw in enumerate(widths):
            col = NEON_YELLOW if idx % 3 == 0 else (ELECTRIC_CYAN if idx % 3 == 1 else ASH_BONE)
            bh = 130 if idx % 4 != 0 else 165
            bars.append(f'<rect x="{bx}" y="{1230}" width="{bw}" height="{bh}" fill="{col}" fill-opacity="0.72"/>')
            bx += bw + 7
        body = f"""
        <g>
          <!-- Dark concrete contrast scrim for mural legibility -->
          <rect x="0" y="0" width="{ART_W}" height="{ART_H}" fill="{SHADOW_BG}" fill-opacity="0.22"/>
          <!-- Monumental Stenciled Cyber-Dragonfly Wings + Broken Hexagon Centerpiece -->
          <g transform="translate(1360, 740)">
            <!-- Left Wing -->
            <path d="M -55,-20 L -540,-310 L -380,-75 L -610,-90 L -340,75 L -470,190 L -170,120 Z"
                  fill="{RAISIN_BLACK}" fill-opacity="0.52" stroke="{NEON_YELLOW}" stroke-width="6.5"/>
            <path d="M -90,-10 L -460,-230 L -325,-55 L -495,-58 L -285,55 Z"
                  fill="none" stroke="{ELECTRIC_CYAN}" stroke-width="2.5" stroke-opacity="0.82"/>
            <!-- Right Wing -->
            <path d="M 55,-20 L 540,-310 L 380,-75 L 610,-90 L 340,75 L 470,190 L 170,120 Z"
                  fill="{RAISIN_BLACK}" fill-opacity="0.52" stroke="{NEON_YELLOW}" stroke-width="6.5"/>
            <path d="M 90,-10 L 460,-230 L 325,-55 L 495,-58 L 285,55 Z"
                  fill="none" stroke="{ELECTRIC_CYAN}" stroke-width="2.5" stroke-opacity="0.82"/>
            <!-- Broken Hex Emblem -->
            {broken_hex_svg(0, 0, 175, HYPER_MAGENTA, 14, 0.38)}
            {broken_hex_svg(0, 0, 175, NEON_YELLOW, 7.5, 0.94)}
            {broken_hex_svg(0, 0, 122, ELECTRIC_CYAN, 3.8, 0.88)}
            <!-- Blood-red & Neon-yellow splatter drips -->
            <line x1="-150" y1="130" x2="-150" y2="310" stroke="{BLOOD_RED}" stroke-width="9" stroke-opacity="0.82" stroke-linecap="round"/>
            <line x1="120" y1="145" x2="120" y2="345" stroke="{NEON_YELLOW}" stroke-width="6" stroke-opacity="0.78" stroke-linecap="round"/>
            <line x1="18" y1="168" x2="18" y2="290" stroke="{GLITCH_PINK}" stroke-width="5" stroke-opacity="0.75" stroke-linecap="round"/>
            <circle cx="-430" cy="-210" r="14" fill="{NEON_YELLOW}" fill-opacity="0.78"/>
            <circle cx="-465" cy="-185" r="7" fill="{NEON_YELLOW}" fill-opacity="0.70"/>
            <circle cx="445" cy="-195" r="16" fill="{NEON_YELLOW}" fill-opacity="0.78"/>
            <circle cx="482" cy="-158" r="8" fill="{GLITCH_PINK}" fill-opacity="0.75"/>
          </g>
          <!-- Barcode Cyberware Strip (pure geometric bars) -->
          <g>
            <rect x="140" y="1210" width="336" height="205" fill="{SHADOW_BG}" fill-opacity="0.62" stroke="{BLOOD_RED}" stroke-width="2"/>
            {"".join(bars)}
          </g>
        </g>
        """
    elif mode == "p15_rebellion":
        # Subtle panoramic holographic sky-beacon & corner cyber stencil emblem over Night City megastructures
        body = f"""
        <g>
          <!-- Distant holographic broken-hex memorial beacon in the upper skyline -->
          <g transform="translate(2220, 340)" opacity="0.78">
            <circle cx="0" cy="0" r="165" fill="{HYPER_MAGENTA}" fill-opacity="0.10"/>
            {broken_hex_svg(0, 0, 138, HYPER_MAGENTA, 11, 0.35)}
            {broken_hex_svg(0, 0, 138, NEON_YELLOW, 5.0, 0.88)}
            {broken_hex_svg(0, 0, 96, ELECTRIC_CYAN, 2.8, 0.80)}
            <!-- Subtle winged silhouettes flanking beacon -->
            <path d="M -150,0 L -265,-65 L -215,-5 L -255,35 L -150,22 Z"
                  fill="{NEON_YELLOW}" fill-opacity="0.16" stroke="{NEON_YELLOW}" stroke-width="2.4"/>
            <path d="M 150,0 L 265,-65 L 215,-5 L 255,35 L 150,22 Z"
                  fill="{ELECTRIC_CYAN}" fill-opacity="0.16" stroke="{ELECTRIC_CYAN}" stroke-width="2.4"/>
          </g>
          <!-- Subtle glitch horizon accent lines -->
          <line x1="90" y1="1450" x2="620" y2="1450" stroke="{NEON_YELLOW}" stroke-width="2.5" stroke-opacity="0.55"/>
          <line x1="640" y1="1450" x2="940" y2="1450" stroke="{ELECTRIC_CYAN}" stroke-width="2.5" stroke-opacity="0.55"/>
        </g>
        """
    else:
        return None

    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ART_W}" height="{ART_H}" viewBox="0 0 {ART_W} {ART_H}">\n'
        f"{body}\n"
        "</svg>\n"
    )


def build_frame_svg(plate: PlateSpec, watermark: str) -> str:
    """Render the crisp 2880x1800 retro-cyber architectural frame, geometric
    borders, plate title, palette telemetry, and subtle BUILT BY TECHAERIS watermark."""
    vx0, vy0 = ART_X, ART_Y
    vx1, vy1 = ART_X + ART_W, ART_Y + ART_H
    title_esc = sax.escape(plate.title)
    sub_esc = sax.escape(plate.subtitle)
    era_esc = sax.escape(plate.era_tag)
    wm_esc = sax.escape(watermark)
    plate_idx = f"PLATE {plate.num:02d}"
    plate_cnt = f"{plate.num:02d} / 15"

    # Left & right subtle side-rail tick marks
    ticks = []
    for y in range(vy0 + 90, vy1 - 60, 120):
        ticks.append(f'<line x1="28" y1="{y}" x2="54" y2="{y}" stroke="{BLOOD_RED}" stroke-width="2.0" stroke-opacity="0.80"/>')
        ticks.append(f'<line x1="{WIDTH - 54}" y1="{y}" x2="{WIDTH - 28}" y2="{y}" stroke="{BLOOD_RED}" stroke-width="2.0" stroke-opacity="0.80"/>')
    for y in range(vy0 + 150, vy1 - 60, 240):
        ticks.append(f'<line x1="38" y1="{y}" x2="62" y2="{y}" stroke="{ELECTRIC_CYAN}" stroke-width="1.5" stroke-opacity="0.48"/>')
        ticks.append(f'<line x1="{WIDTH - 62}" y1="{y}" x2="{WIDTH - 38}" y2="{y}" stroke="{GLITCH_PINK}" stroke-width="1.5" stroke-opacity="0.48"/>')

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <defs>
    <linearGradient id="cyberRule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{NEON_YELLOW}"/>
      <stop offset="50%" stop-color="{HYPER_MAGENTA}"/>
      <stop offset="100%" stop-color="{ELECTRIC_CYAN}"/>
    </linearGradient>
    <linearGradient id="accentBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{plate.accent_hex}"/>
      <stop offset="100%" stop-color="{ELECTRIC_CYAN}"/>
    </linearGradient>
  </defs>

  <!-- Outer Perimeter Frame: Blood Red secondary border + Neon Yellow corner brackets -->
  <rect x="20" y="20" width="{WIDTH - 40}" height="{HEIGHT - 40}" fill="none" stroke="{BLOOD_RED}" stroke-width="2.2" stroke-opacity="0.90"/>
  <rect x="28" y="28" width="{WIDTH - 56}" height="{HEIGHT - 56}" fill="none" stroke="{OVERPASS_GRAY}" stroke-width="1.0" stroke-opacity="0.72"/>

  <!-- 4 Outer Corner Geometric Cyber Brackets (#FDF500) -->
  <g stroke="{NEON_YELLOW}" stroke-width="3.2" fill="none" stroke-linecap="square">
    <path d="M 20,74 L 20,20 L 74,20"/>
    <path d="M {WIDTH - 74},20 L {WIDTH - 20},20 L {WIDTH - 20},74"/>
    <path d="M 20,{HEIGHT - 74} L 20,{HEIGHT - 20} L 74,{HEIGHT - 20}"/>
    <path d="M {WIDTH - 74},{HEIGHT - 20} L {WIDTH - 20},{HEIGHT - 20} L {WIDTH - 20},{HEIGHT - 74}"/>
  </g>

  <!-- Side Rail Micro-Ticks -->
  <g>
    {"".join(ticks)}
  </g>

  <!-- Artwork Viewport Crisp Bezel -->
  <rect x="{vx0 - 2}" y="{vy0 - 2}" width="{ART_W + 4}" height="{ART_H + 4}" fill="none" stroke="{BLOOD_RED}" stroke-width="3.0"/>
  <rect x="{vx0 - 1}" y="{vy0 - 1}" width="{ART_W + 2}" height="{ART_H + 2}" fill="none" stroke="{NEON_YELLOW}" stroke-width="1.2" stroke-opacity="0.82"/>

  <!-- Inner Viewport Chamfered Corner Accents -->
  <g stroke="{ELECTRIC_CYAN}" stroke-width="2.4" fill="none" stroke-linecap="square">
    <path d="M {vx0 - 10},{vy0 + 28} L {vx0 - 10},{vy0 - 10} L {vx0 + 28},{vy0 - 10}"/>
    <path d="M {vx1 - 28},{vy0 - 10} L {vx1 + 10},{vy0 - 10} L {vx1 + 10},{vy0 + 28}"/>
    <path d="M {vx0 - 10},{vy1 - 28} L {vx0 - 10},{vy1 + 10} L {vx0 + 28},{vy1 + 10}"/>
    <path d="M {vx1 - 28},{vy1 + 10} L {vx1 + 10},{vy1 + 10} L {vx1 + 10},{vy1 - 28}"/>
  </g>

  <!-- TOP TELEMETRY RAIL (y = 28..108) -->
  <!-- Left: Plate Number Pill + Theme Tag -->
  <rect x="{vx0}" y="46" width="154" height="38" rx="2" fill="{DARK_CONCRETE}" stroke="{NEON_YELLOW}" stroke-width="1.6"/>
  <text x="{vx0 + 77}" y="72" text-anchor="middle" font-family="JetBrainsMono Nerd Font, monospace" font-weight="700" font-size="21" letter-spacing="2.2" fill="{NEON_YELLOW}">{plate_idx}</text>

  <text x="{vx0 + 178}" y="72" font-family="JetBrainsMono Nerd Font, monospace" font-weight="700" font-size="20" letter-spacing="3.5" fill="{ASH_BONE}">CHESTER_PUNK 2077</text>
  <text x="{vx0 + 498}" y="72" font-family="JetBrainsMono Nerd Font, monospace" font-weight="700" font-size="19" letter-spacing="2.4" fill="{HYPER_MAGENTA}">//</text>
  <text x="{vx0 + 542}" y="72" font-family="JetBrainsMono Nerd Font, monospace" font-weight="500" font-size="18" letter-spacing="2.8" fill="{ELECTRIC_CYAN}">{era_esc}</text>

  <!-- Center subtle cyber gradient rule + micro broken hexagon -->
  <rect x="1120" y="64" width="640" height="2.5" fill="url(#cyberRule)" opacity="0.72"/>
  <g transform="translate(1440, 65)">
    <circle cx="0" cy="0" r="18" fill="{RAISIN_BLACK}"/>
    {broken_hex_svg(0, 0, 14, NEON_YELLOW, 2.2, 0.92)}
    <circle cx="0" cy="0" r="3" fill="{ELECTRIC_CYAN}"/>
  </g>

  <!-- Right: Palette Swatches + Resolution Readout -->
  <g transform="translate({vx1 - 458}, 55)">
    <rect x="0" y="0" width="18" height="18" fill="{RAISIN_BLACK}" stroke="{ASH_BONE}" stroke-width="0.9"/>
    <rect x="24" y="0" width="18" height="18" fill="{BLOOD_RED}"/>
    <rect x="48" y="0" width="18" height="18" fill="{NEON_YELLOW}"/>
    <rect x="72" y="0" width="18" height="18" fill="{ELECTRIC_CYAN}"/>
    <rect x="96" y="0" width="18" height="18" fill="{HYPER_MAGENTA}"/>
  </g>
  <text x="{vx1}" y="72" text-anchor="end" font-family="JetBrainsMono Nerd Font, monospace" font-weight="500" font-size="18" letter-spacing="2.4" fill="{CONCRETE_DUST}">{plate_cnt}  •  2880×1800</text>

  <!-- BOTTOM ARCHITECTURAL TITLE & WATERMARK RAIL (y = 1650..1776) -->
  <!-- Accent spine beside title -->
  <rect x="{vx0}" y="1674" width="6" height="72" fill="{plate.accent_hex}"/>
  <rect x="{vx0 + 12}" y="1674" width="2" height="72" fill="{BLOOD_RED}"/>

  <!-- Plate Title + Subtitle -->
  <text x="{vx0 + 30}" y="1712" font-family="Space Grotesk, Commissioner, sans-serif" font-weight="700" font-size="38" letter-spacing="4.2" fill="{WARM_BONE}">{title_esc}</text>
  <text x="{vx0 + 32}" y="1744" font-family="JetBrainsMono Nerd Font, monospace" font-weight="500" font-size="18" letter-spacing="2.8" fill="{KEPPEL_CYAN}">{sub_esc}</text>

  <!-- Subtle Right Watermark: BUILT BY TECHAERIS -->
  <line x1="{vx1 - 420}" y1="1688" x2="{vx1}" y2="1688" stroke="url(#accentBar)" stroke-width="1.6" opacity="0.58"/>
  <text x="{vx1}" y="1722" text-anchor="end" font-family="JetBrainsMono Nerd Font, monospace" font-weight="700" font-size="19" letter-spacing="4.0" fill="{ASH_BONE}" fill-opacity="0.74">◈  {wm_esc}</text>
  <text x="{vx1}" y="1746" text-anchor="end" font-family="JetBrainsMono Nerd Font, monospace" font-weight="400" font-size="14" letter-spacing="2.6" fill="{CONCRETE_DUST}" fill-opacity="0.72">OMARCHY 4.6+  //  NIGHT CITY TRIBUTE</text>
</svg>
'''


def find_source_file(source_dir: Path, stem: str) -> Path:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = source_dir / f"{stem}{ext}"
        if p.is_file():
            return p
    raise FileNotFoundError(f"Missing source artwork for {stem} in {source_dir}")


def process_plate(
    plate: PlateSpec,
    source_dir: Path,
    out_dir: Path,
    preview_dir: Path,
    backdrop: Image.Image,
    watermark: str,
) -> tuple[str, int]:
    src_path = find_source_file(source_dir, plate.source_stem)
    with Image.open(src_path) as im:
        art = ImageOps.fit(im.convert("RGB"), (ART_W, ART_H), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))

    # Subtle contrast & palette cohesion polish
    if plate.grade_strength > 0.0:
        art = harmonize_to_chesterpunk(art, plate.grade_strength)
    else:
        art = ImageEnhance.Contrast(art).enhance(1.03)

    art_rgba = art.convert("RGBA")

    # Apply subtle thematic stencil overlay for adapted plates (11, 13, 15)
    ov_svg = build_adapted_overlay_svg(plate.overlay_mode)
    if ov_svg is not None:
        ov_img = render_svg_layer(ov_svg, ART_W, ART_H)
        art_rgba = Image.alpha_composite(art_rgba, ov_img)

    # Compose onto matte Raisin Black backdrop
    canvas = backdrop.copy()
    canvas.paste(art_rgba, (ART_X, ART_Y))

    # Composite crisp 2880x1800 retro-cyber vector frame
    frame_img = render_svg_layer(build_frame_svg(plate, watermark), WIDTH, HEIGHT)
    canvas = Image.alpha_composite(canvas, frame_img).convert("RGB")

    # Save native 2880x1800 WebP master
    out_path = out_dir / f"{plate.slug}.webp"
    canvas.save(out_path, format="WEBP", quality=86, method=6)

    # Save crisp 960x600 gallery thumbnail
    preview_path = preview_dir / f"preview-{plate.slug}.webp"
    thumb = canvas.resize((960, 600), resample=Image.Resampling.LANCZOS)
    thumb.save(preview_path, format="WEBP", quality=84, method=6)

    return out_path.name, out_path.stat().st_size


def main() -> int:
    parser = argparse.ArgumentParser(description="Frame 15 CHESTER_PUNK 2077 2880x1800 WebP wallpapers")
    parser.add_argument("--source-dir", type=Path, required=True, help="Directory containing plate-01..plate-15 source images")
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent.parent / "backgrounds")
    parser.add_argument("--preview-dir", type=Path, default=Path(__file__).resolve().parent.parent / "assets")
    parser.add_argument("--watermark", type=str, default="BUILT BY TECHAERIS")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    args.preview_dir.mkdir(parents=True, exist_ok=True)

    print("Building matte Raisin Black cyber-concrete backdrop...")
    backdrop = build_cyber_backdrop()

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futs = [
            pool.submit(process_plate, p, args.source_dir, args.output_dir, args.preview_dir, backdrop, args.watermark)
            for p in PLATES
        ]
        for fut in concurrent.futures.as_completed(futs):
            name, sz = fut.result()
            print(f"  [OK] {name} ({sz // 1024} KiB)")

    print(f"Finished framing all {len(PLATES)} CHESTER_PUNK 2077 2880x1800 WebP plates -> {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
