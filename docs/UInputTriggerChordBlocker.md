# UInputTriggerChordBlocker

**Parent:** none
**Module:** EnhancedInput
**Header:** `InputTriggers.h`
**Specifiers:** `NotBlueprintable, MinimalAPI, HideDropdown`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ComboStepAction` | `TObjectPtr<const UInputAction>` | ReadWrite | The action that must be completed (according to Combo Step Completion States) to |
| `ComboStepCompletionStates` | `uint8` | ReadWrite | Trigger events that will complete this step - what events from this action shoul |
| `TimeToPressKey` | `float` | ReadWrite | Time to press the key before combo is cancelled - starts once the previous step  |
| `CancelAction` | `TObjectPtr<const UInputAction>` | ReadWrite | The action that must be completed (according to Cancellation States) to cancel t |
| `CancellationStates` | `uint8` | ReadWrite | Trigger events for this action that will cancel the combo - what events from thi |
