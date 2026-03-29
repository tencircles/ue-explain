# UTextureRenderTarget2D

TextureRenderTarget2D 2D render target texture resource. This can be used as a target for rendering as well as rendered as a regular 2D texture resource.

**Parent:** `UTextureRenderTarget`
**Module:** Engine
**Header:** `TextureRenderTarget2D.h`
**Specifiers:** `hidecategories=Object, hidecategories=Texture, hidecategories=Compression, hidecategories=Adjustments, hidecategories=Compositing, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SizeX` | `int32` | ReadOnly | The width of the texture. |
| `SizeY` | `int32` | ReadOnly | The height of the texture. |
| `ClearColor` | `FLinearColor` | ReadOnly | the color the texture is cleared to |
| `AddressX` | `TEnumAsByte<enum TextureAddress>` | ReadWrite | The addressing mode to use for the X axis. |
| `AddressY` | `TEnumAsByte<enum TextureAddress>` | ReadWrite | The addressing mode to use for the Y axis. |
| `1` | `uint8 bGPUSharedFlag :` | ReadOnly | Whether to support GPU sharing of the underlying native texture resource. |
| `RenderTargetFormat` | `TEnumAsByte<ETextureRenderTargetFormat>` | ReadOnly | Format of the texture render target. Data written to the render target will be q |
| `1` | `uint8 bSupportsUAV :` | ReadOnly | Whether this render target can be used as an unordered access view |
| `1` | `uint8 bAutoGenerateMips :` | ReadOnly | Whether to support Mip maps for this render target texture |
| `MipsSamplerFilter` | `TEnumAsByte<enum TextureFilter>` | ReadOnly | Sampler filter type for AutoGenerateMips. Defaults to match texture filter. |
| `MipsAddressU` | `TEnumAsByte<enum TextureAddress>` | ReadOnly | AutoGenerateMips sampler address mode for U channel. Defaults to clamp. |
| `MipsAddressV` | `TEnumAsByte<enum TextureAddress>` | ReadOnly | AutoGenerateMips sampler address mode for V channel. Defaults to clamp. |
