# UPrimitiveComponent

PrimitiveComponents are SceneComponents that contain or generate some sort of geometry, generally to be rendered or used as collision data. There are several subclasses for the various types of geometry, but the most common by far are the ShapeComponents (Capsule, Sphere, Box), StaticMeshComponent, and SkeletalMeshComponent. ShapeComponents generate geometry that is used for collision detection but are not rendered, while StaticMeshComponents and SkeletalMeshComponents contain pre-built geometry that is rendered, but can also be used for collision detection.

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `PrimitiveComponent.h`
**Specifiers:** `abstract, HideCategories=(Mobility, VirtualTexture`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `MinDrawDistance` | `float` | ReadOnly | The minimum distance at which the primitive should be rendered, measured in worl |
| `LDMaxDrawDistance` | `float` | ReadOnly | Max draw distance exposed to LDs. The real max draw distance is the min (disrega |
| `CachedMaxDrawDistance` | `float` | ReadOnly | The distance to cull this primitive at. A CachedMaxDrawDistance of 0 indicates t |
| `IndirectLightingCacheQuality` | `TEnumAsByte<EIndirectLightingCacheQuality>` | ReadOnly | Quality of indirect lighting for Movable primitives.  This has a large effect on |
| `LightmapType` | `ELightmapType` | ReadOnly |  |
| `HLODBatchingPolicy` | `EHLODBatchingPolicy` | ReadWrite | Determines how the geometry of a component will be incorporated in proxy (simpli |
| `ShadowCacheInvalidationBehavior` | `EShadowCacheInvalidationBehavior` | ReadOnly | Control shadow invalidation behavior, in particular with respect to Virtual Shad |
| `1` | `uint8 bEnableAutoLODGeneration :` | ReadWrite | Whether to include this component in HLODs or not. |
| `1` | `uint8 bNeverDistanceCull :` | ReadOnly | When enabled this object will not be culled by distance. This is ignored if a ch |
| `bAlwaysCreatePhysicsState:1` | `uint8` | ReadOnly | Indicates if we'd like to create physics state all the time (for collision and s |
| `bMultiBodyOverlap:1` | `uint8` | ReadWrite | If true, this component will generate individual overlaps for each overlapping p |
| `bTraceComplexOnMove:1` | `uint8` | ReadWrite | If true, component sweeps with this component should trace against complex colli |
| `bReturnMaterialOnMove:1` | `uint8` | ReadWrite | If true, component sweeps will return the material in their hit result. @see Mov |
| `bAllowCullDistanceVolume:1` | `uint8` | ReadOnly | Whether to accept cull distance volumes to modify cached cull distance. |
| `bVisibleInReflectionCaptures:1` | `uint8` | ReadOnly | If true, this component will be visible in reflection captures. |
| `:1` | `uint8 bVisibleInRealTimeSkyCaptures` | ReadOnly | If true, this component will be visible in real-time sky light reflection captur |
| `1` | `uint8 bVisibleInRayTracing :` | ReadOnly | If true, this component will be visible in ray tracing effects. Turning this off |
| `bRenderInMainPass:1` | `uint8` | ReadOnly | If true, this component will be rendered in the main pass (z prepass, basepass,  |
| `bRenderInDepthPass:1` | `uint8` | ReadOnly | If true, this component will be rendered in the depth pass even if it's not rend |
| `bReceivesDecals:1` | `uint8` | ReadOnly | Whether the primitive receives decals. |
| `1` | `uint8 bHoldout :` | ReadOnly | If this is True, this primitive will render black with an alpha of 0, but all se |
| `bOwnerNoSee:1` | `uint8` | ReadOnly | If this is True, this component won't be visible when the view actor is the comp |
| `bOnlyOwnerSee:1` | `uint8` | ReadOnly | If this is True, this component will only be visible when the view actor is the  |
| `bTreatAsBackgroundForOcclusion:1` | `uint8` | ReadOnly | Treat this primitive as part of the background for occlusion purposes. This can  |
| `bUseAsOccluder:1` | `uint8` | ReadOnly | Whether to render the primitive in the depth only pass. This should generally be |
| `bForceMipStreaming:1` | `uint8` | ReadOnly | If true, forces mips for textures used by this component to be resident when thi |
| `CastShadow:1` | `uint8` | ReadOnly | Controls whether the primitive component should cast a shadow or not. |
| `bEmissiveLightSource:1` | `uint8` | ReadOnly | Whether the primitive will be used as an emissive light source. |
| `bAffectDynamicIndirectLighting:1` | `uint8` | ReadOnly | Controls whether the primitive should influence indirect lighting. |
| `bAffectIndirectLightingWhileHidden:1` | `uint8` | ReadOnly | Controls whether the primitive should affect indirect lighting when hidden. This |
| ... | | | +35 more |

## Functions

### `ClearMoveIgnoreComponents`
Clear the list of components we ignore when moving.
```cpp
void ClearMoveIgnoreComponents()
```

### `GetIgnoreBoundsForEditorFocus`
Whether or not the bounds of this component should be considered when focusing the editor camera to an actor with this component in it. Useful for debug components which need a bounds for rendering but don't contribute to the visible part of the mesh in a meaningful way
```cpp
bool GetIgnoreBoundsForEditorFocus()
```

### `SetIgnoreBoundsForEditorFocus`
Set if we should ignore bounds when focusing the editor camera.
```cpp
void SetIgnoreBoundsForEditorFocus(bool bIgnore)
```

### `GetMaterial` (pure)
Returns the material to show in the editor details panel as being used. Skips Nanite Override materials.
```cpp
return GetMaterial(ElementIndex)
```

### `GetStaticWhenNotMoveable`
```cpp
bool GetStaticWhenNotMoveable()
```

### `AddAngularImpulseInDegrees`
Add an angular impulse to a single rigid body. Good for one time instant burst. 	@param	AngularImpulse	Magnitude and direction of impulse to apply. Direction is axis of rotation. 	@param	BoneName	If a SkeletalMeshComponent, name of body to apply angular impulse to. 'None' indicates root body. 	@param	bVelChange	If true, the Strength is taken as a change in angular velocity instead of an impulse (ie. mass will have no effect).
```cpp
void AddAngularImpulseInDegrees(FVector Impulse, FName BoneName = NAME_None, bool bVelChange = false)
```

### `AddTorqueInDegrees`
Add a torque to a single rigid body. 	@param Torque		Torque to apply. Direction is axis of rotation and magnitude is strength of torque. 	@param BoneName		If a SkeletalMeshComponent, name of body to apply torque to. 'None' indicates root body. 	@param bAccelChange If true, Torque is taken as a change in angular acceleration instead of a physical torque (i.e. mass will have no effect).
```cpp
void AddTorqueInDegrees(FVector Torque, FName BoneName = NAME_None, bool bAccelChange = false)
```

### `SetPhysicsAngularVelocityInDegrees`
Set the angular velocity of a single body. 	This should be used cautiously - it may be better to use AddTorque or AddImpulse. 	@param NewAngVel		New angular velocity to apply to body, in degrees per second. 	@param bAddToCurrent	If true, NewAngVel is added to the existing angular velocity of the body. 	@param BoneName			If a SkeletalMeshComponent, name of body to modify angular velocity of. 'None' indicates root body.
```cpp
void SetPhysicsAngularVelocityInDegrees(FVector NewAngVel, bool bAddToCurrent = false, FName BoneName = NAME_None)
```

### `SetPhysicsMaxAngularVelocityInDegrees`
Set the maximum angular velocity of a single body. 	@param NewMaxAngVel		New maximum angular velocity to apply to body, in degrees per second. 	@param bAddToCurrent	If true, NewMaxAngVel is added to the existing maximum angular velocity of the body. 	@param BoneName			If a SkeletalMeshComponent, name of body to modify maximum angular velocity of. 'None' indicates root body.
```cpp
void SetPhysicsMaxAngularVelocityInDegrees(float NewMaxAngVel, bool bAddToCurrent = false, FName BoneName = NAME_None)
```

### `GetPhysicsAngularVelocityInDegrees`
Get the angular velocity of a single body, in degrees per second. 	@param BoneName			If a SkeletalMeshComponent, name of body to get velocity of. 'None' indicates root body.
```cpp
FVector GetPhysicsAngularVelocityInDegrees(FName BoneName = NAME_None)
```

### `SetAllPhysicsAngularVelocityInDegrees`
Set the angular velocity of all bodies in this component. 	@param NewAngVel		New angular velocity to apply to physics, in degrees per second. 	@param bAddToCurrent	If true, NewAngVel is added to the existing angular velocity of all bodies.
```cpp
void SetAllPhysicsAngularVelocityInDegrees(const FVector& NewAngVel, bool bAddToCurrent = false)
```

