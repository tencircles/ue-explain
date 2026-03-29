# APlayerController

PlayerControllers are used by human players to control Pawns. ControlRotation (accessed via GetControlRotation()), determines the aiming orientation of the controlled Pawn. In networked games, PlayerControllers exist on the server for every player-controlled pawn, and also on the controlling client's machine. They do NOT exist on a client's machine for pawns controlled by remote players elsewhere on the network. @see https://docs.unrealengine.com/latest/INT/Gameplay/Framework/Controller/PlayerController

**Parent:** `AController`
**Module:** GameFramework
**Header:** `PlayerController.h`
**Specifiers:** `config=Game, BlueprintType, Blueprintable, meta=(ShortTooltip="A Player Controller is an actor responsible for controlling a Pawn used by the player."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `PlayerCameraManager` | `TObjectPtr<APlayerCameraManager>` | ReadOnly | Camera manager associated with this Player Controller. |
| `PlayerCameraManagerClass` | `TSubclassOf<APlayerCameraManager>` | ReadOnly | PlayerCamera class should be set for each game, otherwise Engine.PlayerCameraMan |
| `SmoothTargetViewRotationSpeed` | `float` | ReadWrite | Interp speed for blending remote view rotation for smoother client updates |
| `CheatManager` | `TObjectPtr<UCheatManager>` | ReadOnly | Object that manages "cheat" commands. By default: 	 - In Shipping configurations |
| `CheatClass` | `TSubclassOf<UCheatManager>` | ReadOnly | Class of my CheatManager. @see CheatManager for more information about when it w |
| `bPlayerIsWaiting:1` | `uint32` | ReadOnly | True if PlayerController is currently waiting for the match to start or to respa |
| `bShowMouseCursor:1` | `uint32` | ReadWrite | Whether the mouse cursor should be displayed. |
| `bEnableClickEvents:1` | `uint32` | ReadWrite | Whether actor/component click events should be generated. |
| `bEnableTouchEvents:1` | `uint32` | ReadWrite | Whether actor/component touch events should be generated. |
| `bEnableMouseOverEvents:1` | `uint32` | ReadWrite | Whether actor/component mouse over events should be generated. |
| `bEnableTouchOverEvents:1` | `uint32` | ReadWrite | Whether actor/component touch over events should be generated. |
| `bForceFeedbackEnabled:1` | `uint32` | ReadWrite |  |
| `bEnableMotionControls:1` | `uint32` | ReadWrite | Whether or not to consider input from motion sources (tilt, acceleration, etc) |
| `bEnableStreamingSource:1` | `uint32` | ReadWrite | Whether the PlayerController should be used as a World Partiton streaming source |
| `bStreamingSourceShouldActivate:1` | `uint32` | ReadWrite | Whether the PlayerController streaming source should activate cells after loadin |
| `bStreamingSourceShouldBlockOnSlowStreaming:1` | `uint32` | ReadWrite | Whether the PlayerController streaming source should block on slow streaming. |
| `StreamingSourcePriority` | `EStreamingSourcePriority` | ReadWrite | PlayerController streaming source priority. |
| `StreamingSourceDebugColor` | `FColor` | ReadWrite | Color used for debugging. |
| `StreamingSourceShapes` | `TArray<FStreamingSourceShape>` | ReadWrite | Optional aggregated shape list used to build a custom shape for the streaming so |
| `ClickEventKeys` | `TArray<FKey>` | ReadWrite | List of keys that will cause click events to be forwarded, default to left click |
| `DefaultMouseCursor` | `TEnumAsByte<EMouseCursor::Type>` | ReadOnly | Type of mouse cursor to show by default |
| `CurrentMouseCursor` | `TEnumAsByte<EMouseCursor::Type>` | ReadWrite | Currently visible mouse cursor |
| `DefaultClickTraceChannel` | `TEnumAsByte<ECollisionChannel>` | ReadOnly | Default trace channel used for determining what world object was clicked on. |
| `CurrentClickTraceChannel` | `TEnumAsByte<ECollisionChannel>` | ReadWrite | Trace channel currently being used for determining what world object was clicked |
| `HitResultTraceDistance` | `float` | ReadWrite | Distance to trace when computing click events |
| `1` | `uint32 bShouldPerformFullTickWhenPaused :` | ReadWrite | Whether we fully tick when the game is paused, if our tick function is allowed t |

## Functions

### `IsStreamingSourceEnabled`
Whether the PlayerController should be used as a World Partiton streaming source. Default implementation returns bEnableStreamingSource but can be overriden in child classes. @return true if it should.
```cpp
bool IsStreamingSourceEnabled()
```

### `StreamingSourceShouldActivate`
Whether the PlayerController streaming source should activate cells after loading. Default implementation returns bStreamingSourceShouldActivate but can be overriden in child classes. @return true if it should.
```cpp
bool StreamingSourceShouldActivate()
```

### `StreamingSourceShouldBlockOnSlowStreaming`
Whether the PlayerController streaming source should block on slow streaming. Default implementation returns bStreamingSourceShouldBlockOnSlowStreaming but can be overriden in child classes. @return true if it should.
```cpp
bool StreamingSourceShouldBlockOnSlowStreaming()
```

### `GetStreamingSourcePriority`
Gets the streaming source priority. Default implementation returns StreamingSourcePriority but can be overriden in child classes. @return the streaming source priority.
```cpp
EStreamingSourcePriority GetStreamingSourcePriority()
```

### `GetSpectatorPawn`
Get the Pawn used when spectating. nullptr when not spectating.
```cpp
ASpectatorPawn* GetSpectatorPawn()
```

