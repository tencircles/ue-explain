# UInputModifierSmoothDelta

Normalized Smooth Delta Produces a smoothed normalized delta of the current(new) and last(old) input value. Boolean input values will be returned as is.

**Parent:** `UInputModifier`
**Module:** EnhancedInput
**Header:** `InputModifiers.h`
**Specifiers:** `NotBlueprintable, MinimalAPI, meta = (DisplayName = "Smooth Delta"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SmoothingMethod` | `ENormalizeInputSmoothingType` | ReadWrite |  |
| `Speed` | `float` | ReadWrite | Speed, or Alpha. If the speed given is 0, then jump to the target. |
| `EasingExponent` | `float` | ReadWrite | For ease functions, this controls the degree of the curve. This only affects the |
