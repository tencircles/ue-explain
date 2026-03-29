# APawn

Pawn is the base class of all actors that can be possessed by players or AI. They are the physical representations of players and creatures in a level. @see https://docs.unrealengine.com/latest/INT/Gameplay/Framework/Pawn

**Parent:** `AActor`
**Module:** GameFramework
**Header:** `Pawn.h`
**Specifiers:** `config=Game, BlueprintType, Blueprintable, hideCategories=(Navigation`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bUseControllerRotationPitch:1` | `uint32` | ReadWrite | If true, this Pawn's pitch will be updated to match the Controller's ControlRota |
| `bUseControllerRotationYaw:1` | `uint32` | ReadWrite | If true, this Pawn's yaw will be updated to match the Controller's ControlRotati |
| `bUseControllerRotationRoll:1` | `uint32` | ReadWrite | If true, this Pawn's roll will be updated to match the Controller's ControlRotat |
| `1` | `uint32 bCanAffectNavigationGeneration :` | ReadOnly | If set to false (default) given pawn instance will never affect navigation gener |
| `BaseEyeHeight` | `float` | ReadWrite | Base eye height above collision center. |
| `AIControllerClass` | `TSubclassOf<AController>` | ReadWrite | Default class to use when pawn is controlled by AI. |
| `PlayerState` | `TObjectPtr<APlayerState>` | ReadOnly | If Pawn is possessed by a player, points to its Player State.  Needed for networ |
| `LastHitBy` | `TObjectPtr<AController>` | ReadOnly | Controller of the last Actor that caused us damage. |

## Functions

### `GetNavAgentLocation`
Basically retrieved pawn's location on navmesh
```cpp
FVector GetNavAgentLocation()
```

