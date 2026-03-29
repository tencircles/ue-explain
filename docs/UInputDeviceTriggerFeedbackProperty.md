# UInputDeviceTriggerFeedbackProperty

Sets simple trigger feedback NOTE: This property has platform specific implementations and may behave differently per platform. See the docs for more details on each platform.

**Parent:** `UInputDeviceTriggerEffect`
**Module:** GameFramework
**Header:** `InputDeviceProperties.h`
**Specifiers:** `Blueprintable, meta = (DisplayName = "Trigger Feedback"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TriggerData` | `FDeviceTriggerFeedbackData` | ReadWrite | What position on the trigger that the feedback should be applied to over time (1 |
| `DeviceOverrideData` | `TMap<FName, FDeviceTriggerFeedbackData>` | ReadWrite | A map of device specific color data. If no overrides are specified, the Default  |
| `StartPosition` | `int32` | ReadWrite | The position that the trigger should start providing resistance |
| `StartStrengh` | `int32` | ReadWrite | How strong the resistance is |
| `EndPosition` | `int32` | ReadWrite |  |
| `EndStrengh` | `int32` | ReadWrite |  |
