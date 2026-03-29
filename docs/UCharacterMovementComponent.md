# UCharacterMovementComponent

**Parent:** `UPawnMovementComponent`
**Module:** GameFramework
**Header:** `CharacterMovementComponent.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `MaxStepHeight` | `float` | ReadWrite | Maximum height character can step up |
| `JumpZVelocity` | `float` | ReadWrite | Initial velocity (instantaneous vertical acceleration) when jumping. |
| `JumpOffJumpZFactor` | `float` | ReadWrite | Fraction of JumpZVelocity to use when automatically "jumping off" of a base acto |
| `GravityDirection` | `FVector` | ReadOnly | A normalized vector representing the direction of gravity for gravity relative m |
| `WorldToGravityTransform` | `FQuat` | ReadOnly | A cached quaternion representing the rotation from world space to gravity relati |
| `GravityToWorldTransform` | `FQuat` | ReadOnly | A cached quaternion representing the inverse rotation from world space to gravit |
| `MovementMode` | `TEnumAsByte<enum EMovementMode>` | ReadOnly | Actor's current movement mode (walking, falling, etc). - walking:  Walking on a  |
| `CustomMovementMode` | `uint8` | ReadOnly | Current custom sub-mode if MovementMode is set to Custom. This is automatically  |
| `GroundFriction` | `float` | ReadWrite | Setting that affects movement control. Higher values allow faster changes in dir |
| `MaxWalkSpeed` | `float` | ReadWrite | The maximum ground speed when walking. Also determines maximum lateral speed whe |
| `MaxWalkSpeedCrouched` | `float` | ReadWrite | The maximum ground speed when walking and crouched. |
| `MaxSwimSpeed` | `float` | ReadWrite | The maximum swimming speed. |
| `MaxFlySpeed` | `float` | ReadWrite | The maximum flying speed. |
| `MaxCustomMovementSpeed` | `float` | ReadWrite | The maximum speed when using Custom movement mode. |
| `MinAnalogWalkSpeed` | `float` | ReadWrite | The ground speed that we should accelerate up to when walking at minimum analog  |
| `BrakingDecelerationWalking` | `float` | ReadWrite | Deceleration when walking and not applying acceleration. This is a constant oppo |
| `BrakingDecelerationFalling` | `float` | ReadWrite | Lateral deceleration when falling and not applying acceleration. @see MaxAcceler |
| `BrakingDecelerationSwimming` | `float` | ReadWrite | Deceleration when swimming and not applying acceleration. @see MaxAcceleration |
| `BrakingDecelerationFlying` | `float` | ReadWrite | Deceleration when flying and not applying acceleration. @see MaxAcceleration |
| `AirControl` | `float` | ReadWrite | When falling, amount of lateral movement control available to the character. 0 = |
| `AirControlBoostMultiplier` | `float` | ReadWrite | When falling, multiplier applied to AirControl when lateral velocity is less tha |
| `AirControlBoostVelocityThreshold` | `float` | ReadWrite | When falling, if lateral velocity magnitude is less than this value, AirControl  |
| `FallingLateralFriction` | `float` | ReadWrite | Friction to apply to lateral air movement when falling. If bUseSeparateBrakingFr |
| `Buoyancy` | `float` | ReadWrite | Water buoyancy. A ratio (1.0 = neutral buoyancy, 0.0 = no buoyancy) |
| `PerchRadiusThreshold` | `float` | ReadWrite | Don't allow the character to perch on the edge of a surface if the contact is th |
| `PerchAdditionalHeight` | `float` | ReadWrite | When perching on a ledge, add this additional distance to MaxStepHeight when det |
| `bDontFallBelowJumpZVelocityDuringJump:1` | `uint8` | ReadWrite | True means while the jump key is held, we will not allow the vertical speed to f |
| `bApplyGravityWhileJumping:1` | `uint8` | ReadWrite | Apply gravity while the character is actively jumping (e.g. holding the jump key |
| `bSweepWhileNavWalking:1` | `uint8` | ReadWrite | Whether or not the character should sweep for collision geometry while walking.  |
| `bForceNextFloorCheck:1` | `uint8` | ReadWrite | Force the Character in MOVE_Walking to do a check for a valid floor even if it h |
| ... | | | +49 more |

## Functions

### `GetLastUpdateLocation`
Returns the location at the end of the last tick.
```cpp
FVector GetLastUpdateLocation()
```

### `GetLastUpdateRotation`
Returns the rotation at the end of the last tick.
```cpp
FRotator GetLastUpdateRotation()
```

### `GetLastUpdateVelocity`
Returns the velocity at the end of the last tick.
```cpp
FVector GetLastUpdateVelocity()
```

