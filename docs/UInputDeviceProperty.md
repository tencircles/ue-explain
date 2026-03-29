# UInputDeviceProperty

Base class that represents a single Input Device Property. An Input Device Property represents a feature that can be set on an input device. Things like what color a light is, advanced rumble patterns, or trigger haptics. This top level object can then be evaluated at a specific time to create a lower level FInputDeviceProperty, which the IInputInterface implementation can interpret however it desires. The behavior of device properties can vary depending on the current platform. Some platforms may not support certain device properties. An older gamepad may not have any advanced trigger haptics for example.

**Parent:** `UObject`
**Module:** GameFramework
**Header:** `InputDeviceProperties.h`
**Specifiers:** `Abstract, Blueprintable, BlueprintType, EditInlineNew, CollapseCategories, meta = (ShowWorldContextPin`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `PropertyDuration` | `float` | ReadWrite | The duration that this device property should last. Override this if your proper |
| `bEnable` | `bool` | ReadWrite | True if the light should be enabled at all |
| `bResetAfterCompletion` | `bool` | ReadWrite | If true, the light color will be reset to "off" after this property has been eva |
| `LightColor` | `FColor` | ReadWrite | The color to set the light on |
