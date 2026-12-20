// CHESTER_PUNK 2077 — MeteoraGlitch — Night City Asymmetric Side-Rail HUD Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Leaves the center and right wallpaper focal art completely unobstructed while
// anchoring a gritty Night City telemetry rail along the bottom-left with a
// Neon Yellow (#FDF500) -> Hyper Magenta (#CB1DCD) -> Electric Cyan (#37EBF3)
// vertical spine, Blood Red (#710000) secondary framing, and live weather.
// Edit here or with:
//   omarchy-shell lock editDesign my-meteoraglitch
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 3

  readonly property int marginX: Math.round(Math.max(48, width * 0.048))
  readonly property int marginY: Math.round(Math.max(44, height * 0.056))
  readonly property int hudWidth: Math.min(428, Math.round(width * 0.30))

  // CHESTER_PUNK 2077 Core Palette
  readonly property color shadowBg: "#13141a"
  readonly property color darkConcrete: "#1b1d24"
  readonly property color raisinBlack: "#272932"
  readonly property color overpassGray: "#343745"
  readonly property color bloodRed: "#710000"
  readonly property color brightCrimson: "#ff6e7e"
  readonly property color neonYellow: "#fdf500"
  readonly property color keppelCyan: "#1ac5b0"
  readonly property color electricCyan: "#37ebf3"
  readonly property color neuralPurple: "#9370db"
  readonly property color glitchPink: "#e455ae"
  readonly property color hyperMagenta: "#cb1dcd"
  readonly property color ashBone: "#d1c5c0"
  readonly property color warmBone: "#efe7e3"
  readonly property color concreteDust: "#8e868c"

  readonly property color panelSurface: Qt.rgba(27 / 255, 29 / 255, 36 / 255, 0.86)
  readonly property color inputFill: Qt.rgba(19 / 255, 20 / 255, 26 / 255, 0.94)
  readonly property color softShadow: Qt.rgba(10 / 255, 11 / 255, 15 / 255, 0.80)

  readonly property string displayFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["Space Grotesk", "Commissioner", "Inter", "Adwaita Sans", "DejaVu Sans"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "sans-serif"
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Active CHESTER_PUNK 2077 Wallpaper
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.03
    dim: 0.14
    contrast: 0.05
    vignette: true
    vignetteTop: 0.22
    vignetteMiddle: 0.04
    vignetteBottom: 0.34
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Bottom-Left Night City Telemetry Rail
  Rectangle {
    id: hudCard
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.hudWidth
    height: hudCol.implicitHeight + 44
    radius: 3
    color: lock.panelSurface
    border.width: 1
    border.color: lock.bloodRed

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.80
      shadowVerticalOffset: 10
    }

    // Left 3px high-voltage vertical cyber spine
    Column {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      width: 3
      spacing: 0

      Rectangle { width: 3; height: parent.height * 0.44; color: lock.neonYellow }
      Rectangle { width: 3; height: parent.height * 0.22; color: lock.hyperMagenta }
      Rectangle { width: 3; height: parent.height * 0.34; color: lock.electricCyan }
    }

    Column {
      id: hudCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 24
      anchors.rightMargin: 22
      spacing: 10

      // Status pill header
      Row {
        visible: !lock.hideTime
        spacing: 8

        Rectangle {
          width: 7; height: 7; radius: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.neonYellow
        }

        Text {
          text: lock.fingerprintConfigured
            ? lock.fingerprintHint(lock.tr("BIOMETRIC LINK READY")).toUpperCase()
            : "CHESTER_PUNK 2077  //  KABUKI SECTOR"
          textFormat: Text.PlainText
          color: lock.electricCyan
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.72)
          font.weight: Font.Bold
          font.letterSpacing: 2.2
        }
      }

      // Bold Neon Yellow corner clock
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.neonYellow
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 5.2)
        font.weight: Font.Bold
        font.letterSpacing: 3
        minimumPixelSize: 28
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.92
      }

      // Date + Weather readout
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("ddd") + "  •  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.ashBone
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.82)
          font.weight: Font.Medium
          font.letterSpacing: 2.0
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.keppelCyan
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.76)
          font.weight: Font.Medium
          font.letterSpacing: 1.6
        }
      }

      // Cyber passcode input
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 44
        radius: 3
        outlineThickness: 2
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("JACK IN // PASSCODE")
        color: lock.inputFill
        textColor: lock.neonYellow
        mutedColor: lock.concreteDust
        accentColor: lock.electricCyan
        errorColor: lock.brightCrimson
        outlineColor: lock.activeInput ? lock.neonYellow : lock.bloodRed
        outlineErrorColor: lock.brightCrimson
      }

      Binding {
        target: field.input
        property: "color"
        value: field.revealed ? lock.warmBone : lock.neonYellow
      }

      // Footer telemetry
      Text {
        opacity: lock.snapshotMode ? 0 : 0.84
        text: lock.failedAttempts > 0
          ? lock.tr(lock.failedAttempts === 1 ? "ICE ALERT: 1 FAILED ATTEMPT" : "ICE ALERT: %1 FAILED ATTEMPTS").arg(lock.failedAttempts)
          : (lock.userName.toUpperCase() + "  •  BUILT BY TECHAERIS")
        textFormat: Text.PlainText
        color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.glitchPink
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.72)
        font.weight: Font.Medium
        font.letterSpacing: 1.8
      }
    }
  }
}
