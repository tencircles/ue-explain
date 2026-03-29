# UInputKeySelector

A widget for selecting a single key or a single key with a modifier.

**Parent:** `UWidget`
**Module:** UMG
**Header:** `InputKeySelector.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `WidgetStyle` | `FButtonStyle` | ReadWrite | The button style used at runtime |
| `TextStyle` | `FTextBlockStyle` | ReadWrite | The button style used at runtime |
| `SelectedKey` | `FInputChord` | ReadWrite | The currently selected key chord. |
| `Margin` | `FMargin` | ReadWrite | The amount of blank space around the text used to display the currently selected |
| `KeySelectionText` | `FText` | ReadWrite | Sets the text which is displayed while selecting keys. |
| `NoKeySpecifiedText` | `FText` | ReadWrite | Sets the text to display when no key text is available or not selecting a key. |
| `bAllowModifierKeys` | `bool` | ReadWrite | When true modifier keys such as control and alt are allowed in the input chord r |
| `bAllowGamepadKeys` | `bool` | ReadWrite | When true gamepad keys are allowed in the input chord representing the selected  |
| `EscapeKeys` | `TArray<FKey>` | ReadOnly | When true gamepad keys are allowed in the input chord representing the selected  |
