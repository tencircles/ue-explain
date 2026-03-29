# UTextureRenderTarget2DArray

TextureRenderTarget2DArray 2D Array render target texture resource. This can be used as a target for rendering as well as rendered as a regular 2DArray texture resource.

**Parent:** `UTextureRenderTarget`
**Module:** Engine
**Header:** `TextureRenderTarget2DArray.h`
**Specifiers:** `hidecategories=Object, hidecategories=Texture, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SizeX` | `int32` | ReadWrite | The width of the texture. |
| `SizeY` | `int32` | ReadWrite | The height of the texture. |
| `Slices` | `int32` | ReadWrite | The slices of the texture. |
| `bHDR:1` | `uint8` | ReadOnly | Whether to support storing HDR values, which requires more memory. |
| `1` | `uint8 bSupportsUAV :` | ReadOnly | Whether this render target can be used as an unordered access view |
