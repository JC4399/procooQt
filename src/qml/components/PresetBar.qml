import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

// Preset controls: load an existing preset, save the current sidebar
// selections under a typed name, or delete the selected preset.
FlatSurface {
    id: bar

    property var presetNames: []

    signal loadRequested(string name)
    signal saveRequested(string name)
    signal deleteRequested(string name)

    implicitHeight: content.implicitHeight + 12

    ColumnLayout {
        id: content
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.verticalCenter: parent.verticalCenter
        anchors.leftMargin: 8
        anchors.rightMargin: 8
        spacing: 6

        RowLayout {
            Layout.fillWidth: true
            spacing: 6

            FlatComboBox {
                id: presetCombo
                Layout.fillWidth: true
                model: bar.presetNames
                onActivated: function (index) {
                    bar.loadRequested(presetCombo.textAt(index))
                }
            }

            FlatButton {
                text: qsTr("Delete")
                onClicked: bar.deleteRequested(presetCombo.currentIndex >= 0
                                               ? presetCombo.currentText : "")
            }
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 6

            FlatTextField {
                id: nameField
                Layout.fillWidth: true
                implicitHeight: 26
                placeholderText: qsTr("Save Preset")
                text: skill.presetName
            }

            FlatButton {
                text: qsTr("Save")
                onClicked: bar.saveRequested(nameField.text)
            }
        }
    }
}
