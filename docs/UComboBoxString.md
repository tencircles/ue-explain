# UComboBoxString

The combobox allows you to display a list of options to the user in a dropdown menu for them to select one.

**Parent:** `UWidget`
**Module:** UMG
**Header:** `ComboBoxString.h`
**Specifiers:** `meta=( DisplayName="ComboBox (String`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `WidgetStyle` | `FComboBoxStyle` | ReadWrite | The style. |
| `ItemStyle` | `FTableRowStyle` | ReadWrite | The item row style. |
| `ScrollBarStyle` | `FScrollBarStyle` | ReadOnly | The scroll bar style. |
| `ContentPadding` | `FMargin` | ReadWrite |  |
| `MaxListHeight` | `float` | ReadWrite | The max height of the combobox list that opens |
| `HasDownArrow` | `bool` | ReadWrite | When false, the down arrow is not generated and it is up to the API consumer to  |
| `EnableGamepadNavigationMode` | `bool` | ReadWrite | When false, directional keys will change the selection. When true, ComboBox must |
| `Font` | `FSlateFontInfo` | ReadOnly | The default font to use in the combobox, only applies if you're not implementing |
| `ForegroundColor` | `FSlateColor` | ReadOnly | The foreground color to pass through the hierarchy. |
| `bIsFocusable` | `bool` | ReadOnly |  |
