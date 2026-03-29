# UColorInputDeviceProperty

Set the color of an Input Device to a static color. This will NOT reset the device color when the property is done evaluating. You can think of this as a "One Shot" effect, where you set the device property color. NOTE: This property has platform specific implementations and may behave differently per platform. See the docs for more details on each platform.

**Parent:** `UInputDeviceProperty`
**Module:** GameFramework
**Header:** `InputDeviceProperties.h`
**Specifiers:** `Blueprintable, BlueprintType, meta = (DisplayName = "Device Color (Static`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ColorData` | `FDeviceColorData` | ReadWrite | Default color data that will be used by default. Device Specific overrides will  |
| `DeviceOverrideData` | `TMap<FName, FDeviceColorData>` | ReadWrite | A map of device specific color data. If no overrides are specified, the Default  |
| `bEnable` | `bool` | ReadWrite | True if the light should be enabled at all |
| `bResetAfterCompletion` | `bool` | ReadWrite | If true, the light color will be reset to "off" after the curve values are finis |
| `DeviceColorCurve` | `TObjectPtr<UCurveLinearColor>` | ReadWrite | The color the device light should be |
