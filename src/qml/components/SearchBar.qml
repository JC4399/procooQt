import QtQuick

// Flat search bar: a bordered surface with an inset text field. Use sites set
// `text` / `placeholderText` and handle `searchChanged`.
FlatSurface {
    id: bar

    property alias text: field.text
    property alias placeholderText: field.placeholderText

    signal searchChanged(string text)

    implicitHeight: 44

    FlatTextField {
        id: field

        anchors.fill: parent
        anchors.margins: 6
        selectByMouse: true

        onTextChanged: bar.searchChanged(text)
    }
}
