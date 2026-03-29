# UMultiLineEditableText

Editable text box widget

**Parent:** `UTextLayoutWidget`
**Module:** UMG
**Header:** `MultiLineEditableText.h`
**Specifiers:** `meta=( DisplayName="Editable Text (Multi-Line`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Text` | `FText` | ReadWrite | The text content for this editable text box widget |
| `HintText` | `FText` | ReadWrite | Hint text that appears when there is no text in the text box |
| `WidgetStyle` | `FTextBlockStyle` | ReadWrite | The style |
| `bIsReadOnly` | `bool` | ReadWrite | Sets the Text as Readonly to prevent it from being modified interactively by the |
| `SelectAllTextWhenFocused` | `bool` | ReadWrite | Whether to select all text when the user clicks to give focus on the widget |
| `RevertTextOnEscape` | `bool` | ReadWrite | Whether to allow the user to back out of changes when they press the escape key |
| `ClearKeyboardFocusOnCommit` | `bool` | ReadWrite | Whether to clear keyboard focus when pressing enter to commit changes |
