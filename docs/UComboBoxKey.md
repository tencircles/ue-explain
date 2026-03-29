# UComboBoxKey

The combobox allows you to display a list of options to the user in a dropdown menu for them to select one. Use OnGenerateConentWidgetEvent to return a custom built widget.

**Parent:** `UWidget`
**Module:** UMG
**Header:** `ComboBoxKey.h`
**Specifiers:** `meta = (DisplayName = "ComboBox (Key`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `WidgetStyle` | `FComboBoxStyle` | ReadWrite | The combobox style. |
| `ItemStyle` | `FTableRowStyle` | ReadWrite | The item row style. |
| `ScrollBarStyle` | `FScrollBarStyle` | ReadOnly | The scroll bar style. |
| `ForegroundColor` | `FSlateColor` | ReadOnly | The foreground color to pass through the hierarchy. |
| `ContentPadding` | `FMargin` | ReadWrite |  |
| `MaxListHeight` | `float` | ReadWrite | The max height of the combobox list that opens |
| `bHasDownArrow` | `bool` | ReadWrite | When false, the down arrow is not generated and it is up to the API consumer to  |
| `bEnableGamepadNavigationMode` | `bool` | ReadWrite | When false, directional keys will change the selection. When true, ComboBox must |
| `bIsFocusable` | `bool` | ReadOnly | When true, allows the combo box to receive keyboard focus |
