# UEditableText

Editable text box widget

**Parent:** `UWidget`
**Module:** UMG
**Header:** `EditableText.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Text` | `FText` | ReadWrite | The text content for this editable text box widget |
| `HintText` | `FText` | ReadWrite | Hint text that appears when there is no text in the text box |
| `WidgetStyle` | `FEditableTextStyle` | ReadWrite | The style |
| `IsReadOnly` | `bool` | ReadWrite | Sets whether this text box can actually be modified interactively by the user |
| `IsPassword` | `bool` | ReadWrite | Sets whether this text box is for storing a password |
| `MinimumDesiredWidth` | `float` | ReadWrite | The minimum desired Width for the text |
| `IsCaretMovedWhenGainFocus` | `bool` | ReadWrite | When set to true the caret is moved when gaining focus |
| `SelectAllTextWhenFocused` | `bool` | ReadWrite | Whether to select all text when the user clicks to give focus on the widget |
| `RevertTextOnEscape` | `bool` | ReadWrite | Whether to allow the user to back out of changes when they press the escape key |
| `ClearKeyboardFocusOnCommit` | `bool` | ReadWrite | Whether to clear keyboard focus when pressing enter to commit changes |
| `SelectAllTextOnCommit` | `bool` | ReadWrite | Whether to select all text when pressing enter to commit changes |
| `Justification` | `TEnumAsByte<ETextJustify::Type>` | ReadWrite | How the text should be aligned with the margin. |
| `OverflowPolicy` | `ETextOverflowPolicy` | ReadWrite | Sets what happens to text that is clipped and doesn't fit within the clip rect f |
| `ShapedTextOptions` | `FShapedTextOptions` | ReadOnly | Controls how the text within this widget should be shaped. |
