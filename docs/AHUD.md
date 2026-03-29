# AHUD

Base class of the heads-up display. This has a canvas and a debug canvas on which primitives can be drawn. It also contains a list of simple hit boxes that can be used for simple item click detection. A method of rendering debug text is also included. Provides some simple methods for rendering text, textures, rectangles and materials which can also be accessed from blueprints. @see UCanvas @see FHUDHitBox @see FDebugTextInfo

**Parent:** `AActor`
**Module:** GameFramework
**Header:** `HUD.h`
**Specifiers:** `config=Game, hidecategories=(Rendering,Actor,Input,Replication`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `PlayerOwner` | `TObjectPtr<APlayerController>` | ReadOnly | PlayerController which owns this HUD. |
| `bLostFocusPaused:1` | `uint8` | ReadOnly | Tells whether the game was paused due to lost focus |
| `bShowHUD:1` | `uint8` | ReadWrite | Whether or not the HUD should be drawn. |
| `bShowDebugInfo:1` | `uint8` | ReadWrite | If true, current ViewTarget shows debug information using its DisplayDebug(). |
| `bShowHitBoxDebugInfo:1` | `uint8` | ReadWrite | If true, show hitbox debugging info. |
| `bShowOverlays:1` | `uint8` | ReadWrite | If true, render actor overlays. |
| `bEnableDebugTextShadow:1` | `uint8` | ReadWrite | Put shadow on debug strings |
