# UEngineTypes

Utility class for engine types

**Parent:** `UObject`
**Module:** Engine
**Header:** `EngineTypes.h`
**Specifiers:** `abstract, config=Engine, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `CollectionName` | `FName` | ReadWrite | Name of the collection |
| `MaxSamples` | `int32` | ReadWrite | Max Samples to record. |
| `MinValue` | `float` | ReadWrite | Min value to record. |
| `MaxValue` | `float` | ReadWrite | Max value to record. |
| `bAutoAdjustMinMax` | `bool` | ReadWrite | Auto adjust Min/Max as new values are recorded? |
| `bEnableGlow:1` | `uint32` | ReadWrite | Whether to turn on the outline glow (depth field fonts only) |
| `GlowColor` | `FLinearColor` | ReadWrite | Base color to use for the glow |
| `GlowOuterRadius` | `FVector2D` | ReadWrite | If bEnableGlow, outline glow outer radius (0 to 1, 0.5 is edge of character silh |
| `GlowInnerRadius` | `FVector2D` | ReadWrite | If bEnableGlow, outline glow inner radius (0 to 1, 0.5 is edge of character silh |
| `bClipText:1` | `uint32` | ReadWrite | Whether to clip text |
| `bEnableShadow:1` | `uint32` | ReadWrite | Whether to turn on shadowing |
| `GlowInfo` | `struct FDepthFieldGlowInfo` | ReadWrite | Depth field glow parameters (only usable if font was imported with a depth field |
| `V0_Pos` | `FVector2D` | ReadWrite | Position of first vertex |
| `V0_UV` | `FVector2D` | ReadWrite | UV of first vertex |
| `V0_Color` | `FLinearColor` | ReadWrite | Color of first vertex |
| `V1_Pos` | `FVector2D` | ReadWrite | Position of second vertex |
| `V1_UV` | `FVector2D` | ReadWrite | UV of second vertex |
| `V1_Color` | `FLinearColor` | ReadWrite | Color of second vertex |
| `V2_Pos` | `FVector2D` | ReadWrite | Position of third vertex |
| `V2_UV` | `FVector2D` | ReadWrite | UV of third vertex |
| `V2_Color` | `FLinearColor` | ReadWrite | Color of third vertex |
| `ActionName` | `FString` | ReadWrite | Describes the user's activity |
