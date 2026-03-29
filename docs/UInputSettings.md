# UInputSettings

Project wide settings for input handling @see https://docs.unrealengine.com/latest/INT/Gameplay/Input/index.html

**Parent:** none
**Module:** GameFramework
**Header:** `InputSettings.h`
**Specifiers:** `config=Input, defaultconfig, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `InputClassName` | `FName` | ReadOnly | The name of the Input Class that uses this hardware device. This should correspo |
| `HardwareDeviceIdentifier` | `FName` | ReadOnly | The name of this hardware device. This should correspond with a FInputDeviceScop |
| `PrimaryDeviceType` | `EHardwareDevicePrimaryType` | ReadOnly | The generic type that this hardware identifies as. This can be used to easily de |
| `SupportedFeaturesMask` | `int32` | ReadOnly | Flags that represent this hardware device's traits |
