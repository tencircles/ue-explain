# USkeletalMesh

SkeletalMesh is geometry bound to a hierarchical skeleton of bones which can be animated for the purpose of deforming the mesh. Skeletal Meshes are built up of two parts; a set of polygons composed to make up the surface of the mesh, and a hierarchical skeleton which can be used to animate the polygons. The 3D models, rigging, and animations are created in an external modeling and animation application (3DSMax, Maya, Softimage, etc). @see https://docs.unrealengine.com/latest/INT/Engine/Content/Types/SkeletalMeshes

**Parent:** `USkinnedAsset`
**Module:** Engine
**Header:** `SkeletalMesh.h`
**Specifiers:** `hidecategories=Object, BlueprintType, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `PositiveBoundsExtension` | `FVector` | ReadOnly |  |
| `NegativeBoundsExtension` | `FVector` | ReadOnly |  |
| `PostProcessAnimBlueprint` | `TSubclassOf<UAnimInstance>` | ReadOnly |  |
| `DefaultMeshDeformer` | `TObjectPtr<UMeshDeformer>` | ReadOnly |  |
| `OverlayMaterial` | `TObjectPtr<class UMaterialInterface>` | ReadOnly |  |
| `OverlayMaterialMaxDrawDistance` | `float` | ReadOnly |  |

## Functions

### `SetMinLODForQualityLevels`
```cpp
void SetMinLODForQualityLevels(const TMap<EPerQualityLevels, int32>& QualityLevelMinimumLODs, int32 Default = -1)
```

### `GetMinLODForQualityLevels` (pure)
```cpp
void GetMinLODForQualityLevels(TMap<EPerQualityLevels, int32>& QualityLevelMinimumLODs, int32& Default)
```

### `GetHasVertexColors` (pure)
Return whether the mesh has vertex colors. USkinnedAsset interface.
```cpp
bool GetHasVertexColors()
```

### `GetDefaultMeshDeformer`
Get the default mesh deformer used by this mesh. A mesh deformer is used to deform the skeletal mesh at runtime
```cpp
UMeshDeformer* GetDefaultMeshDeformer()
```

### `SetOverlayMaterial`
Change the default overlay material used by this mesh
```cpp
void SetOverlayMaterial(class UMaterialInterface* NewOverlayMaterial)
```

### `GetOverlayMaterialMaxDrawDistance`
Get the default overlay material max draw distance used by this mesh
```cpp
float GetOverlayMaterialMaxDrawDistance()
```

### `SetOverlayMaterialMaxDrawDistance`
Change the default overlay material max draw distance used by this mesh
```cpp
void SetOverlayMaterialMaxDrawDistance(float InMaxDrawDistance)
```

