# URuntimeVirtualTextureComponent

Component used to place a URuntimeVirtualTexture in the world.

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `RuntimeVirtualTextureComponent.h`
**Specifiers:** `Blueprintable, ClassGroup = Rendering, HideCategories = (Activation, Collision, Cooking, HLOD, Mobility, LOD, Navigation, Object, Physics`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `VirtualTexture` | `TObjectPtr<URuntimeVirtualTexture>` | ReadOnly | The virtual texture object to use. |
| `StreamingTexture` | `TObjectPtr<UVirtualTextureBuilder>` | ReadOnly | Texture object containing streamed low mips. This can reduce rendering update co |
| `LossyCompressionAmount` | `TEnumAsByte<ETextureLossyCompressionAmount>` | ReadWrite | How aggressively should any relevant lossy compression be applied. For compresso |
| `bUseStreamingMipsFixedColor` | `bool` | ReadOnly | Build the streaming low mips using a fixed color. |
| `StreamingMipsFixedColor` | `FLinearColor` | ReadOnly | Fixed color to use when building the streaming low mips. This only affects BaseC |
