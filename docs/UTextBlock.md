# UTextBlock

A simple static text widget. No Children Text

**Parent:** `UTextLayoutWidget`
**Module:** UMG
**Header:** `TextBlock.h`
**Specifiers:** `meta=(DisplayName="Text"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Text` | `FText` | ReadWrite | The text to display |
| `ColorAndOpacity` | `FSlateColor` | ReadWrite | The color of the text |
| `MinDesiredWidth` | `float` | ReadWrite | The minimum desired size for the text |
| `Font` | `FSlateFontInfo` | ReadWrite | The font to render the text with |
| `StrikeBrush` | `FSlateBrush` | ReadWrite | The brush to strike through text with |
| `ShadowOffset` | `FVector2D` | ReadWrite | The direction the shadow is cast |
| `ShadowColorAndOpacity` | `FLinearColor` | ReadWrite | The color of the shadow |
| `bWrapWithInvalidationPanel` | `bool` | ReadOnly | If true, it will automatically wrap this text widget with an invalidation panel |
| `TextTransformPolicy` | `ETextTransformPolicy` | ReadWrite | The text transformation policy to apply to this text block. |
| `TextOverflowPolicy` | `ETextOverflowPolicy` | ReadWrite | Sets what happens to text that is clipped and doesn't fit within the clip rect f |
| `bSimpleTextMode` | `bool` | ReadOnly | If this is enabled, text shaping, wrapping, justification are disabled in favor  |
