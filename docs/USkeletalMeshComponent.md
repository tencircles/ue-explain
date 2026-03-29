# USkeletalMeshComponent

SkeletalMeshComponent is used to create an instance of an animated SkeletalMesh asset. @see https://docs.unrealengine.com/latest/INT/Engine/Content/Types/SkeletalMeshes @see USkeletalMesh

**Parent:** `USkinnedMeshComponent`
**Module:** Components
**Header:** `SkeletalMeshComponent.h`
**Specifiers:** `Blueprintable, ClassGroup=(Rendering, Common`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `AnimBlueprintGeneratedClass` | `TObjectPtr<class UAnimBlueprintGeneratedClass>` | ReadOnly |  |
| `AnimClass` | `class TSubclassOf<UAnimInstance>` | ReadOnly |  |
| `AnimationData` | `struct FSingleAnimationPlayData` | ReadWrite |  |
| `GlobalAnimRateScale` | `float` | ReadWrite | Used to scale speed of all animations on this skeletal mesh. |
| `KinematicBonesUpdateType` | `TEnumAsByte<EKinematicBonesUpdateToPhysics::Type>` | ReadWrite | If we are running physics, should we update non-simulated bones based on the ani |
| `PhysicsTransformUpdateMode` | `TEnumAsByte<EPhysicsTransformUpdateMode::Type>` | ReadWrite | Whether physics simulation updates component transform. |
| `ClothTeleportMode` | `EClothingTeleportMode` | ReadOnly | whether we need to teleport cloth. |
| `AnimationMode` | `TEnumAsByte<EAnimationMode::Type>` | ReadOnly | Whether to use Animation Blueprint or play Single Animation Asset. |
| `bEnablePhysicsOnDedicatedServer:1` | `uint8` | ReadWrite | If true, simulate physics for this component on a dedicated server. This should  |
| `bUpdateMeshWhenKinematic:1` | `uint8` | ReadWrite | If true, then the physics bodies will be used to drive the skeletal mesh even wh |
| `bUpdateJointsFromAnimation:1` | `uint8` | ReadWrite | If we should pass joint position to joints each frame, so that they can be used  |
| `bAllowClothActors:1` | `uint8` | ReadWrite | Toggles creation of cloth simulation. Distinct from the simulation toggle below  |
| `bDisableClothSimulation:1` | `uint8` | ReadWrite | Disable cloth simulation and play original animation without simulation |
| `bCollideWithEnvironment:1` | `uint8` | ReadWrite | can't collide with part of environment if total collision volumes exceed 16 caps |
| `bCollideWithAttachedChildren:1` | `uint8` | ReadWrite | can't collide with part of attached children if total collision volumes exceed 1 |
| `1` | `uint8 bForceCollisionUpdate :` | ReadWrite | Forces the cloth simulation to constantly update its external collisions, at the |
| `ClothVelocityScale` | `float` | ReadWrite | Scale applied to the component induced velocity of all cloth particles prior to  |
| `bResetAfterTeleport:1` | `uint8` | ReadWrite | reset the clothing after moving the clothing position (called teleport) |
| `1` | `uint8 bDeferKinematicBoneUpdate :` | ReadOnly | Whether animation and world transform updates are deferred. If this is on, the k |
| `bNoSkeletonUpdate:1` | `uint8` | ReadWrite | Skips Ticking and Bone Refresh. |
| `bPauseAnims:1` | `uint8` | ReadWrite | pauses this component's animations (doesn't tick them, but still refreshes bones |
| `1` | `uint8 bEnableAnimation :` | ReadOnly | Whether the built-in animation of this component should run when the component t |
| `bEnablePerPolyCollision:1` | `uint8` | ReadOnly | Uses skinned data for collision data. |
| `1` | `uint8 bPropagateCurvesToFollowers :` | ReadWrite | If true, propagates calls to ApplyAnimationCurvesToComponent for follower compon |
| `bSkipKinematicUpdateWhenInterpolating:1` | `uint8` | ReadWrite | Whether to skip UpdateKinematicBonesToAnim() when interpolating. Kinematic bones |
| `bSkipBoundsUpdateWhenInterpolating:1` | `uint8` | ReadWrite | Whether to skip bounds update when interpolating. Bounds are updated to the targ |
| `ClothBlendWeight` | `float` | ReadWrite | weight to blend between simulated results and key-framed positions if weight is  |
| `bWaitForParallelClothTask` | `bool` | ReadWrite | Whether we should stall the Cloth tick task until the cloth simulation is comple |
| `ClothMaxDistanceScale` | `float` | ReadWrite |  |
| `ClothGeometryScale` | `float` | ReadWrite | This scale is applied to all cloth geometry (e.g., cloth meshes and collisions)  |
| ... | | | +1 more |

## Functions

### `SetSkeletalMeshAsset`
Set the SkeletalMesh rendered for this mesh.
```cpp
void SetSkeletalMeshAsset(USkeletalMesh* NewMesh)
```

### `GetAllowClothActors`
```cpp
bool GetAllowClothActors()
```

### `GetAllowRigidBodyAnimNode`
```cpp
bool GetAllowRigidBodyAnimNode()
```

### `GetDisableAnimCurves`
```cpp
bool GetDisableAnimCurves()
```

### `GetAllowedAnimCurveEvaluate`
```cpp
bool GetAllowedAnimCurveEvaluate()
```

