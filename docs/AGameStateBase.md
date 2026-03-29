# AGameStateBase

GameStateBase is a class that manages the game's global state, and is spawned by GameModeBase. It exists on both the client and the server and is fully replicated.

**Parent:** `AInfo`
**Module:** GameFramework
**Header:** `GameStateBase.h`
**Specifiers:** `config=Game, notplaceable, BlueprintType, Blueprintable, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `GameModeClass` | `TSubclassOf<AGameModeBase>` | ReadOnly | Class of the server's game mode, assigned by GameModeBase. |
| `AuthorityGameMode` | `TObjectPtr<AGameModeBase>` | ReadOnly | Instance of the current game mode, exists only on the server. For non-authority  |
| `SpectatorClass` | `TSubclassOf<ASpectatorPawn>` | ReadOnly | Class used by spectators, assigned by GameModeBase. |
| `PlayerArray` | `TArray<TObjectPtr<APlayerState>>` | ReadOnly | Array of all PlayerStates, maintained on both server and clients (PlayerStates a |
