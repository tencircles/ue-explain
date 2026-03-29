# APostProcessVolume

for FPostprocessSettings

**Parent:** `AVolume`
**Module:** Engine
**Header:** `PostProcessVolume.h`
**Specifiers:** `autoexpandcategories=PostProcessVolume, hidecategories=(Advanced, Collision, Volume, Brush, Attachment`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Priority` | `float` | ReadWrite | Priority of this volume. In the case of overlapping volumes the one with the hig |
| `BlendWeight` | `float` | ReadWrite | 0:no effect, 1:full effect |
| `bEnabled:1` | `uint32` | ReadWrite | Whether this volume is enabled or not. |
| `bUnbound:1` | `uint32` | ReadWrite | Whether this volume covers the whole world, or just the area inside its bounds. |

## Functions

### `AddOrUpdateBlendable`
Adds an Blendable (implements IBlendableInterface) to the array of Blendables (if it doesn't exist) and update the weight
```cpp
void AddOrUpdateBlendable(TScriptInterface<IBlendableInterface> InBlendableObject, float InWeight = 1.0f)
```

