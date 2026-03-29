# UMovementComponent

MovementComponent is an abstract component class that defines functionality for moving a PrimitiveComponent (our UpdatedComponent) each tick. Base functionality includes: - Restricting movement to a plane or axis. - Utility functions for special handling of collision results (SlideAlongSurface(), ComputeSlideVector(), TwoWallAdjust()). - Utility functions for moving when there may be initial penetration (SafeMoveUpdatedComponent(), ResolvePenetration()). - Automatically registering the component tick and finding a component to move on the owning Actor. Normally the root component of the owning actor is moved, however another component may be selected (see SetUpdatedComponent()). During swept (non-teleporting) movement only collision of UpdatedComponent is considered, attached components will teleport to the end location ignoring collision.

**Parent:** `UActorComponent`
**Module:** GameFramework
**Header:** `MovementComponent.h`
**Specifiers:** `ClassGroup=Movement, abstract, BlueprintType, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `UpdatedComponent` | `TObjectPtr<USceneComponent>` | ReadOnly | The component we move and update. If this is null at startup and bAutoRegisterUp |
| `UpdatedPrimitive` | `TObjectPtr<UPrimitiveComponent>` | ReadOnly | UpdatedComponent, cast as a UPrimitiveComponent. May be invalid if UpdatedCompon |
| `Velocity` | `FVector` | ReadWrite | Current velocity of updated component. |
| `PlaneConstraintNormal` | `FVector` | ReadOnly | The normal or axis of the plane that constrains movement, if bConstrainToPlane i |
| `PlaneConstraintOrigin` | `FVector` | ReadOnly | The origin of the plane that constrains movement, if plane constraint is enabled |
| `bUpdateOnlyIfRendered:1` | `uint8` | ReadWrite | If true, skips TickComponent() if UpdatedComponent was not recently rendered. |
| `bAutoUpdateTickRegistration:1` | `uint8` | ReadOnly | If true, whenever the updated component is changed, this component will enable o |
| `bTickBeforeOwner:1` | `uint8` | ReadOnly | If true, after registration we will add a tick dependency to tick before our own |
| `bAutoRegisterUpdatedComponent:1` | `uint8` | ReadOnly | If true, registers the owner's Root component as the UpdatedComponent if there i |
| `bConstrainToPlane:1` | `uint8` | ReadOnly | If true, movement will be constrained to a plane. @see PlaneConstraintNormal, Pl |
| `bSnapToPlaneAtStart:1` | `uint8` | ReadOnly | If true and plane constraints are enabled, then the updated component will be sn |
| `bAutoRegisterPhysicsVolumeUpdates:1` | `uint8` | ReadOnly | If true, then applies the value of bComponentShouldUpdatePhysicsVolume to the Up |
| `bComponentShouldUpdatePhysicsVolume:1` | `uint8` | ReadOnly | If true, enables bShouldUpdatePhysicsVolume on the UpdatedComponent during initi |
