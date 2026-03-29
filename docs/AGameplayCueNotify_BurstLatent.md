# AGameplayCueNotify_BurstLatent

AGameplayCueNotify_BurstLatent 	This is an instanced gameplay cue notify for effects that are one-offs. 	Since it is instanced, it can do latent things like time lines or delays.

**Parent:** `AGameplayCueNotify_Actor`
**Module:** GAS
**Header:** `GameplayCueNotify_BurstLatent.h`
**Specifiers:** `Blueprintable, notplaceable, Category = "GameplayCueNotify", Meta = (ShowWorldContextPin, DisplayName = "GCN Burst Latent", ShortTooltip = "A one-off GameplayCueNotify that can use latent actions such as timelines."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `DefaultSpawnCondition` | `FGameplayCueNotify_SpawnCondition` | ReadOnly | Default condition to check before spawning anything.  Applies for all spawns unl |
| `DefaultPlacementInfo` | `FGameplayCueNotify_PlacementInfo` | ReadOnly | Default placement rules.  Applies for all spawns unless overridden. |
| `BurstEffects` | `FGameplayCueNotify_BurstEffects` | ReadOnly | List of effects to spawn on burst. |
| `BurstSpawnResults` | `FGameplayCueNotify_SpawnResult` | ReadOnly | Results of spawned burst effects. |

## Functions

### `OnBurst` (event)
```cpp
void OnBurst(AActor* Target, const FGameplayCueParameters& Parameters, const FGameplayCueNotify_SpawnResult& SpawnResults)
```

