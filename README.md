<div align="center">

<img src="assets/hero.png" alt="CHESTER_PUNK 2077 Theme for Omarchy 4.6+ Hero Banner" width="100%" />

# CHESTER_PUNK 2077 for Omarchy

**A tribute to Chester Bennington & Linkin Park fused with Cyberpunk 2077 Night City aesthetics — Raisin Black cyber concrete, Neon Yellow voltage, Electric Cyan telemetry, Glitch Magenta glow, and Blood Red grit on Omarchy 4.6+, Arch Linux & Hyprland**

*Concept & Coolors Cyberpunk 2077 palette inspired by **[@TheLinuxITGuy](https://github.com/TheLinuxITGuy)***

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-fdf500?style=for-the-badge&labelColor=272932)](https://omarchy.org/)
[![Mode: Dark](https://img.shields.io/badge/Mode-Dark-d1c5c0?style=for-the-badge&labelColor=272932)](#color-palette--wcag-contrast-matrix)
[![15 Custom Plates](https://img.shields.io/badge/Wallpapers-15%20Plates%202880%C3%971800-37ebf3?style=for-the-badge&labelColor=272932)](#15-plate-28801800-gallery-retro-cyber-framed-webp)
[![Hyprland](https://img.shields.io/badge/Hyprland-Yellow%20%E2%86%92%20Magenta%20%E2%86%92%20Cyan%2045%C2%B0-cb1dcd?style=for-the-badge&labelColor=272932)](https://hyprland.org/)
[![Cursors](https://img.shields.io/badge/Cursors-ChesterPunk-e455ae?style=for-the-badge&labelColor=272932)](#custom-cursor-pack--chesterpunk)
[![License: MIT](https://img.shields.io/badge/License-MIT-1ac5b0?style=for-the-badge&labelColor=272932)](LICENSE)
[![More Themes](https://img.shields.io/badge/Techaeris-Omarchy%20Themes-9370db?style=for-the-badge&labelColor=272932)](https://techaeris.com/omarchy-themes-github/)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-chesterpunk-2077
```

</div>

---

## Design Philosophy

**CHESTER_PUNK 2077** (`chesterpunk-2077`) is a tribute to **Chester Bennington** and **Linkin Park** (*Hybrid Theory*, *Meteora*, *Reanimation*, *Minutes to Midnight*, *The Hunting Party*, *From Zero*) fused with the rain-soaked brutalist neon of **Cyberpunk 2077 Night City**, built around the concept and Coolors Cyberpunk 2077 palette brought forward by **@TheLinuxITGuy**:

- **Raisin Black Cyber Concrete (`#272932`):** Dusty dark concrete UI surfaces paired with **Pale Silver / Ash Bone** (`#d1c5c0`, `8.60:1` WCAG AAA) and **Warm Bone** (`#efe7e3`, `11.87:1` WCAG AAA) typography for razor-sharp legibility across long terminal and coding sessions.
- **High-Voltage Cyberpunk Accents:** **Neon Yellow** (`#fdf500`, `12.58:1` AAA) drives primary highlights, active workspace pills, clock readouts, and cursor outlines; **Keppel & Electric Cyan** (`#1ac5b0` / `#37ebf3`) power active telemetry and tabs; **Neural Purple, Glitch Pink & Hyper Magenta** (`#9370db` / `#e455ae` / `#cb1dcd`) energize chromatic borders and glitch glows.
- **Blood Red Grit & Secondary Borders (`#710000`):** Grounded industrial Blood Red (`#710000`) frames inactive Hyprland windows, shell borders, wallpaper bezels, lockscreen danger rails, and destructive UI elements, paired with contrast-validated crimson terminal red (`#e34b5c` / `#ff6e7e`) so error text remains crisp on `#272932`.
- **15 Original Framed `2880×1800` WebP Plates:** **All 15 wallpapers are original art** created specifically for **CHESTER_PUNK 2077** and framed with clean retro-cyber vector geometry, `PLATE 01` – `PLATE 15` telemetry badges, and the subtle `BUILT BY TECHAERIS` watermark via [`scripts/generate-wallpapers.py`](scripts/generate-wallpapers.py).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives `45deg` Neon Yellow → Hyper Magenta → Electric Cyan active Hyprland window borders, Blood Red (`#710000`) inactive borders, **Foot**, **Ghostty**, **Alacritty**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard lighting directly via Omarchy's template engine.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the bar (`#1b1d24`), launcher, Omarchy menu, notifications, OSD, polkit prompts, background picker, and lockscreen with Raisin Black, Glitch Plum selection (`#3d2846`), Neon Yellow active marks, and Blood Red secondary rails.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme), [`cursor.theme`](cursor.theme)):** High-voltage Yellow / Cyan / Magenta / Blood Red telemetry graphs for `btop`, matching Chromium/Helium chrome (`39,41,50`), `Yaru-yellow` icon tinting, and automatic `ChesterPunk` cursor selection.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + [`hooks/60-gtk-css-sync`](hooks/60-gtk-css-sync)):** Cohesive `#272932` views, `#1b1d24` sidebars & headerbars, `#3d2846` selection highlights, `#710000` structural borders, and `#fdf500` accents across GTK 3 & GTK 4 apps.
- **File Managers (Strata & Flea):** Live Omarchy sync plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **15 Framed `2880×1800` WebP Wallpapers ([`backgrounds/`](backgrounds/)):** All 15 tribute plates (`PLATE 01` – `PLATE 15`), reproducibly framed via [`scripts/generate-wallpapers.py`](scripts/generate-wallpapers.py) and [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh).
- **Custom Cursor Pack ([`cursors/ChesterPunk/`](cursors/ChesterPunk/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 entries & symlinks) + native SVG Hyprcursor (`24` `.hlc` archives) featuring a matte Raisin Black (`#272932`) pointer body with razor-sharp Neon Yellow (`#fdf500`) outline, Electric Cyan (`#37ebf3`) inner notch, and an **8-frame rotating Cyberpunk wait spinner** cycling `#fdf500` → `#e455ae` → `#37ebf3`, backed by pre-flight visibility verification and safe `Adwaita` fallback in [`install.sh`](install.sh).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/HybridTheory.qml`](lock-designs/HybridTheory.qml) & [`lock-designs/MeteoraGlitch.qml`](lock-designs/MeteoraGlitch.qml)):** Centered Neon Yellow chromatic clock with broken-hexagon halo & Blood Red / Yellow cyber brackets (`HybridTheory.qml`) and a bottom-left Night City telemetry rail leaving focal wallpaper artwork unobstructed (`MeteoraGlitch.qml`).
- **Fastfetch Telemetry Layout ([`fastfetch/`](fastfetch/)):** Custom broken-hex cyber emblem ([`fastfetch/chesterpunk-2077.txt`](fastfetch/chesterpunk-2077.txt)) paired with true-color system telemetry ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)).
- **Custom ASCII Screensaver ([`screensaver/chesterpunk-2077.txt`](screensaver/chesterpunk-2077.txt)):** Zero-wrap `68×20` UTF-8 block-art emblem with tracked-out `CHESTER_PUNK 2077` wordmark for `omarchy-screensaver` / `tte`.
- **Self-Contained Discord / Vencord Theme ([`vencord.theme.css`](vencord.theme.css)):** Full CHESTER_PUNK 2077 palette mapped for Vencord, Vesktop, and BetterDiscord with zero external `@import` dependencies.

---

## Desktop Showcase

<div align="center">
  <img src="preview.png" alt="CHESTER_PUNK 2077 Desktop Showcase" width="100%" />
  <br />
  <em>Omarchy 4.6 desktop featuring Hero Plate 01 (<code>01-hybrid-soldier-2077.webp</code>), 45° Neon Yellow → Hyper Magenta → Electric Cyan active window border, Blood Red (<code>#710000</code>) inactive border, CHESTER_PUNK 2077 Fastfetch telemetry, and verified WCAG AAA palette matrix</em>
</div>

---

## Color Palette — WCAG Contrast Matrix

All foreground and semantic accent colors are validated against **Raisin Black** (`#272932`) via `omarchy agent look theme` (`problems: none`). Body typography achieves **8.60:1 / 11.87:1 (WCAG AAA)**.

| Role | Name | Hex | Contrast on `#272932` |
| :--- | :--- | :---: | :---: |
| Background (`color0`) | Raisin Black / Cyber Concrete | `#272932` | — |
| Dark Surface | Deep Alley Concrete | `#1b1d24` | `9.98:1` (`#d1c5c0` on dark) |
| Darker Surface | Night City Shadow | `#13141a` | — |
| Raised Surface (`color8`) | Overpass Concrete | `#343745` | — |
| Selection Background | Glitch Plum Tint | `#3d2846` | `10.82:1` (`#efe7e3` on sel) |
| Secondary / Inactive Border | Blood Red Grit | `#710000` | Structural Border / Surface |
| Foreground (`color7`) | Pale Silver / Ash Bone | `#d1c5c0` | `8.60:1` (AAA) |
| Bright Foreground (`color15`) | Warm Bone Highlight | `#efe7e3` | `11.87:1` (AAA) |
| Muted / Dark Foreground | Concrete Dust | `#8e868c` | `4.10:1` (AA) |
| Primary Accent (`color3` / `color11`) | Neon Yellow | `#fdf500` / `#fff966` | `12.58:1` / `13.10:1` (AAA) |
| Telemetry Cyan (`color6` / `color14`) | Keppel / Electric Cyan | `#1ac5b0` / `#37ebf3` | `6.66:1` / `9.89:1` (AA/AAA) |
| Purple (`color4` / `color12`) | Neural Purple | `#9370db` / `#b094f2` | `3.85:1` / `5.77:1` (AA) |
| Glitch Magenta/Pink (`color5` / `color13`) | Hyper Magenta / Glitch Pink | `#cb1dcd` / `#e455ae` | `3.17:1` / `4.28:1` (AA) |
| Terminal Red (`color1` / `color9`) | Crimson Blood | `#e34b5c` / `#ff6e7e` | `3.74:1` / `5.37:1` (AA) |
| Terminal Green (`color2` / `color10`) | Cyber Acid Mint | `#39d98a` / `#63f0aa` | `7.91:1` / `10.06:1` (AAA) |
| Hyprland Active Border | Cyber Neon Gradient (`45deg`) | `#fdf500` → `#cb1dcd` → `#37ebf3` | — |

---

## 15-Plate `2880×1800` Gallery (Retro-Cyber Framed WebP)

All **15 custom `2880×1800` framed plates** in [`backgrounds/`](backgrounds/) fuse Linkin Park iconography with Cyberpunk 2077 Night City atmosphere, retro-cyber geometric framing, plate headers (`PLATE 01` – `PLATE 15`), and the subtle `BUILT BY TECHAERIS` watermark. Click any preview to open the full `2880×1800` WebP master.

<div align="center">

#### Hero Plate `01 / 15` — *HYBRID SOLDIER 2077* (`2880×1800` WebP • Built by Techaeris)

[![Plate 01 Hybrid Soldier 2077](assets/preview-01-hybrid-soldier-2077.webp)](backgrounds/01-hybrid-soldier-2077.webp)

</div>

| `PLATE 02 / 15`<br/>*Meteora Overpass* | `PLATE 03 / 15`<br/>*Reanimation Mech* | `PLATE 04 / 15`<br/>*Night City Soundwave* |
| :---: | :---: | :---: |
| [![Plate 02 Meteora Overpass](assets/preview-02-meteora-overpass.webp)](backgrounds/02-meteora-overpass.webp) | [![Plate 03 Reanimation Mech](assets/preview-03-reanimation-mech.webp)](backgrounds/03-reanimation-mech.webp) | [![Plate 04 Night City Soundwave](assets/preview-04-night-city-soundwave.webp)](backgrounds/04-night-city-soundwave.webp) |

| `PLATE 05 / 15`<br/>*The Hunting Party* | `PLATE 06 / 15`<br/>*In The End Holo* | `PLATE 07 / 15`<br/>*Papercut Glitch* |
| :---: | :---: | :---: |
| [![Plate 05 The Hunting Party](assets/preview-05-the-hunting-party.webp)](backgrounds/05-the-hunting-party.webp) | [![Plate 06 In The End Holo](assets/preview-06-in-the-end-holo.webp)](backgrounds/06-in-the-end-holo.webp) | [![Plate 07 Papercut Glitch](assets/preview-07-papercut-glitch.webp)](backgrounds/07-papercut-glitch.webp) |

| `PLATE 08 / 15`<br/>*Crawling In The Wires* | `PLATE 09 / 15`<br/>*One Step Closer* | `PLATE 10 / 15`<br/>*From Zero Horizon* |
| :---: | :---: | :---: |
| [![Plate 08 Crawling In The Wires](assets/preview-08-crawling-in-the-wires.webp)](backgrounds/08-crawling-in-the-wires.webp) | [![Plate 09 One Step Closer](assets/preview-09-one-step-closer.webp)](backgrounds/09-one-step-closer.webp) | [![Plate 10 From Zero Horizon](assets/preview-10-from-zero-horizon.webp)](backgrounds/10-from-zero-horizon.webp) |

| `PLATE 11 / 15`<br/>*Breaking The Habit* | `PLATE 12 / 15`<br/>*Chess Piece Rebel* | `PLATE 13 / 15`<br/>*Hybrid Theory Graffiti* |
| :---: | :---: | :---: |
| [![Plate 11 Breaking The Habit](assets/preview-11-breaking-the-habit.webp)](backgrounds/11-breaking-the-habit.webp) | [![Plate 12 Chess Piece Rebel](assets/preview-12-chess-piece-rebel.webp)](backgrounds/12-chess-piece-rebel.webp) | [![Plate 13 Hybrid Theory Graffiti](assets/preview-13-hybrid-theory-graffiti.webp)](backgrounds/13-hybrid-theory-graffiti.webp) |

| `PLATE 14 / 15`<br/>*Faint Scanline* | `PLATE 15 / 15`<br/>*Night City Rebellion* |
| :---: | :---: |
| [![Plate 14 Faint Scanline](assets/preview-14-faint-scanline.webp)](backgrounds/14-faint-scanline.webp) | [![Plate 15 Night City Rebellion](assets/preview-15-night-city-rebellion.webp)](backgrounds/15-night-city-rebellion.webp) |

See [`CREDITS.md`](CREDITS.md) for the complete 15-plate index and artwork attribution.

---

## Custom Cursor Pack — `ChesterPunk`

<div align="center">
  <img src="assets/cursor-preview.webp" alt="ChesterPunk Custom Cursor Pack Preview" width="100%" />
</div>

The bundled **`ChesterPunk`** cursor pack ships both **multi-size XCursor** (`24`, `32`, `48` px, 94 entries & symlinks including `default`, `left_ptr`, `pointer`, `text`, `wait`, `progress`, `arrow`, `crosshair`, `help`, `move`, `not-allowed`, `grab`, `grabbing`, `hand1`, `hand2`, `col-resize`, `row-resize`) and **native SVG Hyprcursor** (`24` `.hlc` archives) with validated `index.theme` and `manifest.hl` metadata (`755` directories, `644` files):

- **Pointer (`default` / `left_ptr`):** Matte dark Raisin Black (`#272932`) pointer body with razor-sharp Neon Yellow (`#fdf500`) outline and Electric Cyan (`#37ebf3`) inner notch.
- **Animated Wait Spinner (`wait` / `progress`):** 8-frame rotating segmented cyber-hex spinner cycling through the Cyberpunk palette (`#fdf500` → `#e455ae` → `#37ebf3`).
- **Pre-Flight Visibility Safety:** [`install.sh`](install.sh) installs `ChesterPunk` into both `~/.icons/ChesterPunk/` and `~/.local/share/icons/ChesterPunk/`, validates every XCursor binary and `.hlc` archive with `file` and size checks, applies via `hyprctl setcursor ChesterPunk 24` and `gsettings`, and automatically falls back safely to `Adwaita` with a loud warning if any asset ever fails validation.

```bash
mkdir -p ~/.icons ~/.local/share/icons
cp -a cursors/ChesterPunk ~/.icons/ChesterPunk
cp -a cursors/ChesterPunk ~/.local/share/icons/ChesterPunk
hyprctl setcursor ChesterPunk 24
gsettings set org.gnome.desktop.interface cursor-theme "ChesterPunk"
```

---

## Lockscreen Explorer QML Presets

Two custom Cyberpunk QML lockscreen presets are included in [`lock-designs/`](lock-designs/) for **Omarchy Lockscreen Explorer**:

| `HybridTheory.qml` — Centered Neon HUD & Broken-Hex | `MeteoraGlitch.qml` — Bottom-Left Night City Rail |
| :---: | :---: |
| ![HybridTheory Lockscreen Preview](assets/lockscreen-hybrid-theory.webp) | ![MeteoraGlitch Lockscreen Preview](assets/lockscreen-meteora-glitch.webp) |
| Centered Raisin Black plaque framed in Blood Red (`#710000`) with Neon Yellow (`#fdf500`) cyber brackets, chromatic Cyan/Magenta clock echo, subtle broken-hexagon halo, live weather, and Neural Passcode field. | Asymmetric bottom-left telemetry rail anchored by a 3px Neon Yellow → Hyper Magenta → Electric Cyan vertical spine so the center and right focal wallpaper artwork remain unobstructed. |

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/HybridTheory.qml lock-designs/MeteoraGlitch.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

---

## Fastfetch Telemetry Layout

<div align="center">
  <img src="assets/fastfetch-preview.webp" alt="CHESTER_PUNK 2077 Fastfetch Preview" width="90%" />
</div>

[`fastfetch/chesterpunk-2077.txt`](fastfetch/chesterpunk-2077.txt) and [`fastfetch/config.jsonc`](fastfetch/config.jsonc) pair a custom **CHESTER_PUNK 2077 cyber emblem** with Neon Yellow, Electric Cyan, Glitch Pink, and Neural Purple true-color system telemetry.

```bash
mkdir -p ~/.config/fastfetch
cp fastfetch/config.jsonc fastfetch/chesterpunk-2077.txt ~/.config/fastfetch/
fastfetch
```

---

## Custom ASCII Screensaver

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="CHESTER_PUNK 2077 Custom ASCII Screensaver Preview" width="88%" />
</div>

[`screensaver/chesterpunk-2077.txt`](screensaver/chesterpunk-2077.txt) renders a zero-wrap `68×20` UTF-8 block-art emblem paired with a tracked-out `CHESTER_PUNK 2077` wordmark engineered for `omarchy-screensaver` / `tte`.

```bash
cp ~/.config/omarchy/branding/screensaver.txt ~/.config/omarchy/branding/screensaver.txt.bak.$(date +%Y%m%d-%H%M%S)
cp screensaver/chesterpunk-2077.txt ~/.config/omarchy/branding/screensaver.txt
```

---

## Discord / Vencord Theme

A self-contained [`vencord.theme.css`](vencord.theme.css) theme file (compatible with **Vencord**, **Vesktop**, and **BetterDiscord**, with zero external `@import` dependencies) maps Discord surfaces, active channel rails, mentions, code blocks, and buttons strictly to the **CHESTER_PUNK 2077** palette.

```bash
# Vesktop
mkdir -p ~/.config/vesktop/themes
cp vencord.theme.css ~/.config/vesktop/themes/chesterpunk-2077.theme.css

# Vencord (standalone)
mkdir -p ~/.config/Vencord/themes
cp vencord.theme.css ~/.config/Vencord/themes/chesterpunk-2077.theme.css
```

---

## Installation

### Option 1: Omarchy CLI (Recommended)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-chesterpunk-2077
```

### Option 2: Full Local Install (Includes `ChesterPunk` Cursors + Visibility Verification, GTK Sync Hook, Lockscreen QML Presets & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-chesterpunk-2077.git
cd omarchy-theme-chesterpunk-2077
./install.sh
omarchy-theme-set chesterpunk-2077
```

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

---

## Credits & License

- **Concept & Coolors Cyberpunk 2077 Palette:** **@TheLinuxITGuy**
- **Theme Engineering, Framing, Cursors, QML Lockscreens & Companion Packs:** **Alex Hernandez / Techaeris**
- Released under the **MIT License** (see [`LICENSE`](LICENSE)). See [`CREDITS.md`](CREDITS.md) for the complete 15-plate index and artwork attribution.

*Dedicated in tribute to Chester Bennington (1976–2017).*

---

<div align="center">

Explore more custom Omarchy themes at **[techaeris.com/omarchy-themes-github](https://techaeris.com/omarchy-themes-github/)**

</div>
