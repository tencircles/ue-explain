# AWorldSettings

Actor containing all script accessible world properties.

**Parent:** `AInfo`
**Module:** GameFramework
**Header:** `WorldSettings.h`
**Specifiers:** `config=game, hidecategories=(Actor, Advanced, Display, Events, Object, Attachment, Info, Input, Blueprint, Layers, Tags, Replication, LevelInstance`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bEnableWorldBoundsChecks:1` | `uint8` | ReadOnly | If true, enables CheckStillInWorld checks |
| `bEnableNavigationSystem:1` | `uint8` | ReadOnly |  |
| `bEnableAISystem:1` | `uint8` | ReadOnly | if set to false AI system will not get created. Use it to disable all AI-related |
| `bEnableWorldComposition:1` | `uint8` | ReadOnly | Enables tools for composing a tiled world. Level has to be saved and all sub-lev |
| `bUseClientSideLevelStreamingVolumes:1` | `uint8` | ReadOnly | Enables client-side streaming volumes instead of server-side. Expected usage sce |
| `bEnableWorldOriginRebasing:1` | `uint8` | ReadOnly | World origin will shift to a camera position when camera goes far away from curr |
| `bGlobalGravitySet:1` | `uint8` | ReadOnly | If set to true we will use GlobalGravityZ instead of project setting DefaultGrav |
| `AISystemClass` | `TSoftClassPtr<UAISystemBase>` | ReadOnly |  |
| `NavigationSystemConfig` | `TObjectPtr<UNavigationSystemConfig>` | ReadOnly | Holds parameters for NavigationSystem's creation. Set to Null will result 	in Na |
| `WorldToMeters` | `float` | ReadOnly | scale of 1uu to 1m in real world measurements, for HMD and other physically trac |
| `KillZ` | `float` | ReadOnly | any actor falling below this level gets destroyed |
| `KillZDamageType` | `TSubclassOf<UDamageType>` | ReadOnly | The type of damage inflicted when a actor falls below KillZ |
| `GlobalGravityZ` | `float` | ReadOnly | optional level specific gravity override set by level designer |
| `DefaultPhysicsVolumeClass` | `TSubclassOf<class ADefaultPhysicsVolume>` | ReadOnly | level specific default physics volume |
| `PhysicsCollisionHandlerClass` | `TSubclassOf<class UPhysicsCollisionHandler>` | ReadOnly | optional level specific collision handler |
| `DefaultGameMode` | `TSubclassOf<class AGameModeBase>` | ReadOnly | The default GameMode to use when starting this map in the game. If this value is |
| `DefaultColorScale` | `FVector` | ReadOnly | Default color scale for the level |
| `LightmassSettings` | `struct FLightmassWorldInfoSettings` | ReadWrite |  |
| `VolumetricLightmapLoadingRange` | `float` | ReadWrite | Range in which volumetric lightmaps will be loaded. |
