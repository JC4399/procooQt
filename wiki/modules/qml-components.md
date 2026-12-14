# qml.components — shared QML components

Source: `src/qml/components/`

## Purpose

View-only building blocks shared by the panels, cards, and windows. They carry
the flat square styling (zero radius, explicit borders) and the application
font so no panel re-declares them.

## Deliverables

| Component | Base | What it owns |
|---|---|---|
| `AppShell.qml` | `Item` | Title bar, split workspace, automation page, notification page, and toast host — the body shared by `Main.qml` and `windows/ChatWindow.qml` |
| `MonoText.qml` | `Text` | `Theme.fontMono` + `Theme.metrics.fontSizeBase` |
| `FlatSurface.qml` | `Rectangle` | `surfaceBg` fill, `borderDefault` 1 px border, zero radius |
| `FlatTextField.qml` | `TextField` | input fill, focus/normal border, input colours, mono font |
| `FlatComboBox.qml` | `ComboBox` | flat background, content item, indicator, popup, and delegate |
| `FlatButton.qml` | `Button` | flat action button with `baseColor` / `labelColor` |
| `SearchBar.qml` | `FlatSurface` | inset `FlatTextField` exposing `text` / `placeholderText` and a `searchChanged` signal |
| `NotificationList.qml` | `ListView` | notification card delegate with the confirm/debug handlers |

## Steps / Flow

1. A panel imports `"../components"` (or relies on same-directory resolution)
   and instantiates the component.
2. The component supplies the shared styling; the use site sets only data,
   layout hints, and handlers.
3. `SearchBar` and `NotificationList` are thin wrappers: the use site may still
   set `model`, `footer`, and `onAtYEndChanged` on the list instance.

## Function Reference

| Component | Public surface |
|---|---|
| `AppShell` | `title`, `activeContent` |
| `MonoText` | inherits `Text`; sets family and point size |
| `FlatSurface` | inherits `Rectangle`; `color`, `border.color`, `border.width`, `radius` |
| `FlatTextField` | inherits `TextField`; `color`, `placeholderTextColor`, font, `background` |
| `FlatComboBox` | inherits `ComboBox`; `background`, `contentItem`, `indicator`, `popup`, `delegate` |
| `FlatButton` | `baseColor`, `labelColor`; inherits `Button` |
| `SearchBar` | `text`, `placeholderText`, `searchChanged(string)` |
| `NotificationList` | inherits `ListView`; shared `NotificationCard` delegate |
