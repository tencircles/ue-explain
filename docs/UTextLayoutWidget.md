# UTextLayoutWidget

Base class for all widgets that use a text layout. Contains the common options that should be exposed for the underlying Slate widget.

**Parent:** `UWidget`
**Module:** UMG
**Header:** `TextWidgetTypes.h`
**Specifiers:** `Abstract, BlueprintType, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ShapedTextOptions` | `FShapedTextOptions` | ReadWrite | Controls how the text within this widget should be shaped. |
| `Justification` | `TEnumAsByte<ETextJustify::Type>` | ReadWrite | How the text should be aligned with the margin. |
| `WrappingPolicy` | `ETextWrappingPolicy` | ReadWrite | The wrapping policy to use. |
| `AutoWrapText:1` | `uint8` | ReadWrite | True if we're wrapping text automatically based on the computed horizontal space |
| `ApplyLineHeightToBottomLine` | `bool` | ReadWrite | Whether to leave extra space below the last line due to line height. |
| `WrapTextAt` | `float` | ReadWrite | Whether text wraps onto a new line when it's length exceeds this width; if this  |
| `Margin` | `FMargin` | ReadWrite | The amount of blank space left around the edges of text area. |
| `LineHeightPercentage` | `float` | ReadWrite | The amount to scale each lines height by. |
