# APhysicsVolume

**Parent:** `AVolume`
**Module:** GameFramework
**Header:** `PhysicsVolume.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TerminalVelocity` | `float` | ReadWrite | Terminal velocity of pawns using CharacterMovement when falling. |
| `Priority` | `int32` | ReadWrite | Determines which PhysicsVolume takes precedence if they overlap (higher number = |
| `FluidFriction` | `float` | ReadWrite | This property controls the amount of friction applied by the volume as pawns usi |
| `bWaterVolume:1` | `uint32` | ReadWrite | True if this volume contains a fluid like water |
| `bPhysicsOnContact:1` | `uint32` | ReadWrite | By default, the origin of an AActor must be inside a PhysicsVolume for it to aff |
