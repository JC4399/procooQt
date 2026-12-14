import QtQuick

// Flat square surface: the neutral panel background with a 1px border. Use sites
// set anchors / size / children and may override color or border.color.
Rectangle {
    color: Theme.colors.surfaceBg
    border.color: Theme.colors.borderDefault
    border.width: 1
    radius: 0
}
