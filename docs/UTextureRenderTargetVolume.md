# UTextureRenderTargetVolume

TextureRenderTargetVolume Volume render target texture resource. This can be used as a target for rendering as well as rendered as a regular Volume texture resource.

**Parent:** `UTextureRenderTarget`
**Module:** Engine
**Header:** `TextureRenderTargetVolume.h`
**Specifiers:** `hidecategories=Object, hidecategories=Texture, hidecategories=Compression, hidecategories=Adjustments, hidecategories=Compositing, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SizeX` | `int32` | ReadWrite | The width of the texture. |
| `SizeY` | `int32` | ReadWrite | The height of the texture. |
| `SizeZ` | `int32` | ReadWrite | The depth of the texture. |
| `bHDR:1` | `uint8` | ReadOnly |  |
| `1` | `uint8 bSupportsUAV :` | ReadOnly | Whether this render target can be used as an unordered access view |
