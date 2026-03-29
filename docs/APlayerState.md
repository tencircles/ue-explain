# APlayerState

A PlayerState is created for every player on a server (or in a standalone game). PlayerStates are replicated to all clients, and contain network game relevant information about the player, such as playername, score, etc.

**Parent:** `AInfo`
**Module:** GameFramework
**Header:** `PlayerState.h`
**Specifiers:** `BlueprintType, Blueprintable, notplaceable, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `PawnPrivate` | `TObjectPtr<APawn>` | ReadOnly | The pawn that is controlled by by this player state. |

## Functions

### `GetPawn`
Return the pawn controlled by this Player State.
```cpp
APawn* GetPawn()
```

### `IsOnlyASpectator`
Gets the literal value of bOnlySpectator.
```cpp
bool IsOnlyASpectator()
```

