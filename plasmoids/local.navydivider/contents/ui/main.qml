import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.kirigami as Kirigami

// Linha vertical fina (horizontal em painéis verticais), na cor do texto com baixa opacidade.
PlasmoidItem {
    id: root
    readonly property bool vertical: Plasmoid.formFactor === PlasmaCore.Types.Vertical
    preferredRepresentation: fullRepresentation
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground

    // Os itens do gerenciador de tarefas já trazem folga em volta do ícone e os widgets
    // depois do divisor não; por isso a linha fica deslocada para o início, deixando
    // `extra` px a mais depois dela (configurável em General/extraAfter).
    readonly property int extra: Plasmoid.configuration.extraAfter

    fullRepresentation: Item {
        readonly property int side: Kirigami.Units.smallSpacing + Kirigami.Units.smallSpacing / 2
        Layout.minimumWidth: root.vertical ? -1 : side * 2 + 1 + root.extra
        Layout.maximumWidth: root.vertical ? -1 : Layout.minimumWidth
        Layout.minimumHeight: root.vertical ? side * 2 + 1 + root.extra : -1
        Layout.maximumHeight: root.vertical ? Layout.minimumHeight : -1
        Rectangle {
            x: root.vertical ? (parent.width - width) / 2 : parent.side
            y: root.vertical ? parent.side : (parent.height - height) / 2
            width: root.vertical ? parent.width * 0.6 : 1
            height: root.vertical ? 1 : parent.height * 0.6
            color: Kirigami.Theme.textColor
            opacity: 0.3
        }
    }
}
