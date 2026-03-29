# UBorder

A border is a container widget that can contain one child widget, providing an opportunity to surround it with a background image and adjustable padding. Single Child Image

**Parent:** `UContentWidget`
**Module:** UMG
**Header:** `Border.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `HorizontalAlignment` | `TEnumAsByte<EHorizontalAlignment>` | ReadWrite | The alignment of the content horizontally. |
| `VerticalAlignment` | `TEnumAsByte<EVerticalAlignment>` | ReadWrite | The alignment of the content vertically. |
| `bShowEffectWhenDisabled:1` | `uint8` | ReadWrite | Whether or not to show the disabled effect when this border is disabled |
| `ContentColorAndOpacity` | `FLinearColor` | ReadWrite | Color and opacity multiplier of content in the border |
| `Padding` | `FMargin` | ReadWrite | The padding area between the slot and the content it contains. |
| `Background` | `FSlateBrush` | ReadOnly | Brush to drag as the background |
| `BrushColor` | `FLinearColor` | ReadWrite | Color and opacity of the actual border image |
| `DesiredSizeScale` | `FVector2D` | ReadWrite | Scales the computed desired size of this border and its contents. Useful for mak |
