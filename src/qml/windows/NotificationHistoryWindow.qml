import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Window

import "../components"
import "../cards"

// Standalone top-level notification history window: a search field on top and a
// paged list of past notifications below (20 per page, loading more when the
// list is scrolled to the bottom). Instantiated on demand by the Python
// `WindowManager` (exposed to QML as `windows`) via `windows.show_history()`;
// never created at startup.
Window {
    id: historyWindow

    visible: false
    title: qsTr("Notification History")
    width: 720
    height: 640
    minimumWidth: 420
    minimumHeight: 320
    color: Theme.colors.pageBg

    ColumnLayout {
        anchors.fill: parent
        spacing: 0

        // --------------------------------------------------------------
        //  Search bar
        // --------------------------------------------------------------
        SearchBar {
            Layout.fillWidth: true
            placeholderText: qsTr("Search history...")
            text: notification.historySearch
            onSearchChanged: function (text) {
                notification._handle_history_search(text)
            }
        }

        // --------------------------------------------------------------
        //  Paged notification cards
        // --------------------------------------------------------------
        NotificationList {
            id: list

            Layout.fillWidth: true
            Layout.fillHeight: true
            model: notification.history_model

            onAtYEndChanged: {
                if (atYEnd)
                    notification._handle_load_more()
            }

            footer: Item {
                width: ListView.view.width
                implicitHeight: 32
                visible: !notification.historyExhausted

                MonoText {
                    anchors.centerIn: parent
                    text: qsTr("Loading...")
                    color: Theme.colors.textDisabled
                }
            }
        }
    }

    MonoText {
        anchors.centerIn: parent
        visible: notification.history_model.count === 0
        text: qsTr("No notifications.")
        color: Theme.colors.textDisabled
    }
}
