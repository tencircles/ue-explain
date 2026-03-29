# UMeshComponent

MeshComponent is an abstract base for any component that is an instance of a renderable collection of triangles. @see UStaticMeshComponent @see USkeletalMeshComponent

**Parent:** `UPrimitiveComponent`
**Module:** Components
**Header:** `MeshComponent.h`
**Specifiers:** `abstract, ShowCategories = (VirtualTexture`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `OverlayMaterial` | `TObjectPtr<class UMaterialInterface>` | ReadOnly | Translucent material to blend on top of this mesh. Mesh will be rendered twice - |
| `OverlayMaterialMaxDrawDistance` | `float` | ReadOnly | The max draw distance for overlay material. A distance of 0 indicates that overl |
| `1` | `uint8 bEnableMaterialParameterCaching :` | ReadOnly |  |

## Functions

### `GetOverlayMaterialMaxDrawDistance`
Get the overlay material used by this instance
```cpp
float GetOverlayMaterialMaxDrawDistance()
```

