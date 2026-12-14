import QtQuick
import QtQuick.Controls

// Flat square text input with the shared input fill, focus border, and font.
// Use sites set placeholderText / text / handlers and any layout hints.
TextField {
    id: field

    color: Theme.colors.inputText
    placeholderTextColor: Theme.colors.textDisabled
    font.family: Theme.fontMono
    font.pointSize: Theme.metrics.fontSizeBase

    background: Rectangle {
        color: Theme.colors.inputFill
        border.color: field.activeFocus ? Theme.colors.inputFocusedBorder
                                        : Theme.colors.inputBorder
        border.width: 1
        radius: 0
    }
}
