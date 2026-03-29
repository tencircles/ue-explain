# AActor

Actor is the base class for an Object that can be placed or spawned in a level. Actors may contain a collection of ActorComponents, which can be used to control how actors move, how they are rendered, etc. The other main function of an Actor is the replication of properties and function calls across the network during play. Actor initialization has multiple steps, here's the order of important virtual functions that get called: - UObject::PostLoad: For actors statically placed in a level, the normal UObject PostLoad gets called both in the editor and during gameplay. This is not called for newly spawned actors. - UActorComponent::OnComponentCreated: When an actor is spawned in the editor or during gameplay, this gets called for any native components. For blueprint-created components, this gets called during construction for that component. This is not called for components loaded from a level. - AActor::PreRegisterAllComponents: For statically placed actors and spawned actors that have native root components, this gets called now. For blueprint actors without a native root component, these registration functions get called later during construction. - UActorComponent::RegisterComponent: All components are registered in editor and at runtime, this creates their physical/visual representation. These calls may be distributed over multiple frames, but are always after PreRegisterAllComponents. This may also get called later on after an UnregisterComponent call removes it from the world. - AActor::PostRegisterAllComponents: Called for all actors both in the editor and in gameplay, this is the last function that is called in all cases. - AActor::PostActorCreated: When an actor is created in the editor or during gameplay, this gets called right before construction. This is not called for components loaded from a level. - AActor::UserConstructionScript: Called for blueprints that implement a construction script. - AActor::OnConstruction: Called at the end of ExecuteConstruction, which calls the blueprint construction script. This is called after all blueprint-created components are fully created and registered. This is only called during gameplay for spawned actors, and may get rerun in the editor when changing blueprints. - AActor::PreInitializeComponents: Called before InitializeComponent is called on the actor's components. This is only called during gameplay and in certain editor preview windows. - UActorComponent::Activate: This will be called only if the component has bAutoActivate set. It will also got called later on if a component is manually activated. - UActorComponent::InitializeComponent: This will be called only if the component has bWantsInitializeComponentSet. This only happens once per gameplay session. - AActor::PostInitializeComponents: Called after the actor's components have been initialized, only during gameplay and some editor previews. - AActor::BeginPlay: Called when the level starts ticking, only during actual gameplay. This normally happens right after PostInitializeComponents but can be delayed for networked or child actors. @see https://docs.unrealengine.com/Programming/UnrealArchitecture/Actors @see https://docs.unrealengine.com/Programming/UnrealArchitecture/Actors/ActorLifecycle @see UActorComponent

**Parent:** `UObject`
**Module:** GameFramework
**Header:** `Actor.h`
**Specifiers:** `BlueprintType, Blueprintable, config=Engine, meta=(ShortTooltip="An Actor is an object that can be placed or spawned in the world."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bOnlyRelevantToOwner:1` | `uint8` | ReadOnly | If true, this actor is only relevant to its owner. If this flag is changed durin |
| `bAlwaysRelevant:1` | `uint8` | ReadWrite | Always relevant for network (overrides bOnlyRelevantToOwner). |
| `bHidden:1` | `uint8` | ReadOnly | Allows us to only see this Actor in the Editor, and not in the actual game. @see |
| `bNetUseOwnerRelevancy:1` | `uint8` | ReadWrite | If actor has valid Owner, call Owner's IsNetRelevantFor and GetNetPriority |
| `bCanBeDamaged:1` | `uint8` | ReadWrite | Whether this actor can take damage. Must be true for damage events (e.g. Receive |
| `bFindCameraComponentWhenViewTarget:1` | `uint8` | ReadWrite | If true, this actor should search for an owned camera component to view through  |
| `bGenerateOverlapEventsDuringLevelStreaming:1` | `uint8` | ReadWrite | If true, this actor will generate overlap Begin/End events when spawned as part  |
| `bEnableAutoLODGeneration:1` | `uint8` | ReadWrite | Whether this actor should be considered or not during HLOD generation. |
| `bReplicates:1` | `uint8` | ReadOnly | If true, this actor will replicate to remote machines @see SetReplicates() |
| `1` | `uint8 bReplicateUsingRegisteredSubObjectList :` | ReadOnly | When true the replication system will only replicate the registered subobjects a |
| `InitialLifeSpan` | `float` | ReadOnly | How long this Actor lives before dying, 0=forever. Note this is the INITIAL valu |
| `CustomTimeDilation` | `float` | ReadWrite | Allow each actor to run at a different time speed. The DeltaTime for a frame is  |
| `NetDormancy` | `TEnumAsByte<enum ENetDormancy>` | ReadOnly | Dormancy setting for actor to take itself off of the replication list without be |
| `SpawnCollisionHandlingMethod` | `ESpawnActorCollisionHandlingMethod` | ReadWrite | Controls how to handle spawning this actor in a situation where it's colliding w |
| `NetCullDistanceSquared` | `float` | ReadWrite |  |
| `NetUpdateFrequency` | `float` | ReadWrite |  |
| `MinNetUpdateFrequency` | `float` | ReadWrite |  |
| `NetPriority` | `float` | ReadWrite | Priority for this actor when checking for replication in a low bandwidth or satu |
| `Instigator` | `TObjectPtr<class APawn>` | ReadWrite | Pawn responsible for damage and other gameplay events caused by this actor. |
| `PivotOffset` | `FVector` | ReadOnly | Local space pivot offset for the actor, only used in the editor |
| `SpriteScale` | `float` | ReadWrite | The scale to apply to any billboard components in editor builds (happens in any  |
| `Tags` | `TArray<FName>` | ReadWrite | Array of tags that can be used for grouping and categorizing. |

## Functions

### `GetLocalRole`
Returns how much control the local machine has over this actor.
```cpp
ENetRole GetLocalRole()
```

### `ActorToWorld`
Get the actor-to-world transform. @return The transform that transforms from actor space to world space.
```cpp
return ActorToWorld()
```

### `IsActorBeingDestroyed`
Returns true if this actor is currently being destroyed, some gameplay events may be unsafe
```cpp
bool IsActorBeingDestroyed()
```

### `IsHiddenEdAtStartup`
Returns true if the actor is hidden upon editor startup/by default, false if it is not
```cpp
bool IsHiddenEdAtStartup()
```

