# UCheckBox

The checkbox widget allows you to display a toggled state of 'unchecked', 'checked' and 'indeterminable.  You can use the checkbox for a classic checkbox, or as a toggle button, or as radio buttons. Single Child Toggle

**Parent:** `UContentWidget`
**Module:** UMG
**Header:** `CheckBox.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `CheckedState` | `ECheckBoxState` | ReadWrite | Whether the check box is currently in a checked state |
| `WidgetStyle` | `FCheckBoxStyle` | ReadWrite | The checkbox bar style |
| `HorizontalAlignment` | `TEnumAsByte<EHorizontalAlignment>` | ReadOnly | How the content of the toggle button should align within the given space |
| `ClickMethod` | `TEnumAsByte<EButtonClickMethod::Type>` | ReadWrite | The type of mouse action required by the user to trigger the buttons 'Click' |
| `TouchMethod` | `TEnumAsByte<EButtonTouchMethod::Type>` | ReadWrite | The type of touch action required by the user to trigger the buttons 'Click' |
| `PressMethod` | `TEnumAsByte<EButtonPressMethod::Type>` | ReadWrite | The type of keyboard/gamepad button press action required by the user to trigger |
| `IsFocusable` | `bool` | ReadOnly | Sometimes a button should only be mouse-clickable and never keyboard focusable. |
