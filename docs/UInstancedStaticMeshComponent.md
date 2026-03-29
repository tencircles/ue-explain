# UInstancedStaticMeshComponent

A component that efficiently renders multiple instances of the same StaticMesh.

**Parent:** `UStaticMeshComponent`
**Module:** Components
**Header:** `InstancedStaticMeshComponent.h`
**Specifiers:** `ClassGroup = Rendering, meta = (BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `InstancingRandomSeed` | `int32` | ReadWrite |  |
| `InstanceLODDistanceScale` | `float` | ReadOnly | Scale applied to change the computation of LOD distances when using the StaticMe |
| `InstanceStartCullDistance` | `int32` | ReadOnly | Distance from camera at which each instance begins to fade out. |
| `InstanceEndCullDistance` | `int32` | ReadOnly | Distance from camera at which each instance completely fades out. |
| `1` | `uint8 bUseGpuLodSelection :` | ReadOnly | If true, this component will use GPU LOD selection. |

## Functions

### `AddInstanceWorldSpace`
```cpp
int32 AddInstanceWorldSpace(const FTransform& WorldTransform)
```

### `GetLODDistanceScale`
Gets the current LOD scale.
```cpp
float GetLODDistanceScale()
```

### `GetCullDistances`
Gets the fading start and culling end distances for this component.
```cpp
void GetCullDistances(int32& OutStartCullDistance, int32& OutEndCullDistance)
```

