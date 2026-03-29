# ULODSyncComponent

Implement an Actor component for LOD Sync of different components This is a component that allows multiple different components to sync together of their LOD This allows to find the highest LOD of all the parts, and sync to that LOD

**Parent:** `UActorComponent`
**Module:** Components
**Header:** `LODSyncComponent.h`
**Specifiers:** `Blueprintable, ClassGroup = Component, BlueprintType, meta = (BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `NumLODs` | `int32` | ReadWrite | if -1, it's default and it will calculate the max number of LODs from all sub co |
| `ForcedLOD` | `int32` | ReadWrite | if -1, it's automatically switching |
| `MinLOD` | `int32` | ReadWrite | Minimum LOD to use when syncing components |
| `ComponentsToSync` | `TArray<FComponentSync>` | ReadWrite | Array of components whose LOD may drive or be driven by this component. Componen |
| `CustomLODMapping` | `TMap<FName, FLODMappingData>` | ReadWrite | by default, the mapping will be one to one but if you want custom, add here. |
