# USceneComponent

A SceneComponent has a transform and supports attachment, but has no rendering or collision capabilities. Useful as a 'dummy' component in the hierarchy to offset others. @see [Scene Components](https://docs.unrealengine.com/latest/INT/Programming/UnrealArchitecture/Actors/Components/index.html#scenecomponents)

**Parent:** `UActorComponent`
**Module:** Components
**Header:** `SceneComponent.h`
**Specifiers:** `ClassGroup=(Utility, Common`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `RelativeLocation` | `FVector` | ReadOnly | Location of the component relative to its parent |
| `RelativeRotation` | `FRotator` | ReadOnly | Rotation of the component relative to its parent |
| `RelativeScale3D` | `FVector` | ReadOnly | Non-uniform scaling of the component relative to its parent. 	Note that scaling  |
| `bAbsoluteLocation:1` | `uint8` | ReadWrite | If RelativeLocation should be considered relative to the world, rather than the  |
| `bAbsoluteRotation:1` | `uint8` | ReadWrite | If RelativeRotation should be considered relative to the world, rather than the  |
| `bAbsoluteScale:1` | `uint8` | ReadWrite | If RelativeScale3D should be considered relative to the world, rather than the p |
| `bVisible:1` | `uint8` | ReadOnly | Whether to completely draw the primitive; if false, the primitive is not drawn,  |
| `bHiddenInGame:1` | `uint8` | ReadOnly | Whether to hide the primitive in game, if the primitive is Visible. |
| `bUseAttachParentBound:1` | `uint8` | ReadWrite | If true, this component uses its parents bounds when attached. This can be a sig |
| `Mobility` | `TEnumAsByte<EComponentMobility::Type>` | ReadOnly | How often this component is allowed to move, used to make various optimizations. |
| `DetailMode` | `TEnumAsByte<enum EDetailMode>` | ReadOnly | If detail mode is >= system detail mode, primitive won't be rendered. |

## Functions

### `SetVisibility`
Set visibility of the component, if during game use this to turn on/off
```cpp
void SetVisibility(bool bNewVisibility, bool bPropagateToChildren=false)
```

### `ToggleVisibility`
Toggle visibility of the component
```cpp
void ToggleVisibility(bool bPropagateToChildren = false)
```

### `SetHiddenInGame`
Changes the value of bHiddenInGame, if false this will disable Visibility during gameplay
```cpp
void SetHiddenInGame(bool NewHidden, bool bPropagateToChildren=false)
```

