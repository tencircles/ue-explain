# AGameModeBase

The GameModeBase defines the game being played. It governs the game rules, scoring, what actors are allowed to exist in this game type, and who may enter the game. It is only instanced on the server and will never exist on the client. A GameModeBase actor is instantiated when the level is initialized for gameplay in C++ UGameEngine::LoadMap(). The class of this GameMode actor is determined by (in order) either the URL ?game=xxx, the GameMode Override value set in the World Settings, or the DefaultGameMode entry set in the game's Project Settings. @see https://docs.unrealengine.com/latest/INT/Gameplay/Framework/GameMode/index.html

**Parent:** `AInfo`
**Module:** GameFramework
**Header:** `GameModeBase.h`
**Specifiers:** `config = Game, notplaceable, BlueprintType, Blueprintable, Transient, hideCategories = (Info, Rendering, MovementReplication, Replication, Actor`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `OptionsString` | `FString` | ReadOnly | Save options string and parse it when needed |
| `GameSessionClass` | `TSubclassOf<AGameSession>` | ReadWrite | Class of GameSession, which handles login approval and online game interface |
| `GameStateClass` | `TSubclassOf<AGameStateBase>` | ReadOnly | Class of GameState associated with this GameMode. |
| `PlayerControllerClass` | `TSubclassOf<APlayerController>` | ReadOnly | The class of PlayerController to spawn for players logging in. |
| `PlayerStateClass` | `TSubclassOf<APlayerState>` | ReadOnly | A PlayerState of this class will be associated with every player to replicate re |
| `HUDClass` | `TSubclassOf<AHUD>` | ReadWrite | HUD class this game uses. |
| `DefaultPawnClass` | `TSubclassOf<APawn>` | ReadWrite | The default pawn class used by players. |
| `SpectatorClass` | `TSubclassOf<ASpectatorPawn>` | ReadOnly | The pawn class used by the PlayerController for players when spectating. |
| `ReplaySpectatorPlayerControllerClass` | `TSubclassOf<APlayerController>` | ReadOnly | The PlayerController class used when spectating a network replay. |
| `ServerStatReplicatorClass` | `TSubclassOf<AServerStatReplicator>` | ReadOnly |  |
| `1` | `uint32 bUseSeamlessTravel :` | ReadWrite | Whether the game perform map travels using SeamlessTravel() which loads in the b |
| `1` | `uint32 bStartPlayersAsSpectators :` | ReadOnly | Whether players should immediately spawn when logging in, or stay as spectators  |
| `1` | `uint32 bPauseable :` | ReadWrite | Whether the game is pauseable. |
| `GameNetDriverReplicationSystem` | `EReplicationSystem` | ReadWrite | Can be used to request a specific replication system for a GameNetDriver that wi |
