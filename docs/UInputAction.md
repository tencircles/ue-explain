# UInputAction

An Input Action is a logical representation of something the user can do, such as "Jump" or "Crouch". These are what your gameplay code binds to in order to listen for input state changes. For most scenarios your gameplay code should be listening for the "Triggered" event on an input action. This will allow for the most scalable and customizable input configuration because you can add different triggers for each key mapping in the Input Mapping Context. They are the conceptual equivalent to "Action" and "Axis" mapping names from the Legacy Input System. Note: These are instanced per player (via FInputActionInstance)

**Parent:** `UDataAsset`
**Module:** EnhancedInput
**Header:** `InputAction.h`
**Specifiers:** `BlueprintType`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ActionDescription` | `FText` | ReadOnly | A localized descriptor of this input action |
| `bTriggerWhenPaused` | `bool` | ReadOnly | Should this action be able to trigger whilst the game is paused - Replaces bExec |
| `bConsumeInput` | `bool` | ReadWrite | Should this action swallow any inputs bound to it or allow them to pass through  |
| `bConsumesActionAndAxisMappings` | `bool` | ReadWrite | Should this Input Action consume any legacy Action and Axis key mappings? If tru |
| `bReserveAllMappings` | `bool` | ReadOnly | This action's mappings are not intended to be automatically overridden by higher |
| `TriggerEventsThatConsumeLegacyKeys` | `int32` | ReadWrite | A bitmask of trigger events that, when reached, will consume any FKeys mapped to |
| `ValueType` | `EInputActionValueType` | ReadOnly | The type that this action returns from a GetActionValue query or action event |
| `AccumulationBehavior` | `EInputActionAccumulationBehavior` | ReadOnly | This defines how the value of this input action will be calcuated in the case th |
| `Triggers` | `TArray<TObjectPtr<UInputTrigger>>` | ReadWrite | Trigger qualifiers. If any trigger qualifiers exist the action will not trigger  |
| `Modifiers` | `TArray<TObjectPtr<UInputModifier>>` | ReadWrite | Modifiers are applied to the final action value. These are applied sequentially  |
| `PlayerMappableKeySettings` | `TObjectPtr<UPlayerMappableKeySettings>` | ReadWrite | Holds setting information about this Action Input for setting screen and save pu |
| `SourceAction` | `TObjectPtr<const UInputAction>` | ReadOnly | The source action that this instance is created from |
| `TriggerEvent` | `ETriggerEvent` | ReadOnly | Trigger state |
| `LastTriggeredWorldTime` | `float` | ReadOnly | The last time that this evaluated to a Triggered State |
| `Triggers` | `TArray<TObjectPtr<UInputTrigger>>` | ReadOnly |  |
| `Modifiers` | `TArray<TObjectPtr<UInputModifier>>` | ReadOnly |  |
| `ElapsedProcessedTime` | `float` | ReadOnly | Total trigger processing/evaluation time (How long this action has been in event |
| `ElapsedTriggeredTime` | `float` | ReadOnly | Triggered time (How long this action has been in event Triggered only) |
