# UInterpToMovementComponent

Move the root component between a series of points over a given time @see UMovementComponent

**Parent:** `UMovementComponent`
**Module:** Components
**Header:** `InterpToMovementComponent.h`
**Specifiers:** `ClassGroup=Movement, meta=(BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Duration` | `float` | ReadWrite |  |
| `bPauseOnImpact:1` | `uint32` | ReadWrite | If true, will pause movement on impact. If false it will behave as if the end of |
| `bSweep` | `bool` | ReadWrite | If true, will sweep for blocking collision during movement. If false, it will si |
| `TeleportType` | `ETeleportType` | ReadWrite | Physics teleport type. |
| `BehaviourType` | `EInterpToBehaviourType` | ReadWrite |  |
| `bCheckIfStillInWorld` | `bool` | ReadWrite |  |
| `bForceSubStepping:1` | `uint32` | ReadWrite | If true, forces sub-stepping to break up movement into discrete smaller steps to |
| `MaxSimulationTimeStep` | `float` | ReadWrite | Max time delta for each discrete simulation step. Lowering this value can addres |
| `SpeedMultiplier` | `float` | ReadWrite | Change the speed of movement. |
| `MaxSimulationIterations` | `int32` | ReadWrite | Max number of iterations used for each discrete simulation step. Increasing this |
| `ControlPoints` | `TArray<FInterpControlPoint>` | ReadWrite |  |

## Functions

### `HasStoppedSimulation`
Clears the reference to UpdatedComponent, fires stop event, and stops ticking.
```cpp
bool HasStoppedSimulation()
```

