# qt.error_handler — toast notification hub

Source: `src/qt/error_handler.py`

## Purpose

The single hub every controller's `toast_requested` signal is routed through.
`ProcooQtUI` connects each controller to this object and exposes it to QML as
the `toasts` context property; the QML `ToastHost` renders the result.

## Deliverables

- `ErrorNotifier(QObject)` — emits `toast_requested(message, level)`.
- Constants `TOAST_ERROR = "error"`, `TOAST_WARNING = "warning"`,
  `TOAST_INFO = "info"`.

## Steps / Flow

### ToastHost consumption (QML)

1. `ui.py` connects every controller's `toast_requested` signal to
   `self.notifier.toast_requested`, and exposes the notifier as the `toasts`
   context property (`context.setContextProperty("toasts", self.notifier)`).
2. `AppShell.qml` instantiates `ToastHost { notifier: toasts }`.
3. `ToastHost.qml` holds `property var notifier` and a `Connections` block whose
   `onToast_requested(message, level)` appends
   `{ "message": message, "level": level }` to its local `ListModel`.
4. A `Repeater`/`Rectangle` delegate colours the toast by `level`: `error` →
   `errorSnackbar` / `accentRed`, `info` → `surfaceBg` / `accentGreen`, anything
   else (`warning`) → `warningSnackbar` / `accentAmber`.
5. A 5-second `Timer` removes the toast from the model.

## Function Reference

### Signal and constants

| Name | Type / Value | Meaning |
|---|---|---|
| `ErrorNotifier.toast_requested` | `Signal(str, str)` | `(message, level)` |
| `TOAST_ERROR` | `"error"` | red toast |
| `TOAST_WARNING` | `"warning"` | amber toast |
| `TOAST_INFO` | `"info"` | neutral/green toast (used by controllers, e.g. editor save) |

## See also

- [qt-models](qt-models.md) — `ChatTabModel` rows expose the same status
  vocabulary the toast levels mirror.
