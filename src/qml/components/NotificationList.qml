import QtQuick
import QtQuick.Controls

import "../cards"

// Notification card list shared by the bell page and the history window. Use
// sites set `model` and may add `footer` / `onAtYEndChanged`.
ListView {
    id: list

    clip: true
    spacing: 8
    topMargin: 10
    bottomMargin: 10
    leftMargin: 10
    rightMargin: 10

    delegate: NotificationCard {
        width: list.width - 20
        itemId: model.id
        kind: model.kind
        task: model.task
        message: model.message
        timestamp: model.timestamp
        read: model.read

        onConfirmRequested: function (id) {
            notification._handle_confirm(id)
        }
        onDebugRequested: function (id) {
            notification._handle_debug(id)
        }
    }
}
