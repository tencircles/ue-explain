# UGameplayCueNotify_Burst

UGameplayCueNotify_Burst 	This is a non-instanced gameplay cue notify for effects that are one-offs. 	Since it is not instanced, it cannot do latent actions such as delays and time lines.

**Parent:** `UGameplayCueNotify_Static`
**Module:** GAS
**Header:** `GameplayCueNotify_Burst.h`
**Specifiers:** `Blueprintable, Category = "GameplayCueNotify", Meta = (ShowWorldContextPin, DisplayName = "GCN Burst", ShortTooltip = "A one-off GameplayCueNotify that is never spawned into the world."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `DefaultSpawnCondition` | `FGameplayCueNotify_SpawnCondition` | ReadOnly | Default condition to check before spawning anything.  Applies for all spawns unl |
| `DefaultPlacementInfo` | `FGameplayCueNotify_PlacementInfo` | ReadOnly | Default placement rules.  Applies for all spawns unless overridden. |
| `BurstEffects` | `FGameplayCueNotify_BurstEffects` | ReadOnly | List of effects to spawn on burst. |

## Functions

### `OnBurst` (event)
```cpp
void OnBurst(AActor* Target, const FGameplayCueParameters& Parameters, const FGameplayCueNotify_SpawnResult& SpawnResults)
```

