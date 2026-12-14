import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

// Tool-approval bar. Hidden unless the chat controller reports a pending tool
// call; Approve/Deny release the blocked generation loop.
Rectangle {
    id: bar

    property bool resolving: false
    property bool approvalVisible: false
    property string approvalText: ""
    property string chatId: ""

    visible: bar.approvalVisible
    implicitHeight: visible ? content.implicitHeight + 16 : 0
    color: Theme.colors.approvalBg
    border.color: Theme.colors.approvalBorder
    border.width: 1
    radius: 0

    onVisibleChanged: {
        if (visible)
            bar.resolving = false
    }

    ColumnLayout {
        id: content
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.verticalCenter: parent.verticalCenter
        anchors.margins: 8
        spacing: 6

        MonoText {
            Layout.fillWidth: true
            text: bar.approvalText
            color: Theme.colors.textPrimary
            wrapMode: Text.WordWrap
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 6

            FlatButton {
                implicitHeight: 28
                text: qsTr("Approve")
                baseColor: Theme.colors.buttonApproveBg
                labelColor: Theme.colors.buttonApproveFg
                enabled: !bar.resolving
                onClicked: {
                    bar.resolving = true
                    chat._handle_approve_for(bar.chatId)
                }
            }

            FlatButton {
                implicitHeight: 28
                text: qsTr("Deny")
                enabled: !bar.resolving
                onClicked: {
                    bar.resolving = true
                    chat._handle_deny_for(bar.chatId, reasonField.text)
                }
            }

            FlatTextField {
                id: reasonField
                Layout.fillWidth: true
                placeholderText: qsTr("Deny reason (Optional)")
            }
        }
    }
}
