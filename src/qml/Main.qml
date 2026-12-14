import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Window

import "components"

ApplicationWindow {
    id: root

    visible: true
    width: 1440
    height: 900
    minimumWidth: 1024
    minimumHeight: 640
    title: qsTr("ProcooQt")
    color: Theme.colors.pageBg
    flags: Qt.Window | Qt.FramelessWindowHint

    // Closing the primary window quits the app; the shared editor / history
    // windows are owned by the Python WindowManager and close independently.
    onClosing: Qt.quit()

    AppShell {
        anchors.fill: parent
        title: root.title
    }
}
