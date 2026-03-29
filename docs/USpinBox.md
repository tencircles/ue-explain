# USpinBox

A numerical entry box that allows for direct entry of the number or allows the user to click and slide the number.

**Parent:** `UWidget`
**Module:** UMG
**Header:** `SpinBox.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Value` | `float` | ReadWrite | Value stored in this spin box |
| `WidgetStyle` | `FSpinBoxStyle` | ReadWrite | The Style |
| `MinFractionalDigits` | `int32` | ReadWrite | The minimum required fractional digits - default 1 |
| `MaxFractionalDigits` | `int32` | ReadWrite | The maximum required fractional digits - default 6 |
| `bAlwaysUsesDeltaSnap` | `bool` | ReadWrite | Whether this spin box should use the delta snapping logic for typed values - def |
| `bEnableSlider` | `bool` | ReadWrite | Whether this spin box should have slider feature enabled |
| `Delta` | `float` | ReadWrite | The amount by which to change the spin box value as the slider moves. |
| `SliderExponent` | `float` | ReadWrite | The exponent by which to increase the delta as the mouse moves. 1 is constant (n |
| `Font` | `FSlateFontInfo` | ReadWrite | Font color and opacity (overrides style) |
| `Justification` | `TEnumAsByte<ETextJustify::Type>` | ReadWrite | The justification the value text should appear as. |
| `MinDesiredWidth` | `float` | ReadWrite | The minimum width of the spin box |
| `ClearKeyboardFocusOnCommit` | `bool` | ReadWrite | Whether to remove the keyboard focus from the spin box when the value is committ |
| `SelectAllTextOnCommit` | `bool` | ReadWrite | Whether to select the text in the spin box when the value is committed |
| `ForegroundColor` | `FSlateColor` | ReadWrite |  |
| `MinValue` | `float` | ReadWrite | The minimum allowable value that can be manually entered into the spin box |
| `MaxValue` | `float` | ReadWrite | The maximum allowable value that can be manually entered into the spin box |
| `MinSliderValue` | `float` | ReadWrite | The minimum allowable value that can be specified using the slider |
| `MaxSliderValue` | `float` | ReadWrite | The maximum allowable value that can be specified using the slider |
