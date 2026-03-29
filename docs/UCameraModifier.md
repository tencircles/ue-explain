# UCameraModifier

============================================================================= A CameraModifier is a base class for objects that may adjust the final camera properties after being computed by the APlayerCameraManager (@see ModifyCamera). A CameraModifier can be stateful, and is associated uniquely with a specific APlayerCameraManager.

**Parent:** `UObject`
**Module:** Camera
**Header:** `CameraModifier.h`
**Specifiers:** `BlueprintType, Blueprintable, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `1` | `uint32 bExclusive :` | ReadOnly | If true, no other modifiers of same priority allowed. |
| `Priority` | `uint8` | ReadOnly | Priority value that determines the order in which modifiers are applied. 0 = hig |
| `CameraOwner` | `TObjectPtr<class APlayerCameraManager>` | ReadOnly | Camera this object is associated with. |
| `AlphaInTime` | `float` | ReadOnly | When blending in, alpha proceeds from 0 to 1 over this time |
| `AlphaOutTime` | `float` | ReadOnly | When blending out, alpha proceeds from 1 to 0 over this time |
| `Alpha` | `float` | ReadOnly | Current blend alpha. |
