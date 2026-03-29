# URotatingMovementComponent

Performs continuous rotation of a component at a specific rotation rate. Rotation can optionally be offset around a pivot point. Collision testing is not performed during movement.

**Parent:** `UMovementComponent`
**Module:** GameFramework
**Header:** `RotatingMovementComponent.h`
**Specifiers:** `ClassGroup=Movement, meta=(BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `RotationRate` | `FRotator` | ReadWrite | How fast to update roll/pitch/yaw of the component we update. |
| `PivotTranslation` | `FVector` | ReadWrite | Translation of pivot point around which we rotate, relative to current rotation. |
| `bRotationInLocalSpace:1` | `uint32` | ReadWrite | Whether rotation is applied in local or world space. |
