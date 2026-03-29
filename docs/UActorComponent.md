# UActorComponent

ActorComponent is the base class for components that define reusable behavior that can be added to different types of Actors. ActorComponents that have a transform are known as SceneComponents and those that can be rendered are PrimitiveComponents. @see [ActorComponent](https://docs.unrealengine.com/latest/INT/Programming/UnrealArchitecture/Actors/Components/index.html#actorcomponents) @see USceneComponent @see UPrimitiveComponent

**Parent:** `UObject`
**Module:** Components
**Header:** `ActorComponent.h`
**Specifiers:** `DefaultToInstanced, BlueprintType, abstract, meta=(ShortTooltip="An ActorComponent is a reusable component that can be added to any actor."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ComponentTags` | `TArray<FName>` | ReadWrite | Array of tags that can be used for grouping and categorizing. Can also be access |
| `1` | `uint8 bReplicateUsingRegisteredSubObjectList :` | ReadOnly | When true the replication system will only replicate the registered subobjects l |
| `bReplicates:1` | `uint8` | ReadOnly | Is this component currently replicating? Should the network code consider it for |
| `bAutoActivate:1` | `uint8` | ReadOnly | Whether the component is activated at creation or must be explicitly activated. |
| `bIsEditorOnly:1` | `uint8` | ReadOnly | If true, the component will be excluded from non-editor builds |

## Functions

### `IsBeingDestroyed`
Returns whether the component is in the process of being destroyed.
```cpp
bool IsBeingDestroyed()
```

### `IsActive`
Returns whether the component is active or not @return - The active state of the component.
```cpp
bool IsActive()
```

