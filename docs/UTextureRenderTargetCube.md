# UTextureRenderTargetCube

TextureRenderTargetCube Cube render target texture resource. This can be used as a target for rendering as well as rendered as a regular cube texture resource.

**Parent:** `UTextureRenderTarget`
**Module:** Engine
**Header:** `TextureRenderTargetCube.h`
**Specifiers:** `hidecategories=Object, hidecategories=Texture, hidecategories=Compression, hidecategories=Adjustments, hidecategories=Compositing, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SizeX` | `int32` | ReadWrite | The width of the texture. |
| `bHDR:1` | `uint8` | ReadOnly |  |
| `1` | `uint8 bSupportsUAV :` | ReadOnly | Whether this render target can be used as an unordered access view |
| `1` | `uint8 bAutoGenerateMips :` | ReadOnly | Whether to support Mip maps for this render target texture |
| `MipsSamplerFilter` | `TEnumAsByte<enum TextureFilter>` | ReadOnly | Sampler filter type for AutoGenerateMips. Defaults to match texture filter. |
