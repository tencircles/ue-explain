# AGameplayCueNotify_Actor

**Parent:** `AActor`
**Module:** GAS
**Header:** `GameplayCueNotify_Actor.h`
**Specifiers:** `Blueprintable, meta = (ShowWorldContextPin`

## Functions

### `K2_EndGameplayCue`
Ends the gameplay cue: either destroying it or recycling it. You must call this manually only if you do not use bAutoDestroyOnRemove/AutoDestroyDelay
```cpp
void K2_EndGameplayCue()
```

### `K2_HandleGameplayCue` (event)
Generic Event Graph event that will get called for every event type
```cpp
void K2_HandleGameplayCue(AActor* MyTarget, EGameplayCueEvent::Type EventType, const FGameplayCueParameters& Parameters)
```

