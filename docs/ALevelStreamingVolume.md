# ALevelStreamingVolume

**Parent:** `AVolume`
**Module:** Engine
**Header:** `LevelStreamingVolume.h`
**Specifiers:** `hidecategories=(Advanced, Attachment, Collision, Volume`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `StreamingLevelNames` | `TArray<FName>` | ReadOnly | Levels names affected by this level streaming volume. |
| `bEditorPreVisOnly:1` | `uint32` | ReadWrite | If true, this streaming volume should only be used for editor streaming level pr |
| `bDisabled:1` | `uint32` | ReadWrite | If true, this streaming volume is ignored by the streaming volume code.  Used to |
| `StreamingUsage` | `TEnumAsByte<enum EStreamingVolumeUsage>` | ReadWrite | Determines what this volume is used for, e.g. whether to control loading, loadin |
