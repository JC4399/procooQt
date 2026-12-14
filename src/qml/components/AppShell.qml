import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../panels"

// Application shell shared by the primary window and every secondary session
// window: title bar, split workspace, automation page, notification page, and
// the toast host. The windows differ only in size, title, and whether closing
// them quits the app, so that stays in each window file.
Item {
    id: shell

    // Window title shown in the custom title bar.
    property string title: ""

    // Active central content view: "chat", "automation", or "notification".
    property string activeContent: "chat"

    TitleBar {
        id: titleBar
        anchors.top: parent.top
        anchors.left: parent.left
        anchors.right: parent.right
        title: shell.title
        activeContent: shell.activeContent
        logCount: notification.logCount
        infoCount: notification.infoCount
        errorCount: notification.errorCount
        onContentSelected: function (content) {
            shell.activeContent = content
        }
    }

    SplitWorkspace {
        anchors.top: titleBar.bottom
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        visible: shell.activeContent === "chat"
        onOpenEditorRequested: windows.show_editor()
    }

    AutomationPanel {
        anchors.top: titleBar.bottom
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        visible: shell.activeContent === "automation"
    }

    NotificationPanel {
        anchors.top: titleBar.bottom
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        visible: shell.activeContent === "notification"
        onViewHistoryRequested: {
            notification._handle_view_history()
            windows.show_history()
        }
    }

    ToastHost {
        anchors.top: titleBar.bottom
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.bottom: parent.bottom
        notifier: toasts
    }
}
