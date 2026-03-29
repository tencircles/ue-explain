# UInputTrigger

**Parent:** `UObject`
**Module:** EnhancedInput
**Header:** `InputTriggers.h`
**Specifiers:** `Abstract, Blueprintable, EditInlineNew, CollapseCategories, Config = Input, defaultconfig, configdonotcheckdefaults`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ActuationThreshold` | `float` | ReadWrite | Point at which this trigger fires |
| `bShouldAlwaysTick` | `bool` | ReadOnly | This WILL affect performance and should only be used in specific custom triggers |
| `tick.` | `FInputActionValue LastValue;	// TODO: Potential issues with this being of bool type on first` | ReadOnly | Value passed to UpdateState on the previous tick. This will be updated automatic |

## Functions

### `IsActuated`
Is the value passed in sufficiently large to be of interest to the trigger. This is a helper function that implements the most obvious (>=) interpretation of the actuation threshold.
```cpp
bool IsActuated(const FInputActionValue& ForValue)
```

### `GetTriggerType`
```cpp
ETriggerType GetTriggerType()
```

### `UpdateState`
```cpp
ETriggerState UpdateState(const UEnhancedPlayerInput* PlayerInput, FInputActionValue ModifiedValue, float DeltaTime)
```

