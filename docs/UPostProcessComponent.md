# UPostProcessComponent

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `PostProcessComponent.h`
**Specifiers:** `ClassGroup = Rendering, collapsecategories, hidecategories = (Object`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Priority` | `float` | ReadWrite | Priority of this volume. In the case of overlapping volumes the one with the hig |
| `BlendWeight` | `float` | ReadWrite | 0:no effect, 1:full effect |
| `1` | `uint32 bEnabled:` | ReadWrite | Whether this volume is enabled or not. |
| `1` | `uint32 bUnbound:` | ReadWrite | set this to false to use the parent shape component as volume bounds. True affec |

## Functions

### `AddOrUpdateBlendable`
Adds an Blendable (implements IBlendableInterface) to the array of Blendables (if it doesn't exist) and update the weight
```cpp
void AddOrUpdateBlendable(TScriptInterface<IBlendableInterface> InBlendableObject, float InWeight = 1.0f)
```

