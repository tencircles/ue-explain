# UFloatingPawnMovement

FloatingPawnMovement is a movement component that provides simple movement for any Pawn class. Limits on speed and acceleration are provided, while gravity is not implemented. Normally the root component of the owning actor is moved, however another component may be selected (see SetUpdatedComponent()). During swept (non-teleporting) movement only collision of UpdatedComponent is considered, attached components will teleport to the end location ignoring collision.

**Parent:** `UPawnMovementComponent`
**Module:** GameFramework
**Header:** `FloatingPawnMovement.h`
**Specifiers:** `ClassGroup = Movement, meta = (BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `MaxSpeed` | `float` | ReadWrite | Maximum velocity magnitude allowed for the controlled Pawn. |
| `Acceleration` | `float` | ReadWrite | Acceleration applied by input (rate of change of velocity) |
| `Deceleration` | `float` | ReadWrite | Deceleration applied when there is no input (rate of change of velocity) |
| `TurningBoost` | `float` | ReadWrite | Setting affecting extra force applied when changing direction, making turns have |
