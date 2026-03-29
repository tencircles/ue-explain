# UStaticMeshComponent

StaticMeshComponent is used to create an instance of a UStaticMesh. A static mesh is a piece of geometry that consists of a static set of polygons. @see https://docs.unrealengine.com/latest/INT/Engine/Content/Types/StaticMeshes @see UStaticMesh

**Parent:** `UMeshComponent`
**Module:** Components
**Header:** `StaticMeshComponent.h`
**Specifiers:** `Blueprintable, ClassGroup=(Rendering, Common`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ForcedLodModel` | `int32` | ReadOnly | If 0, auto-select LOD level. if >0, force to (ForcedLodModel-1). |
| `MinLOD` | `int32` | ReadOnly | Specifies the smallest LOD that will be used for this component. This is ignored |
| `WireframeColorOverride` | `FColor` | ReadOnly | Wireframe color to use if bOverrideWireframeColor is true |
| `StaticMesh` | `TObjectPtr<class UStaticMesh>` | ReadOnly | The static mesh that this component uses to render |
| `WorldPositionOffsetDisableDistance` | `int32` | ReadOnly | Distance at which to disable World Position Offset for an entire instance (0 = N |
| `1` | `uint8 bForceNaniteForMasked :` | ReadWrite | Forces this component to always use Nanite for masked materials, even if FNanite |
| `1` | `uint8 bDisallowNanite :` | ReadWrite | Forces this component to use fallback mesh for rendering if Nanite is enabled on |
| `1` | `uint8 bEvaluateWorldPositionOffset :` | ReadWrite | Whether to evaluate World Position Offset. |
| `1` | `uint8 bWorldPositionOffsetWritesVelocity :` | ReadWrite | Whether world position offset turns on velocity writes. If the WPO isn't static  |
| `1` | `uint8 bEvaluateWorldPositionOffsetInRayTracing :` | ReadWrite | Whether to evaluate World Position Offset for ray tracing. This is only used whe |
| `bOverrideWireframeColor:1` | `uint8` | ReadOnly | If true, WireframeColorOverride will be used. If false, color is determined base |
| `bOverrideMinLOD:1` | `uint8` | ReadOnly | Whether to override the MinLOD setting of the static mesh asset with the MinLOD  |
| `bIgnoreInstanceForTextureStreaming:1` | `uint8` | ReadWrite | Ignore this instance of this static mesh when calculating streaming information. |
| `bOverrideLightMapRes:1` | `uint8` | ReadOnly | Whether to override the lightmap resolution defined in the static mesh. |
| `bCastDistanceFieldIndirectShadow:1` | `uint8` | ReadOnly | Whether to use the mesh distance field representation (when present) for shadowi |
| `bOverrideDistanceFieldSelfShadowBias:1` | `uint8` | ReadOnly | Whether to override the DistanceFieldSelfShadowBias setting of the static mesh a |
| `1` | `uint8 bSortTriangles :` | ReadOnly | Enable dynamic sort mesh's triangles to remove ordering issue when rendered with |
| `1` | `uint8 bReverseCulling :` | ReadOnly | Controls whether the static mesh component's backface culling should be reversed |
| `1` | `uint8 bEnableVertexColorMeshPainting :` | ReadWrite | If false, vertex color mesh painting is disabled on this component. This may be  |
| `1` | `uint8 bEnableTextureColorMeshPainting :` | ReadWrite | If false, texture color mesh painting is disabled on this component. |
| `OverriddenLightMapRes` | `int32` | ReadOnly | Light map resolution to use on this component, used if bOverrideLightMapRes is t |
| `DistanceFieldIndirectShadowMinVisibility` | `float` | ReadOnly | Controls how dark the dynamic indirect shadow can be. |
| `DistanceFieldSelfShadowBias` | `float` | ReadOnly | Useful for reducing self shadowing from distance field methods when using world  |
| `StreamingDistanceMultiplier` | `float` | ReadWrite | Allows adjusting the desired streaming distance of streaming textures that uses  |
| `NanitePixelProgrammableDistance` | `float` | ReadOnly | Used to forcefully disable pixel programmable rasterization of Nanite when the m |

## Functions

### `GetInitialEvaluateWorldPositionOffset`
Get the initial value of bEvaluateWorldPositionOffset. This is the value when BeginPlay() was last called, or if UpdateInitialEvaluateWorldPositionOffset is called.
```cpp
bool GetInitialEvaluateWorldPositionOffset()
```

### `UpdateInitialEvaluateWorldPositionOffset`
This manually updates the initial value of bEvaluateWorldPositionOffset to be the current value. 	This is useful if the default value of bEvaluateWorldPositionOffset is changed after constructing 	the component.
```cpp
void UpdateInitialEvaluateWorldPositionOffset()
```

