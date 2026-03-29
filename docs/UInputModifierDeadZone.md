# UInputModifierDeadZone

Dead Zone Input values within the range LowerThreshold -> UpperThreshold will be remapped from 0 -> 1. Values outside this range will be clamped.

**Parent:** `UInputModifier`
**Module:** EnhancedInput
**Header:** `InputModifiers.h`
**Specifiers:** `NotBlueprintable, MinimalAPI, meta = (DisplayName = "Dead Zone"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `LowerThreshold` | `float` | ReadWrite | Threshold below which input is ignored This value should always be lower then th |
| `UpperThreshold` | `float` | ReadWrite | Threshold above which input is clamped to 1 |
| `Type` | `EDeadZoneType` | ReadWrite |  |
