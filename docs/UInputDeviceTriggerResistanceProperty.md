# UInputDeviceTriggerResistanceProperty

Provides linear resistance to a trigger while it is being pressed between a start and end value NOTE: This property has platform specific implementations and may behave differently per platform. See the docs for more details on each platform.

**Parent:** `UInputDeviceTriggerEffect`
**Module:** GameFramework
**Header:** `InputDeviceProperties.h`
**Specifiers:** `Blueprintable, meta = (DisplayName = "Trigger Resistance"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TriggerData` | `FDeviceTriggerTriggerResistanceData` | ReadWrite |  |
| `DeviceOverrideData` | `TMap<FName, FDeviceTriggerTriggerResistanceData>` | ReadWrite | A map of device specific color data. If no overrides are specified, the Default  |
| `TriggerPositionCurve` | `TObjectPtr<UCurveFloat>` | ReadWrite | What position on the trigger that the feedback should be applied to over time (1 |
| `VibrationFrequencyCurve` | `TObjectPtr<UCurveFloat>` | ReadWrite | The frequency of the vibration |
| `VibrationAmplitudeCurve` | `TObjectPtr<UCurveFloat>` | ReadWrite | The amplitude of the vibration |
