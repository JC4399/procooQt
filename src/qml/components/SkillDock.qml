import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Window

// Per-panel skill/tool dock. Collapsed it is a thin rail at the panel's right
// edge with an arrow; expanded it covers the panel's chat area with its own
// collapse rail on the left. Collapsed by default; one instance per chat panel.
Item {
    id: dock

    property bool expanded: false
    property string chatId: ""
    // Width of the expanded panel (user-adjustable via the left edge).
    property real expandedWidth: 380

    // Width of the thin rail shown when collapsed (also reserved in the layout).
    readonly property real railWidth: 18

    signal openEditorRequested()

    onExpandedChanged: {
        if (expanded && chatId !== "")
            skill._handle_chat_activated(chatId)
    }
    onChatIdChanged: {
        if (expanded && chatId !== "")
            skill._handle_chat_activated(chatId)
    }

    // ------------------------------------------------------------------
    //  Outside-press catcher
    // ------------------------------------------------------------------

    // Press anywhere in this panel's body outside the expanded dock to
    // collapse it. The press is passed through (accepted = false) so the
    // underlying chat list / input still reacts to the same click.
    MouseArea {
        id: outsideCatcher
        enabled: dock.expanded
        visible: dock.expanded
        x: dock.parent ? -dock.parent.width : 0
        width: dock.parent ? dock.parent.width - expandedPanel.width : 0
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        onPressed: function (mouse) {
            dock.expanded = false
            mouse.accepted = false
        }
    }

    // ------------------------------------------------------------------
    //  Collapsed rail (right edge)
    // ------------------------------------------------------------------

    FlatSurface {
        id: collapsedRail
        anchors.right: parent.right
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        width: dock.railWidth
        visible: !dock.expanded

        MonoText {
            anchors.centerIn: parent
            text: "\u25c0"
            color: Theme.colors.textSecondary
        }

        MouseArea {
            anchors.fill: parent
            hoverEnabled: true
            onClicked: dock.expanded = true
        }
    }

    // ------------------------------------------------------------------
    //  Expanded panel
    // ------------------------------------------------------------------

    FlatSurface {
        id: expandedPanel
        anchors.right: parent.right
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        width: Math.max(220, Math.min((dock.parent ? dock.parent.width - 40 : 800),
                                      dock.expandedWidth))
        visible: dock.expanded
        z: 1

        // Collapse rail on the panel's left edge (also the resize handle).
        Rectangle {
            id: expandedRail
            anchors.left: parent.left
            anchors.top: parent.top
            anchors.bottom: parent.bottom
            width: dock.railWidth
            color: Theme.colors.elevatedBg
            border.color: Theme.colors.borderDefault
            border.width: 1
            radius: 0

            MonoText {
                anchors.centerIn: parent
                text: "\u25b6"
                color: Theme.colors.textSecondary
            }

            MouseArea {
                id: railArea
                anchors.fill: parent
                hoverEnabled: true
                cursorShape: Qt.SizeHorCursor

                property real startWidth: 0
                property real startSceneX: 0
                property bool moved: false

                function sceneX(mx) {
                    var root = Window.window ? Window.window.contentItem : null
                    return railArea.mapToItem(root, mx, 0).x
                }

                onPressed: function (mouse) {
                    railArea.startWidth = dock.expandedWidth
                    railArea.startSceneX = railArea.sceneX(mouse.x)
                    railArea.moved = false
                }
                onPositionChanged: function (mouse) {
                    if (!pressed)
                        return
                    var delta = railArea.startSceneX - railArea.sceneX(mouse.x)
                    if (Math.abs(delta) > 3)
                        railArea.moved = true
                    if (railArea.moved) {
                        var maxWidth = (dock.parent ? dock.parent.width - 40 : 800)
                        dock.expandedWidth = Math.max(220, Math.min(maxWidth,
                                                                     railArea.startWidth + delta))
                    }
                }
                onReleased: {
                    if (!railArea.moved)
                        dock.expanded = false
                }
                onCanceled: railArea.moved = false
            }
        }

        ColumnLayout {
            anchors.left: expandedRail.right
            anchors.right: parent.right
            anchors.top: parent.top
            anchors.bottom: parent.bottom
            spacing: 0

            RowLayout {
                Layout.fillWidth: true
                Layout.margins: 6
                spacing: 6

                FlatComboBox {
                    id: modelCombo
                    Layout.fillWidth: true
                    enabled: dock.chatId !== ""
                    model: session.modelNames
                    currentIndex: Math.max(0, session.modelNames.indexOf(
                                               session.modelNameFor(dock.chatId)))
                    onActivated: function (index) {
                        session._handle_model_changed(dock.chatId, modelCombo.textAt(index))
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Theme.colors.borderDefault
            }

            PresetBar {
                id: presetBar
                Layout.fillWidth: true
                presetNames: skill.presetNames
                onLoadRequested: function (name) { skill._handle_load_preset(name) }
                onSaveRequested: function (name) {
                    skill.presetName = name
                    skill._handle_save_preset()
                }
                onDeleteRequested: function (name) { skill._handle_delete_preset(name) }
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Theme.colors.borderDefault
            }

            RowLayout {
                Layout.fillWidth: true
                Layout.margins: 6
                spacing: 6

                FlatTextField {
                    id: searchField
                    Layout.fillWidth: true
                    implicitHeight: 26
                    placeholderText: qsTr("Search...")
                    onTextChanged: skill._handle_search_changed(text)
                }

                FlatButton {
                    implicitWidth: 26
                    text: qsTr("\u00d7")
                    visible: searchField.text.length > 0
                    onClicked: {
                        searchField.text = ""
                        skill._handle_clear_search()
                    }
                }
            }

            ListView {
                id: skillList
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.preferredHeight: 420
                clip: true
                spacing: 0
                model: skill.skill_model

                delegate: Item {
                    width: skillList.width
                    height: 28

                    SkillNode {
                        anchors.fill: parent
                        path: model.path
                        name: model.name
                        depth: model.depth
                        isFolder: model.is_folder
                        activated: model.activated
                        hasTools: model.has_tools
                        expanded: model.expanded
                        skillCount: model.skill_count
                        selectedCount: model.selected_count
                        onActivatedToggled: function (path, checked) {
                            skill._handle_skill_toggle(path, checked)
                        }
                        onFolderToggled: function (path, expanded) {
                            skill._handle_folder_toggle(path, expanded)
                        }
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Theme.colors.borderDefault
            }

            RowLayout {
                Layout.fillWidth: true
                Layout.leftMargin: 8
                Layout.rightMargin: 8
                height: 24
                spacing: 2

                MonoText {
                    Layout.fillWidth: true
                    text: qsTr("Tools")
                    color: Theme.colors.textPrimary
                    font.bold: true
                }

                MonoText {
                    Layout.preferredWidth: 34
                    text: qsTr("Allow")
                    color: Theme.colors.textSecondary
                    horizontalAlignment: Text.AlignHCenter
                }

                MonoText {
                    Layout.preferredWidth: 34
                    text: qsTr("Ask")
                    color: Theme.colors.textSecondary
                    horizontalAlignment: Text.AlignHCenter
                }

                MonoText {
                    Layout.preferredWidth: 34
                    text: qsTr("Block")
                    color: Theme.colors.textSecondary
                    horizontalAlignment: Text.AlignHCenter
                }
            }

            Flickable {
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.preferredHeight: 220
                clip: true
                contentHeight: toolColumn.implicitHeight
                boundsBehavior: Flickable.StopAtBounds

                Column {
                    id: toolColumn
                    width: parent.width

                    Repeater {
                        model: skill.tool_model

                        delegate: ToolGroup {
                            width: toolColumn.width
                            toolName: model.tool_name
                            skillDisplayName: model.skill_display_name
                            mode: model.mode
                            isGroupStart: model.is_group_start
                            onModeSelected: function (toolName, mode) {
                                skill._handle_tool_mode_change(toolName, mode)
                            }
                        }
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                height: 1
                color: Theme.colors.borderDefault
            }

            RowLayout {
                Layout.fillWidth: true
                Layout.margins: 6
                spacing: 6

                FlatButton {
                    Layout.fillWidth: true
                    implicitWidth: 60
                    text: qsTr("Open Editor")
                    baseColor: Theme.colors.buttonPrimaryBg
                    labelColor: Theme.colors.buttonPrimaryFg
                    onClicked: dock.openEditorRequested()
                }
            }
        }
    }
}
