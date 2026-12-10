import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.kirigami as Kirigami
import org.kde.ksysguard.sensors as Sensors

PlasmoidItem {
    id: root
    preferredRepresentation: fullRepresentation
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground

    Sensors.Sensor { id: cpu;  sensorId: "cpu/all/usage";               updateRateLimit: 2000 }
    Sensors.Sensor { id: ram;  sensorId: "memory/physical/usedPercent"; updateRateLimit: 2000 }
    Sensors.Sensor { id: temp; sensorId: "cpu/all/averageTemperature";  updateRateLimit: 2000 }

    fullRepresentation: RowLayout {
        spacing: Kirigami.Units.largeSpacing * 2
        Layout.minimumWidth: implicitWidth
        Layout.preferredWidth: implicitWidth

        Repeater {
            model: [
                { icon: "", file: "cpu", text: Math.round(cpu.value || 0) + "%" },
                { icon: "", file: "ram", text: Math.round(ram.value || 0) + "%" },
                { icon: "temperature-normal-symbolic", text: Math.round(temp.value || 0) + "°C" }
            ]
            RowLayout {
                spacing: Kirigami.Units.smallSpacing
                Image {
                    visible: !!modelData.file
                    source: modelData.file ? Qt.resolvedUrl(modelData.file + (Kirigami.Theme.textColor.hslLightness > 0.5 ? "" : "-dark") + ".svg") : ""
                    sourceSize: Qt.size(Kirigami.Units.iconSizes.small, Kirigami.Units.iconSizes.small)
                    Layout.preferredWidth: Kirigami.Units.iconSizes.small
                    Layout.preferredHeight: Kirigami.Units.iconSizes.small
                }
                Kirigami.Icon {
                    visible: !modelData.file
                    source: modelData.icon
                    fallback: "utilities-system-monitor-symbolic"
                    isMask: true
                    color: Kirigami.Theme.textColor
                    Layout.preferredWidth: Kirigami.Units.iconSizes.small
                    Layout.preferredHeight: Kirigami.Units.iconSizes.small
                }
                PC3.Label { text: modelData.text; font.pointSize: 9.5 }
            }
        }
    }
}
