import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../components"
import "../cards"

// Notification page: a scrolling list of notification cards with a "View
// history" action pinned to the bottom. Opening the page marks success logs as
// read (they stay visible, dimmed, until the page is closed); info and error
// cards stay until the user confirms them.
Rectangle {
    id: panel

    color: Theme.colors.pageBg

    signal viewHistoryRequested()

    onVisibleChanged: {
        if (visible)
            notification._handle_page_opened()
        else
            notification._handle_page_closed()
    }

    ColumnLayout {
        anchors.fill: parent
        spacing: 0

        // --------------------------------------------------------------
        //  Notification cards
        // --------------------------------------------------------------
        NotificationList {
            Layout.fillWidth: true
            Layout.fillHeight: true
            model: notification.notification_model
        }

        // --------------------------------------------------------------
        //  Bottom bar
        // --------------------------------------------------------------
        FlatSurface {
            Layout.fillWidth: true
            implicitHeight: 44

            RowLayout {
                anchors.fill: parent
                anchors.margins: 8
                spacing: 6

                Item { Layout.fillWidth: true }

                FlatButton {
                    text: qsTr("View history")
                    onClicked: panel.viewHistoryRequested()
                }
            }
        }
    }

    MonoText {
        anchors.centerIn: parent
        visible: notification.notification_model.count === 0
        text: qsTr("No notifications.")
        color: Theme.colors.textDisabled
    }
}
