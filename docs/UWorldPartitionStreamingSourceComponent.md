# UWorldPartitionStreamingSourceComponent

**Parent:** `UActorComponent`
**Module:** Components
**Header:** `WorldPartitionStreamingSourceComponent.h`
**Specifiers:** `Meta = (BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TargetBehavior` | `EStreamingSourceTargetBehavior` | ReadWrite | When TargetGrids or TargetHLODLayers are specified, this indicates the behavior. |
| `TargetGrids` | `TArray<FName>` | ReadWrite | Optional target grids affected by streaming source. |
| `Shapes` | `TArray<FStreamingSourceShape>` | ReadWrite | Optional aggregated shape list used to build a custom shape for the streaming so |
| `Priority` | `EStreamingSourcePriority` | ReadWrite |  |

## Functions

### `EnableStreamingSource`
Enable the component
```cpp
void EnableStreamingSource()
```

### `DisableStreamingSource`
Disable the component
```cpp
void DisableStreamingSource()
```

### `IsStreamingSourceEnabled` (pure)
Returns true if the component is active.
```cpp
bool IsStreamingSourceEnabled()
```

