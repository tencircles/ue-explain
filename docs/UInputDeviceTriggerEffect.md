# UInputDeviceTriggerEffect

A property that effect the triggers on a gamepad

**Parent:** `UInputDeviceProperty`
**Module:** GameFramework
**Header:** `InputDeviceProperties.h`
**Specifiers:** `Abstract, meta = (DisplayName = "Base Trigger Effect"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `BaseTriggerData` | `FDeviceTriggerBaseData` | ReadWrite |  |
| `FeedbackPositionCurve` | `TObjectPtr<UCurveFloat>` | ReadWrite | What position on the trigger that the feedback should be applied to over time (1 |
| `FeedbackStrenghCurve` | `TObjectPtr<UCurveFloat>` | ReadWrite | How strong the feedback is over time (1-8) |
