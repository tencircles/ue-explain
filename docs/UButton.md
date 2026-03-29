# UButton

The button is a click-able primitive widget to enable basic interaction, you can place any other widget inside a button to make a more complex and interesting click-able element in your UI. Single Child Clickable

**Parent:** `UContentWidget`
**Module:** UMG
**Header:** `Button.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `WidgetStyle` | `FButtonStyle` | ReadWrite | The button style used at runtime |
| `ColorAndOpacity` | `FLinearColor` | ReadWrite | The color multiplier for the button content |
| `BackgroundColor` | `FLinearColor` | ReadWrite | The color multiplier for the button background |
| `ClickMethod` | `TEnumAsByte<EButtonClickMethod::Type>` | ReadWrite | The type of mouse action required by the user to trigger the buttons 'Click' |
| `TouchMethod` | `TEnumAsByte<EButtonTouchMethod::Type>` | ReadWrite | The type of touch action required by the user to trigger the buttons 'Click' |
| `PressMethod` | `TEnumAsByte<EButtonPressMethod::Type>` | ReadWrite | The type of keyboard/gamepad button press action required by the user to trigger |
| `IsFocusable` | `bool` | ReadOnly | Sometimes a button should only be mouse-clickable and never keyboard focusable. |
