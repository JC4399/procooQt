import QtQuick
import QtQuick.Controls

// Flat square combo box with the shared input styling, indicator, and popup.
// Use sites set model / currentIndex / enabled / onActivated.
ComboBox {
    id: combo

    implicitHeight: 26
    font.family: Theme.fontMono
    font.pointSize: Theme.metrics.fontSizeBase

    background: Rectangle {
        color: Theme.colors.inputFill
        border.color: combo.activeFocus ? Theme.colors.inputFocusedBorder
                                        : Theme.colors.inputBorder
        border.width: 1
        radius: 0
    }

    contentItem: Text {
        leftPadding: 6
        text: combo.displayText
        color: Theme.colors.inputText
        font: combo.font
        verticalAlignment: Text.AlignVCenter
        elide: Text.ElideRight
    }

    indicator: MonoText {
        x: combo.width - width - 6
        y: combo.topPadding + (combo.availableHeight - height) / 2
        text: "\u25be"
        color: Theme.colors.textSecondary
    }

    popup: Popup {
        y: combo.height
        width: combo.width
        implicitHeight: contentItem.implicitHeight
        padding: 0
        background: FlatSurface {}
        contentItem: ListView {
            clip: true
            implicitHeight: contentHeight
            model: combo.delegateModel
            currentIndex: combo.highlightedIndex
            highlightMoveDuration: 0
        }
    }

    delegate: ItemDelegate {
        width: combo.width
        height: 24
        padding: 0
        highlighted: combo.highlightedIndex === index
        background: Rectangle {
            color: highlighted ? Theme.colors.hoverBg : Theme.colors.surfaceBg
            border.color: Theme.colors.borderLight
            border.width: 1
            radius: 0
        }
        contentItem: MonoText {
            leftPadding: 6
            text: modelData
            color: Theme.colors.textPrimary
            verticalAlignment: Text.AlignVCenter
            elide: Text.ElideRight
        }
    }
}
