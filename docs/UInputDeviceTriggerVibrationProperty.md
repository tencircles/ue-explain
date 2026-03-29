# UInputDeviceTriggerVibrationProperty

Sets trigger vibration NOTE: This property has platform specific implementations and may behave differently per platform. See the docs for more details on each platform.

**Parent:** `UInputDeviceTriggerEffect`
**Module:** GameFramework
**Header:** `InputDeviceProperties.h`
**Specifiers:** `Blueprintable, meta = (DisplayName = "Trigger Vibration"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TriggerData` | `FDeviceTriggerTriggerVibrationData` | ReadWrite |  |
| `DeviceOverrideData` | `TMap<FName, FDeviceTriggerTriggerVibrationData>` | ReadWrite | A map of device specific color data. If no overrides are specified, the Default  |
| `Sound` | `TObjectPtr<USoundBase>` | ReadWrite | The sound to play on the gamepad. Make sure the set the sound's submix sends to  |
