# UInputTriggerPulse

**Parent:** none
**Module:** EnhancedInput
**Header:** `InputTriggers.h`
**Specifiers:** `NotBlueprintable, MinimalAPI, meta = (DisplayName = "Pulse"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bTriggerOnStart` | `bool` | ReadWrite | Whether to trigger when the input first exceeds the actuation threshold or wait  |
| `Interval` | `float` | ReadWrite | How long between each trigger fire while input is held, in seconds? |
| `TriggerLimit` | `int32` | ReadWrite | How many times can the trigger fire while input is held? (0 = no limit) |
