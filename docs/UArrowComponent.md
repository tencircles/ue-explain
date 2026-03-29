# UArrowComponent

A simple arrow rendered using lines. Useful for indicating which way an object is facing.

**Parent:** `UPrimitiveComponent`
**Module:** Components
**Header:** `ArrowComponent.h`
**Specifiers:** `ClassGroup=Utility, hidecategories=(Object,LOD,Physics,Lighting,TextureStreaming,Activation,"Components|Activation",Collision`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ArrowColor` | `FColor` | ReadWrite | Color to draw arrow |
| `ArrowSize` | `float` | ReadWrite | Relative size to scale drawn arrow by |
| `ArrowLength` | `float` | ReadWrite | Total length of drawn arrow including head |
| `ScreenSize` | `float` | ReadWrite | The size on screen to limit this arrow to (in screen space) |
| `1` | `uint8 bIsScreenSizeScaled :` | ReadWrite | Set to limit the screen size of this arrow |
| `1` | `uint8 bTreatAsASprite :` | ReadWrite | If true, don't show the arrow when EngineShowFlags.BillboardSprites is disabled. |
| `bUseInEditorScaling` | `bool` | ReadWrite | Whether to use in-editor arrow scaling (i.e. to be affected by the global arrow  |
