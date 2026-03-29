# UInputTriggerChordAction

UInputTriggerChordAction Applies a chord action that must be triggering for this trigger's action to trigger

**Parent:** `UInputTrigger`
**Module:** EnhancedInput
**Header:** `InputTriggers.h`
**Specifiers:** `NotBlueprintable, meta = (DisplayName = "Chorded Action", NotInputConfigurable = "true"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ChordAction` | `TObjectPtr<const UInputAction>` | ReadWrite | The action that must be triggering for this trigger's action to trigger |
