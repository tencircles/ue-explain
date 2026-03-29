# USkinnedMeshComponent

Skinned mesh component that supports bone skinned mesh rendering. This class does not support animation. @see USkeletalMeshComponent

**Parent:** `UMeshComponent`
**Module:** Components
**Header:** `SkinnedMeshComponent.h`
**Specifiers:** `hidecategories=Object, config=Engine, editinlinenew, abstract, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `LeaderPoseComponent` | `TWeakObjectPtr<USkinnedMeshComponent>` | ReadOnly | If set, this SkeletalMeshComponent will not use its SpaceBase for bone transform |
| `SkinCacheUsage` | `TArray<ESkinCacheUsage>` | ReadOnly | How this Component's LOD uses the skin cache feature. Auto will defer to the ass |
| `bSetMeshDeformer` | `bool` | ReadOnly | If true, MeshDeformer will be used. If false, use the default mesh deformer on t |
| `MeshDeformer` | `TObjectPtr<UMeshDeformer>` | ReadOnly | The mesh deformer to use. If no mesh deformer is set from here or the SkeletalMe |
| `bAlwaysUseMeshDeformer` | `bool` | ReadOnly | If true, and if no mesh deformer is set from here or the SkeletalMesh, fall back |
| `MeshDeformerInstanceSettings` | `TObjectPtr<UMeshDeformerInstanceSettings>` | ReadOnly | Object containing instance settings for the bound MeshDeformer. |
| `MeshDeformerInstance_DEPRECATED` | `TObjectPtr<UMeshDeformerInstance>` | ReadOnly |  |
| `PhysicsAssetOverride` | `TObjectPtr<class UPhysicsAsset>` | ReadOnly | PhysicsAsset is set in SkeletalMesh by default, but you can override with this v |
| `ForcedLodModel` | `int32` | ReadOnly |  |
| `MinLodModel` | `int32` | ReadOnly | This is the min LOD that this component will use.  (e.g. if set to 2 then only 2 |
| `StreamingDistanceMultiplier` | `float` | ReadWrite | Allows adjusting the desired streaming distance of streaming textures that uses  |
| `VisibilityBasedAnimTickOption` | `EVisibilityBasedAnimTickOption` | ReadWrite | This is tick animation frequency option based on this component rendered or not  |
| `bOverrideMinLod:1` | `uint8` | ReadOnly | Whether we should use the min lod specified in MinLodModel for this component in |
| `1` | `uint8 bUseBoundsFromLeaderPoseComponent :` | ReadWrite | When true, we will just using the bounds from our LeaderPoseComponent.  This is  |
| `1` | `uint8 bIncludeComponentLocationIntoBounds :` | ReadOnly | If true, the Location of this Component will be included into its bounds calcula |
| `bDisableMorphTarget:1` | `uint8` | ReadWrite | Disable Morphtarget for this component. |
| `bPerBoneMotionBlur:1` | `uint8` | ReadOnly | If true, use per-bone motion blur on this skeletal mesh (requires additional ren |
| `bComponentUseFixedSkelBounds:1` | `uint8` | ReadWrite | When true, skip using the physics asset etc. and always use the fixed bounds def |
| `bConsiderAllBodiesForBounds:1` | `uint8` | ReadWrite | If true, when updating bounds from a PhysicsAsset, consider _all_ BodySetups, no |
| `1` | `uint8 bSyncAttachParentLOD :` | ReadWrite | If true, this component uses its parents LOD when attached if available ForcedLO |
| `bCastCapsuleDirectShadow:1` | `uint8` | ReadOnly | Whether to use the capsule representation (when present) from a skeletal mesh's  |
| `bCastCapsuleIndirectShadow:1` | `uint8` | ReadOnly | Whether to use the capsule representation (when present) from a skeletal mesh's  |
| `bUseScreenRenderStateForUpdate:1` | `uint8` | ReadWrite | If set, use the screen render flag instead of the default render flag when proce |
| `bEnableUpdateRateOptimizations:1` | `uint8` | ReadWrite | Update Rate if TRUE, Owner will determine how often animation will be updated an |
| `bDisplayDebugUpdateRateOptimizations:1` | `uint8` | ReadWrite | Enable on screen debugging of update rate optimization. Red = Skipping 0 frames, |
| `bRenderStatic:1` | `uint8` | ReadOnly | If true, render as static in reference pose. |
| `1` | `uint8 bIgnoreLeaderPoseComponentLOD :` | ReadOnly | Flag that when set will ensure UpdateLODStatus will not take the LeaderPoseCompo |
| `CapsuleIndirectShadowMinVisibility` | `float` | ReadOnly | Controls how dark the capsule indirect shadow can be. |

## Functions

### `GetMeshDeformerInstance` (pure)
```cpp
UMeshDeformerInstance* GetMeshDeformerInstance()
```

### `GetBoneTransform`
Get world-space bone transform. @param InBoneName Name of the the bone to get the transform @return Bone transform in world space if bone is found. Otherwise it will return component's transform in world space.
```cpp
FTransform GetBoneTransform(FName InBoneName, ERelativeTransformSpace TransformSpace = RTS_World)
```

### `GetPredictedLODLevel` (pure)
Get predicted LOD level. This value is usually calculated in UpdateLODStatus, but can be modified by skeletal mesh streaming.
```cpp
int32 GetPredictedLODLevel()
```

