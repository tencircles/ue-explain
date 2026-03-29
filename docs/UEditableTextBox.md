# UEditableTextBox

Allows the user to type in custom text.  Only permits a single line of text to be entered. No Children Text Entry

**Parent:** `UWidget`
**Module:** UMG
**Header:** `EditableTextBox.h`
**Specifiers:** `meta=(DisplayName="Text Box"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Text` | `FText` | ReadWrite | The text content for this editable text box widget |
| `WidgetStyle` | `FEditableTextBoxStyle` | ReadWrite | The style |
| `HintText` | `FText` | ReadWrite | Hint text that appears when there is no text in the text box |
| `IsReadOnly` | `bool` | ReadWrite | Sets the Text Box as Readonly to prevent it from being modified interactively by |
| `IsPassword` | `bool` | ReadWrite | Sets whether this text box is for storing a password |
| `MinimumDesiredWidth` | `float` | ReadWrite | The minimum desired size for the text |
| `IsCaretMovedWhenGainFocus` | `bool` | ReadWrite | Workaround as we lose focus when the auto completion closes. |
| `SelectAllTextWhenFocused` | `bool` | ReadWrite | Whether to select all text when the user clicks to give focus on the widget |
| `RevertTextOnEscape` | `bool` | ReadWrite | Whether to allow the user to back out of changes when they press the escape key |
| `ClearKeyboardFocusOnCommit` | `bool` | ReadWrite | Whether to clear keyboard focus when pressing enter to commit changes |
| `SelectAllTextOnCommit` | `bool` | ReadWrite | Whether to select all text when pressing enter to commit changes |
| `Justification` | `TEnumAsByte<ETextJustify::Type>` | ReadWrite | How the text should be aligned with the margin. |
| `OverflowPolicy` | `ETextOverflowPolicy` | ReadWrite | Sets what happens to text that is clipped and doesn't fit within the clip rect f |
| `ShapedTextOptions` | `FShapedTextOptions` | ReadOnly | Controls how the text within this widget should be shaped. |
