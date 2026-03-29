# UInputDeviceAudioBasedVibrationProperty

Plays a sound to an input device's speaker. On platforms that support it, this sound will be played in the form of a vibration where the left and right audio channels represent the left and right side of the controller.

**Parent:** `UInputDeviceProperty`
**Module:** GameFramework
**Header:** `InputDeviceProperties.h`
**Specifiers:** `Blueprintable, meta = (DisplayName = "Audio Based Vibration (Experimental`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Data` | `FAudioBasedVibrationData` | ReadWrite |  |
| `DeviceOverrideData` | `TMap<FName, FAudioBasedVibrationData>` | ReadWrite | A map of device specific color data. If no overrides are specified, the Default  |
