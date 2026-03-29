# USlider

A simple widget that shows a sliding bar with a handle that allows you to control the value in a user define range (between 0..1 by default). No Children

**Parent:** `UWidget`
**Module:** UMG
**Header:** `Slider.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Value` | `float` | ReadWrite | The volume value to display. |
| `MinValue` | `float` | ReadWrite | The minimum value the slider can be set to. |
| `MaxValue` | `float` | ReadWrite | The maximum value the slider can be set to. |
| `WidgetStyle` | `FSliderStyle` | ReadWrite | The progress bar style |
| `Orientation` | `TEnumAsByte<EOrientation>` | ReadWrite | The slider's orientation. |
| `SliderBarColor` | `FLinearColor` | ReadWrite | The color to draw the slider bar in. |
| `SliderHandleColor` | `FLinearColor` | ReadWrite | The color to draw the slider handle in. |
| `IndentHandle` | `bool` | ReadWrite | Whether the slidable area should be indented to fit the handle. |
| `Locked` | `bool` | ReadWrite | Whether the handle is interactive or fixed. |
| `MouseUsesStep` | `bool` | ReadOnly | Sets new value if mouse position is greater/less than half the step size. |
| `RequiresControllerLock` | `bool` | ReadOnly | Sets whether we have to lock input to change the slider value. |
| `StepSize` | `float` | ReadWrite | The amount to adjust the value by, when using a controller or keyboard |
| `IsFocusable` | `bool` | ReadOnly | Should the slider be focusable? |
