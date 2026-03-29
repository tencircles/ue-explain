# AGameMode

GameMode is a subclass of GameModeBase that behaves like a multiplayer match-based game. It has default behavior for picking spawn points and match state. If you want a simpler base, inherit from GameModeBase instead.

**Parent:** `AGameModeBase`
**Module:** GameFramework
**Header:** `GameMode.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `1` | `uint32 bDelayedStart :` | ReadOnly | Whether the game should immediately start when the first player logs in. Affects |
| `NumSpectators` | `int32` | ReadOnly | Current number of spectators. |
| `NumPlayers` | `int32` | ReadOnly | Current number of human players. |
| `NumBots` | `int32` | ReadOnly | number of non-human players (AI controlled but participating as a player). |
| `MinRespawnDelay` | `float` | ReadOnly | Minimum time before player can respawn after dying. |
| `NumTravellingPlayers` | `int32` | ReadOnly | Number of players that are still traveling from a previous map |

## Functions

### `GetMatchState`
Returns the current match state, this is an accessor to protect the state machine flow
```cpp
FName GetMatchState()
```

