# UBackgroundBlur

A background blur is a container widget that can contain one child widget, providing an opportunity to surround it with adjustable padding and apply a post-process Gaussian blur to all content beneath the widget. Single Child Blur Effect

**Parent:** `UContentWidget`
**Module:** UMG
**Header:** `BackgroundBlur.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Padding` | `FMargin` | ReadWrite | The padding area between the slot and the content it contains. |
| `HorizontalAlignment` | `TEnumAsByte<EHorizontalAlignment>` | ReadWrite | The alignment of the content horizontally. |
| `VerticalAlignment` | `TEnumAsByte<EVerticalAlignment>` | ReadWrite | The alignment of the content vertically. |
| `bApplyAlphaToBlur` | `bool` | ReadWrite | True to modulate the strength of the blur based on the widget alpha. |
| `BlurStrength` | `float` | ReadWrite | How blurry the background is.  Larger numbers mean more blurry but will result i |
| `BlurRadius` | `int32` | ReadWrite | This is the number of pixels which will be weighted in each direction from any g |
| `CornerRadius` | `FVector4` | ReadWrite | This is the number of pixels which will be weighted in each direction from any g |
| `LowQualityFallbackBrush` | `FSlateBrush` | ReadWrite | An image to draw instead of applying a blur when low quality override mode is en |
