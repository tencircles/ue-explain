# UInputTriggerCombo

UInputTriggerCombo All actions in the combo array must be completed (based on combo completion event specified - triggered, completed, etc.) to trigger the action this trigger is on. Actions must also be completed in the order specified by the combo actions array (starting at index 0). Note: This will only trigger for one frame before resetting the combo trigger's progress

**Parent:** `UInputTrigger`
**Module:** EnhancedInput
**Header:** `InputTriggers.h`
**Specifiers:** `NotBlueprintable, meta = (DisplayName = "Combo (Beta`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `CurrentComboStepIndex` | `int32` | ReadOnly | Keeps track of what action we're currently at in the combo |
| `CurrentTimeBetweenComboSteps` | `float` | ReadOnly | Time elapsed between last combo InputAction trigger and current time |
| `ComboActions` | `TArray<FInputComboStepData>` | ReadWrite | List of input actions that need to be completed (according to Combo Step Complet |
| `InputCancelActions` | `TArray<FInputCancelAction>` | ReadWrite | Actions that will cancel the combo if they are completed (according to Cancellat |
