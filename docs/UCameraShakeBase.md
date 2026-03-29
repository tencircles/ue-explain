# UCameraShakeBase

Base class for a camera shake. A camera shake contains a root shake "pattern" which is the object that contains the actual logic driving how the camera is shaken. Keeping the two separate makes it possible to completely change how a shake works without having to create a completely different asset.

**Parent:** `UObject`
**Module:** Camera
**Header:** `CameraShakeBase.h`
**Specifiers:** `Abstract, Blueprintable, EditInlineNew, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ShakeScale` | `float` | ReadWrite | The overall scale to apply to the shake. Only valid when the shake is active. |

## Functions

### `GetRootShakePattern` (pure)
Gets the root pattern of this camera shake
```cpp
UCameraShakePattern* GetRootShakePattern()
```

