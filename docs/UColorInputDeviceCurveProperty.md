# UColorInputDeviceCurveProperty

A property that can be used to change the color of an input device's light over time with a curve NOTE: This property has platform specific implementations and may behave differently per platform. See the docs for more details on each platform.

**Parent:** `UInputDeviceProperty`
**Module:** GameFramework
**Header:** `InputDeviceProperties.h`
**Specifiers:** `Blueprintable, BlueprintType, meta = (DisplayName = "Device Color (Curve`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ColorData` | `FDeviceColorCurveData` | ReadWrite | Default color data that will be used by default. Device Specific overrides will  |
| `DeviceOverrideData` | `TMap<FName, FDeviceColorCurveData>` | ReadWrite | A map of device specific color data. If no overrides are specified, the Default  |
| `AffectedTriggers` | `EInputDeviceTriggerMask` | ReadWrite | Which trigger this property should effect |
| `bResetUponCompletion` | `bool` | ReadWrite | True if the triggers should be reset after the duration of this device property |
