// CHESTER_PUNK 2077 — HybridTheory — Centered Neon HUD & Broken-Hex Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features the active CHESTER_PUNK 2077 wallpaper beneath a moody Raisin Black
// (#272932) cyber-scrim, a centered Neon Yellow (#FDF500) clock with Electric
// Cyan (#37EBF3) & Glitch Magenta (#CB1DCD) chromatic framing, Blood Red
// (#710000) secondary brackets, and an animated broken-hexagon cyber halo.
// Edit here or with:
//   omarchy-shell lock editDesign my-hybridtheory
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 4

  // CHESTER_PUNK 2077 Core Palette
  readonly property color shadowBg: "#13141a"
  readonly property color darkConcrete: "#1b1d24"
  readonly property color raisinBlack: "#272932"
  readonly property color overpassGray: "#343745"
  readonly property color glitchPlum: "#3d2846"
  readonly property color bloodRed: "#710000"
  readonly property color crimsonRed: "#e34b5c"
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

  readonly property color cardSurface: Qt.rgba(27 / 255, 29 / 255, 36 / 255, 0.88)
  readonly property color inputFill: Qt.rgba(19 / 255, 20 / 255, 26 / 255, 0.94)
  readonly property color softShadow: Qt.rgba(10 / 255, 11 / 255, 15 / 255, 0.82)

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

  // 1. Active CHESTER_PUNK 2077 wallpaper with dark cyber-concrete vignette
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.06
    dim: 0.24
    contrast: 0.06
    vignette: true
    vignetteTop: 0.34
    vignetteMiddle: 0.08
    vignetteBottom: 0.42
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Cyber-Concrete Clock Plaque with Neon Yellow & Blood Red Framing
  Rectangle {
    id: centerPlaque
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(32, Math.min(68, lock.height * 0.052)))
    width: Math.max(clockCol.implicitWidth + 188, 628)
    height: clockCol.implicitHeight + 104
    radius: 4
    color: lock.cardSurface
    border.width: 2
    border.color: lock.bloodRed
    clip: true

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.85
      shadowVerticalOffset: 12
    }

    // Geometric corner cyber brackets & subtle background broken-hexagon ring
    Canvas {
      id: cyberFrameCanvas
      anchors.fill: parent
      onPaint: {
        var ctx = getContext("2d")
        ctx.clearRect(0, 0, width, height)

        // Subtle inner Neon Yellow corner brackets
        var m = 10
        var L = 28
        ctx.strokeStyle = "#fdf500"
        ctx.lineWidth = 2.2
        ctx.beginPath()
        // Top-left
        ctx.moveTo(m, m + L); ctx.lineTo(m, m); ctx.lineTo(m + L, m)
        // Top-right
        ctx.moveTo(width - m - L, m); ctx.lineTo(width - m, m); ctx.lineTo(width - m, m + L)
        // Bottom-left
        ctx.moveTo(m, height - m - L); ctx.lineTo(m, height - m); ctx.lineTo(m + L, height - m)
        // Bottom-right
        ctx.moveTo(width - m - L, height - m); ctx.lineTo(width - m, height - m); ctx.lineTo(width - m, height - m - L)
        ctx.stroke()

        // Electric Cyan telemetry hairline across top edge
        ctx.strokeStyle = "rgba(55, 235, 243, 0.55)"
        ctx.lineWidth = 1.2
        ctx.beginPath()
        ctx.moveTo(m + L + 12, m)
        ctx.lineTo(width - m - L - 12, m)
        ctx.stroke()

        // Glitch Magenta telemetry hairline across bottom edge
        ctx.strokeStyle = "rgba(203, 29, 205, 0.55)"
        ctx.beginPath()
        ctx.moveTo(m + L + 12, height - m)
        ctx.lineTo(width - m - L - 12, height - m)
        ctx.stroke()

        // Faint centered broken-hexagon tribute watermark behind clock
        var cx = width / 2
        var cy = height / 2
        var r = Math.min(width, height) * 0.42
        ctx.strokeStyle = "rgba(147, 112, 219, 0.16)"
        ctx.lineWidth = 2.0
        for (var k = 0; k < 6; k++) {
          if (k === 1) continue // iconic open gap
          var a0 = (k * 60 - 90) * Math.PI / 180
          var a1 = ((k + 1) * 60 - 90) * Math.PI / 180
          ctx.beginPath()
          ctx.moveTo(cx + r * Math.cos(a0), cy + r * Math.sin(a0))
          ctx.lineTo(cx + r * Math.cos(a1), cy + r * Math.sin(a1))
          ctx.stroke()
        }
      }
      onWidthChanged: requestPaint()
      onHeightChanged: requestPaint()
    }

    Column {
      id: clockCol
      anchors.centerIn: parent
      spacing: 10

      // Top telemetry eyebrow
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: "◈  CHESTER_PUNK 2077  //  NIGHT CITY LINK  ◈"
        textFormat: Text.PlainText
        color: lock.electricCyan
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.74)
        font.weight: Font.Bold
        font.letterSpacing: 3.4
      }

      // Primary Neon Yellow (#FDF500) Clock with subtle Cyan/Magenta chromatic echo
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 8

        Item {
          width: hhText.implicitWidth
          height: hhText.implicitHeight

          Text {
            x: -2; y: 1
            text: lock.clock("HH")
            textFormat: Text.PlainText
            color: lock.hyperMagenta
            opacity: 0.42
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
          Text {
            x: 2; y: -1
            text: lock.clock("HH")
            textFormat: Text.PlainText
            color: lock.electricCyan
            opacity: 0.36
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
          Text {
            id: hhText
            text: lock.clock("HH")
            textFormat: Text.PlainText
            color: lock.neonYellow
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
        }

        Text {
          text: ":"
          textFormat: Text.PlainText
          color: lock.glitchPink
          font.family: lock.displayFont
          font.pixelSize: Math.round(Style.font.baseSize * 6.2)
          font.weight: Font.Bold
          anchors.verticalCenter: parent.verticalCenter
          anchors.verticalCenterOffset: -6
        }

        Item {
          width: mmText.implicitWidth
          height: mmText.implicitHeight

          Text {
            x: -2; y: 1
            text: lock.clock("mm")
            textFormat: Text.PlainText
            color: lock.hyperMagenta
            opacity: 0.42
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
          Text {
            x: 2; y: -1
            text: lock.clock("mm")
            textFormat: Text.PlainText
            color: lock.electricCyan
            opacity: 0.36
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
          Text {
            id: mmText
            text: lock.clock("mm")
            textFormat: Text.PlainText
            color: lock.neonYellow
            font.family: lock.displayFont
            font.pixelSize: Math.round(Style.font.baseSize * 7.5)
            font.weight: Font.Bold
            font.letterSpacing: 4
          }
        }
      }

      // Neon Yellow -> Hyper Magenta -> Electric Cyan cyber divider
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 6

        Rectangle { width: 72; height: 2; color: lock.neonYellow }
        Rectangle { width: 34; height: 2; color: lock.hyperMagenta }
        Rectangle { width: 72; height: 2; color: lock.electricCyan }
      }

      // Date readout
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 4
        text: (lock.date("dddd") + "  //  " + lock.date("MMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.ashBone
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.86)
        font.weight: Font.Medium
        font.letterSpacing: 2.6
      }

      // Live weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.keppelCyan
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.80)
        font.weight: Font.Medium
        font.letterSpacing: 2.0
      }
    }
  }

  // 3. Passcode Field & Cyber-Telemetry Status
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.22)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 372
      height: 48
      radius: 4
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("NEURAL PASSCODE")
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

    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 0.90
      text: lock.failedAttempts > 0
        ? lock.tr(lock.failedAttempts === 1 ? "BREACH DETECTED: 1 FAILED ATTEMPT" : "BREACH DETECTED: %1 FAILED ATTEMPTS").arg(lock.failedAttempts)
        : (lock.userName.toUpperCase() + "  //  IN THE END, IT DOESN'T EVEN MATTER")
      textFormat: Text.PlainText
      color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.ashBone
      font.family: lock.monoFont
      font.pixelSize: Math.round(Style.font.baseSize * 0.74)
      font.weight: Font.Medium
      font.letterSpacing: 2.2
    }
  }
}
