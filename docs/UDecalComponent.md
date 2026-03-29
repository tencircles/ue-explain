# UDecalComponent

A material that is rendered onto the surface of a mesh. A kind of 'bumper sticker' for a model. @see https://docs.unrealengine.com/latest/INT/Engine/Actors/DecalActor @see UDecalActor

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `DecalComponent.h`
**Specifiers:** `Blueprintable, editinlinenew, hidecategories=(Collision, Object, Physics, SceneComponent, Activation, "Components|Activation", Mobility`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `DecalMaterial` | `TObjectPtr<class UMaterialInterface>` | ReadOnly | Decal material. |
| `SortOrder` | `int32` | ReadOnly | Controls the order in which decal elements are rendered.  Higher values draw lat |
| `FadeScreenSize` | `float` | ReadOnly |  |
| `FadeStartDelay` | `float` | ReadOnly | Time in seconds to wait before beginning to fade out the decal. Set fade duratio |
| `FadeDuration` | `float` | ReadOnly | Time in seconds for the decal to fade out. Set fade duration and start delay to  |
| `FadeInDuration` | `float` | ReadOnly |  |
| `FadeInStartDelay` | `float` | ReadOnly |  |
| `1` | `uint8 bDestroyOwnerAfterFade :` | ReadOnly | Automatically destroys the owning actor after fully fading out. |
| `DecalSize` | `FVector` | ReadOnly | Decal size in local space (does not include the component scale), technically re |
| `DecalColor` | `FLinearColor` | ReadOnly | Decal color, can be accessed using the material Decal Color node. |
