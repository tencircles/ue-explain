# UGameplayCueNotify_Static

**Parent:** `UObject`
**Module:** GAS
**Header:** `GameplayCueNotify_Static.h`
**Specifiers:** `Blueprintable, meta = (ShowWorldContextPin`

## Functions

### `K2_HandleGameplayCue` (event)
Generic Event Graph event that will get called for every event type
```cpp
void K2_HandleGameplayCue(AActor* MyTarget, EGameplayCueEvent::Type EventType, const FGameplayCueParameters& Parameters)
```

### `OnExecute` (pure)
Called when a GameplayCue is executed, this is used for instant effects or periodic ticks
```cpp
bool OnExecute(AActor* MyTarget, const FGameplayCueParameters& Parameters)
```

### `OnActive` (pure)
Called when a GameplayCue with duration is first activated, this will only be called if the client witnessed the activation
```cpp
bool OnActive(AActor* MyTarget, const FGameplayCueParameters& Parameters)
```

### `WhileActive` (pure)
Called when a GameplayCue with duration is first seen as active, even if it wasn't actually just applied (Join in progress, etc)
```cpp
bool WhileActive(AActor* MyTarget, const FGameplayCueParameters& Parameters)
```

### `OnRemove` (pure)
Called when a GameplayCue with duration is removed
```cpp
bool OnRemove(AActor* MyTarget, const FGameplayCueParameters& Parameters)
```

