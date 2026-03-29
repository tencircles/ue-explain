# UChildActorComponent

A component that spawns an Actor when registered, and destroys it when unregistered.

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `ChildActorComponent.h`
**Specifiers:** `ClassGroup=Utility, hidecategories=(Object,LOD,Physics,Lighting,TextureStreaming,Activation,"Components|Activation",Collision`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ChildActorClass` | `TSubclassOf<AActor>` | ReadOnly | The class of Actor to spawn |
| `ChildActor` | `TObjectPtr<AActor>` | ReadOnly | The actor that we spawned and own |

## Functions

### `SetChildActorClass`
Sets the class to use for the child actor. If called on a template component (owned by a CDO), the properties of any existing child actor template will be copied as best possible to the template. If called on a component instance in a world (and the class is changing), the created ChildActor will use the class defaults as template. @param InClass The Actor subclass to spawn as a child actor
```cpp
void SetChildActorClass(TSubclassOf<AActor> InClass)
```

