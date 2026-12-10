import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.components as PC3
import org.kde.kirigami as Kirigami
import org.kde.plasma.workspace.calendar as PlasmaCalendar

// Relógio da barra superior: "Qui. 10 de dez. 11:30" (primeira letra maiúscula,
// o que o relógio padrão do Plasma não permite), com o calendário do Plasma ao clicar.
PlasmoidItem {
    id: root
    property date now: new Date()
    // Formato no padrão do Qt; o resultado tem a primeira letra em maiúscula.
    readonly property string format: "ddd d 'de' MMM HH:mm"

    function label() {
        const s = Qt.locale().toString(now, format)
        return s.charAt(0).toLocaleUpperCase() + s.slice(1)
    }

    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    toolTipMainText: Qt.locale().toString(now, "dddd, d 'de' MMMM 'de' yyyy")
    toolTipSubText: ""

    Timer {
        // acorda a cada virada de minuto
        interval: 1000; running: true; repeat: true; triggeredOnStart: true
        onTriggered: { const d = new Date(); if (d.getMinutes() !== root.now.getMinutes() || d.getDate() !== root.now.getDate()) root.now = d }
    }

    compactRepresentation: MouseArea {
        // folga à esquerda igual ao espaço entre os ícones da bandeja
        Layout.minimumWidth: text.implicitWidth + Kirigami.Units.largeSpacing + Kirigami.Units.smallSpacing * 2
        Layout.preferredWidth: Layout.minimumWidth
        onClicked: root.expanded = !root.expanded
        PC3.Label {
            id: text
            anchors.right: parent.right
            anchors.rightMargin: Kirigami.Units.smallSpacing
            anchors.verticalCenter: parent.verticalCenter
            text: root.label()
            font.weight: Font.Normal
            font.pointSize: 9.5
        }
    }

    fullRepresentation: PlasmaCalendar.MonthView {
        Layout.minimumWidth: Kirigami.Units.gridUnit * 20
        Layout.minimumHeight: Kirigami.Units.gridUnit * 20
        today: root.now
        borderOpacity: 0.25
    }
}
