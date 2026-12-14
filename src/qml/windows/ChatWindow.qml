import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Window

import "../components"

// Secondary per-session window. Instantiated by the Python `WindowManager` with
// a private QML context that supplies this window's own `session`, `chat`, and
// `skill`; `Theme`, `toasts`, `editor`, `automation`, `notification`, and
// `windows` come from the shared root context. The editor and notification
// history windows are singletons owned by the primary window, so requests here
// are routed through `windows` instead of showing local instances.
ApplicationWindow {
    id: root

    visible: true
    width: 1200
    height: 800
    minimumWidth: 900
    minimumHeight: 600
    title: qsTr("ProcooQt \u2014 ") + (session.activeSessionName || "")
    color: Theme.colors.pageBg
    flags: Qt.Window | Qt.FramelessWindowHint

    AppShell {
        anchors.fill: parent
        title: root.title
    }
}
