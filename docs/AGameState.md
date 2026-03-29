# AGameState

GameState is a subclass of GameStateBase that behaves like a multiplayer match-based game. It is tied to functionality in GameMode.

**Parent:** `AGameStateBase`
**Module:** GameFramework
**Header:** `GameState.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `MatchState` | `FName` | ReadOnly | What match state we are currently in |
| `PreviousMatchState` | `FName` | ReadOnly | Previous map state, used to handle if multiple transitions happen per frame |
| `ElapsedTime` | `int32` | ReadOnly | Elapsed game time since match has started. |
