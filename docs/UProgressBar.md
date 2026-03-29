# UProgressBar

The progress bar widget is a simple bar that fills up that can be restyled to fit any number of uses. No Children

**Parent:** `UWidget`
**Module:** UMG
**Header:** `ProgressBar.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `WidgetStyle` | `FProgressBarStyle` | ReadWrite | The progress bar style |
| `Percent` | `float` | ReadWrite | Used to determine the fill position of the progress bar ranging 0..1 |
| `BarFillType` | `TEnumAsByte<EProgressBarFillType::Type>` | ReadWrite | Defines the direction in which the progress bar fills |
| `BarFillStyle` | `TEnumAsByte<EProgressBarFillStyle::Type>` | ReadWrite | Defines the visual style of the progress bar fill - scale or mask |
| `bIsMarquee` | `bool` | ReadWrite |  |
| `BorderPadding` | `FVector2D` | ReadWrite |  |
| `FillColorAndOpacity` | `FLinearColor` | ReadWrite | Fill Color and Opacity |
