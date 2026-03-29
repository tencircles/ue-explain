# UGameplayCueFunctionLibrary

UGameplayCueFunctionLibrary 	Helpful utility function for working with gameplay cues.

**Parent:** `UBlueprintFunctionLibrary`
**Module:** GAS
**Header:** `GameplayCueFunctionLibrary.h`

## Functions

### `MakeGameplayCueParametersFromHitResult` (pure)
Builds gameplay cue parameters using data from a hit result.
```cpp
FGameplayCueParameters MakeGameplayCueParametersFromHitResult(const FHitResult& HitResult)
```

### `ExecuteGameplayCueOnActor`
Invoke a one time "instant" execute event for a gameplay cue on the target actor. * If the actor has an ability system, the event will fire on authority only and will be replicated. * If the actor does not have an ability system, the event will only be fired locally.
```cpp
void ExecuteGameplayCueOnActor(AActor* Target, const FGameplayTag GameplayCueTag, const FGameplayCueParameters& Parameters)
```

### `AddGameplayCueOnActor`
Invoke the added event for a gameplay cue on the target actor. This should be paired with a RemoveGameplayCueOnActor call. * If the actor has an ability system, the event will fire on authority only and will be replicated. * If the actor does not have an ability system, the event will only be fired locally.
```cpp
void AddGameplayCueOnActor(AActor* Target, const FGameplayTag GameplayCueTag, const FGameplayCueParameters& Parameters)
```

### `RemoveGameplayCueOnActor`
Invoke the removed event for a gameplay cue on the target actor. This should be paired with an AddGameplayCueOnActor call. * If the actor has an ability system, the event will fire on authority only and will be replicated. * If the actor does not have an ability system, the event will only be fired locally.
```cpp
void RemoveGameplayCueOnActor(AActor* Target, const FGameplayTag GameplayCueTag, const FGameplayCueParameters& Parameters)
```

