# UProjectileMovementComponent

ProjectileMovementComponent updates the position of another component during its tick. Behavior such as bouncing after impacts and homing toward a target are supported. Normally the root component of the owning actor is moved, however another component may be selected (see SetUpdatedComponent()). If the updated component is simulating physics, only the initial launch parameters (when initial velocity is non-zero) will affect the projectile, and the physics sim will take over from there. @see UMovementComponent

**Parent:** `UMovementComponent`
**Module:** GameFramework
**Header:** `ProjectileMovementComponent.h`
**Specifiers:** `ClassGroup=Movement, meta=(BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `InitialSpeed` | `float` | ReadWrite | Initial speed of projectile. If greater than zero, this will override the initia |
| `MaxSpeed` | `float` | ReadWrite | Limit on speed of projectile (0 means no limit). |
| `bRotationFollowsVelocity:1` | `uint8` | ReadWrite | If true, this projectile will have its rotation updated each frame to match the  |
| `bRotationRemainsVertical:1` | `uint8` | ReadWrite | If true, this projectile will have its rotation updated each frame to maintain t |
| `bShouldBounce:1` | `uint8` | ReadWrite | If true, simple bounces will be simulated. Set this to false to stop simulating  |
| `bInitialVelocityInLocalSpace:1` | `uint8` | ReadWrite | If true, the initial Velocity is interpreted as being in local space upon startu |
| `bForceSubStepping:1` | `uint8` | ReadWrite | If true, forces sub-stepping to break up movement into discrete smaller steps to |
| `bSimulationEnabled:1` | `uint8` | ReadWrite | If true, does normal simulation ticking and update. If false, simulation is halt |
| `bSweepCollision:1` | `uint8` | ReadWrite | If true, movement uses swept collision checks. If false, collision effectively t |
| `bIsHomingProjectile:1` | `uint8` | ReadWrite | If true, we will accelerate toward our homing target. HomingTargetComponent must |
| `bBounceAngleAffectsFriction:1` | `uint8` | ReadWrite | Controls the effects of friction on velocity parallel to the impact surface when |
| `bIsSliding:1` | `uint8` | ReadOnly | If true, projectile is sliding / rolling along a surface. |
| `bInterpMovement:1` | `uint8` | ReadWrite | If true and there is an interpolated component set, location (and optionally rot |
| `bInterpRotation:1` | `uint8` | ReadWrite | If true and there is an interpolated component set, rotation interpolation is en |
| `bThrottleInterpolation:1` | `uint8` | ReadWrite | If true, throttle interpolation when not relevant. @see ThrottleInterpolationSki |
| `bSimulationUseScopedMovement:1` | `uint8` | ReadWrite | If true, uses FScopedMovementUpdate to avoid moving the UpdatedComponent more th |
| `bInterpolationUseScopedMovement:1` | `uint8` | ReadWrite | If true, uses FScopedMovementUpdate to avoid moving the attached interpolated ob |
| `PreviousHitTime` | `float` | ReadOnly | Saved HitResult Time (0 to 1) from previous simulation step. Equal to 1.0 when t |
| `PreviousHitNormal` | `FVector` | ReadOnly | Saved HitResult Normal from previous simulation step that resulted in an impact. |
| `ProjectileGravityScale` | `float` | ReadWrite | Custom gravity scale for this projectile. Set to 0 for no gravity. |
| `Bounciness` | `float` | ReadWrite | Percentage of velocity maintained after the bounce in the direction of the norma |
| `Friction` | `float` | ReadWrite | Coefficient of friction, affecting the resistance to sliding along a surface. No |
| `BounceVelocityStopSimulatingThreshold` | `float` | ReadWrite | If velocity is below this threshold after a bounce, stops simulating and trigger |
| `MinFrictionFraction` | `float` | ReadWrite | When bounce angle affects friction, apply at least this fraction of normal frict |
| `HomingAccelerationMagnitude` | `float` | ReadWrite | The magnitude of our acceleration towards the homing target. Overall velocity ma |
| `HomingTargetComponent` | `TWeakObjectPtr<USceneComponent>` | ReadWrite | The current target we are homing towards. Can only be set at runtime (when proje |
| `MaxSimulationTimeStep` | `float` | ReadWrite | Max time delta for each discrete simulation step. Lowering this value can addres |
| `MaxSimulationIterations` | `int32` | ReadWrite | Max number of iterations used for each discrete simulation step. Increasing this |
| `BounceAdditionalIterations` | `int32` | ReadWrite | On the first few bounces (up to this amount), allow extra iterations over MaxSim |
| `InterpLocationTime` | `float` | ReadWrite | "Time" over which most of the location interpolation occurs, when the UpdatedCom |
| ... | | | +7 more |

## Functions

### `IsVelocityUnderSimulationThreshold`
Returns true if velocity magnitude is less than BounceVelocityStopSimulatingThreshold.
```cpp
bool IsVelocityUnderSimulationThreshold()
```

### `HasStoppedSimulation`
Clears the reference to UpdatedComponent, fires stop event (OnProjectileStop), and stops ticking (if bAutoUpdateTickRegistration is true).
```cpp
bool HasStoppedSimulation()
```

### `IsInterpolationComplete`
Returns whether interpolation is complete because the target has been reached. True when interpolation is disabled.
```cpp
bool IsInterpolationComplete()
```

