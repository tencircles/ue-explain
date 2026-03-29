# AGameplayCueNotify_Looping

AGameplayCueNotify_Looping 	This is an instanced gameplay cue notify for continuous looping effects. 	The game is responsible for defining the start/stop by adding/removing the gameplay cue.

**Parent:** `AGameplayCueNotify_Actor`
**Module:** GAS
**Header:** `GameplayCueNotify_Looping.h`
**Specifiers:** `Blueprintable, notplaceable, Category = "GameplayCueNotify", Meta = (ShowWorldContextPin, DisplayName = "GCN Looping", ShortTooltip = "A GameplayCueNotify that has a duration that is driven by the game."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `DefaultSpawnCondition` | `FGameplayCueNotify_SpawnCondition` | ReadOnly | Default condition to check before spawning anything.  Applies for all spawns unl |
| `DefaultPlacementInfo` | `FGameplayCueNotify_PlacementInfo` | ReadOnly | Default placement rules.  Applies for all spawns unless overridden. |
| `ApplicationEffects` | `FGameplayCueNotify_BurstEffects` | ReadOnly | List of effects to spawn on application.  These should not be looping effects! |
| `ApplicationSpawnResults` | `FGameplayCueNotify_SpawnResult` | ReadOnly | Results of spawned application effects. |
| `LoopingEffects` | `FGameplayCueNotify_LoopingEffects` | ReadOnly | List of effects to spawn on loop start. |
| `LoopingSpawnResults` | `FGameplayCueNotify_SpawnResult` | ReadOnly | Results of spawned looping effects. |
| `RecurringEffects` | `FGameplayCueNotify_BurstEffects` | ReadOnly | List of effects to spawn for a recurring gameplay effect (e.g. each time a DOT t |
| `RecurringSpawnResults` | `FGameplayCueNotify_SpawnResult` | ReadOnly | Results of spawned recurring effects. |
| `RemovalEffects` | `FGameplayCueNotify_BurstEffects` | ReadOnly | List of effects to spawn on removal.  These should not be looping effects! |
| `RemovalSpawnResults` | `FGameplayCueNotify_SpawnResult` | ReadOnly | Results of spawned removal effects. |

## Functions

### `OnApplication` (event)
```cpp
void OnApplication(AActor* Target, const FGameplayCueParameters& Parameters, const FGameplayCueNotify_SpawnResult& SpawnResults)
```

### `OnLoopingStart` (event)
```cpp
void OnLoopingStart(AActor* Target, const FGameplayCueParameters& Parameters, const FGameplayCueNotify_SpawnResult& SpawnResults)
```

### `OnRecurring` (event)
```cpp
void OnRecurring(AActor* Target, const FGameplayCueParameters& Parameters, const FGameplayCueNotify_SpawnResult& SpawnResults)
```

### `OnRemoval` (event)
```cpp
void OnRemoval(AActor* Target, const FGameplayCueParameters& Parameters, const FGameplayCueNotify_SpawnResult& SpawnResults)
```

