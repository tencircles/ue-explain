# ULevelStreaming

Abstract base class of container object encapsulating data required for streaming and providing interface for when a level should be streamed in and out of memory.

**Parent:** `UObject`
**Module:** Engine
**Header:** `LevelStreaming.h`
**Specifiers:** `abstract, editinlinenew, BlueprintType, Within=World, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `WorldAsset` | `TSoftObjectPtr<UWorld>` | ReadOnly | The reference to the world containing the level to load |
| `LevelTransform` | `FTransform` | ReadWrite | Transform applied to actors after loading. |
| `bShouldBlockOnLoad:1` | `uint8` | ReadWrite | Whether we want to force a blocking load |
| `bShouldBlockOnUnload:1` | `uint8` | ReadWrite | Whether we want to force a blocking unload |
| `bDisableDistanceStreaming:1` | `uint8` | ReadWrite | Whether this level streaming object should be ignored by world composition dista |

## Functions

### `GetIsRequestingUnloadAndRemoval` (pure)
Returns if the streaming level has requested to be unloaded and removed.
```cpp
bool GetIsRequestingUnloadAndRemoval()
```

### `GetLoadedLevel`
Gets a pointer to the LoadedLevel value
```cpp
ULevel* GetLoadedLevel()
```

### `IsLevelLoaded`
Returns whether streaming level is loaded
```cpp
bool IsLevelLoaded()
```

