# UTexture

**Parent:** `UStreamableRenderAsset`
**Module:** Engine
**Header:** `Texture.h`
**Specifiers:** `abstract, MinimalAPI, BlueprintType`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `AdjustBrightness` | `float` | ReadWrite | Static texture brightness adjustment (scales HSV value.)  (Non-destructive; Requ |
| `AdjustBrightnessCurve` | `float` | ReadWrite | Static texture curve adjustment (raises HSV value to the specified power.)  (Non |
| `AdjustVibrance` | `float` | ReadWrite | Static texture "vibrance" adjustment (0 - 1) (HSV saturation algorithm adjustmen |
| `AdjustSaturation` | `float` | ReadWrite | Static texture saturation adjustment (scales HSV saturation.)  (Non-destructive; |
| `AdjustRGBCurve` | `float` | ReadWrite | Static texture RGB curve adjustment (raises linear-space RGB color to the specif |
| `AdjustHue` | `float` | ReadWrite | Static texture hue adjustment (0 - 360) (offsets HSV hue by value in degrees.)   |
| `AdjustMinAlpha` | `float` | ReadWrite | Remaps the alpha to the specified min/max range, defines the new value of 0 (Non |
| `AdjustMaxAlpha` | `float` | ReadWrite | Remaps the alpha to the specified min/max range, defines the new value of 1 (Non |
| `CompressionNoAlpha:1` | `uint32` | ReadWrite | If enabled, the texture's alpha channel will be forced to opaque for any compres |
| `CompressFinal:1` | `uint32` | ReadWrite | If enabled, compress with Final quality during this Editor session. |
| `DeferCompression:1` | `uint32` | ReadWrite | If enabled, defer compression of the texture until save or manually compressed i |
| `LossyCompressionAmount` | `TEnumAsByte<ETextureLossyCompressionAmount>` | ReadWrite | How aggressively should any relevant lossy compression be applied. For compresso |
| `OodleTextureSdkVersion` | `FName` | ReadWrite | Oodle Texture SDK Version to encode with.  Enter 'latest' to update; 'None' pres |
| `MaxTextureSize` | `int32` | ReadWrite | The maximum resolution for generated textures. A value of 0 means the maximum si |
| `CompressionQuality` | `TEnumAsByte<enum ETextureCompressionQuality>` | ReadWrite | The compression quality for generated ASTC textures (i.e. mobile platform textur |
| `bDoScaleMipsForAlphaCoverage` | `bool` | ReadWrite | Whether mip RGBA should be scaled to preserve the number of pixels with Value >= |
| `AlphaCoverageThresholds` | `FVector4` | ReadWrite | Alpha values per channel to compare to when preserving alpha coverage. 0 means d |
| `bUseNewMipFilter` | `bool` | ReadWrite | for GUI hover text : Disable for legacy compatibility.  New and changed textures |
| `bPreserveBorder:1` | `uint32` | ReadWrite | When true the texture's border will be preserved during mipmap generation. |
| `bFlipGreenChannel:1` | `uint32` | ReadWrite | When true the texture's green channel will be inverted. This is useful for some  |
| `PowerOfTwoMode` | `TEnumAsByte<enum ETexturePowerOfTwoSetting::Type>` | ReadWrite | How to pad the texture to a power of 2 size (if necessary) |
| `PaddingColor` | `FColor` | ReadWrite | The color used to pad the texture out if it is padded due to PowerOfTwoMode |
| `bPadWithBorderColor` | `bool` | ReadWrite | If set to true, texture padding will be performed using colors of the border pix |
| `ResizeDuringBuildX` | `int32` | ReadWrite | Width of the resized texture when using "Resize To Specific Resolution" padding  |
| `ResizeDuringBuildY` | `int32` | ReadWrite | Width of the resized texture when using "Resize To Specific Resolution" padding  |
| `bChromaKeyTexture` | `bool` | ReadWrite | Whether to chroma key the image, replacing any pixels that match ChromaKeyColor  |
| `ChromaKeyThreshold` | `float` | ReadWrite | The threshold that components have to match for the texel to be considered equal |
| `ChromaKeyColor` | `FColor` | ReadWrite | The color that will be replaced with transparent black if chroma keying is enabl |
| `MipGenSettings` | `TEnumAsByte<enum TextureMipGenSettings>` | ReadWrite | Per asset specific setting to define the mip-map generation properties like shar |
| `CompositeTexture` | `TObjectPtr<class UTexture>` | ReadWrite |  |
| ... | | | +15 more |

## Functions

### `Blueprint_GetMemorySize`
Gets the memory size of the texture, in bytes. This is the size in GPU memory of the built platformdata, accounting for LODBias, etc. Returns zero for error.
```cpp
int64 Blueprint_GetMemorySize()
```

### `Blueprint_GetTextureSourceDiskAndMemorySize` (pure)
Gets the memory size of the texture source top mip, in bytes, and the size on disk of the asset, which may be compressed. Uses texture source, not available in runtime games. Does not cause texture source to be loaded, queries cached values. Returns zero for error.
```cpp
void Blueprint_GetTextureSourceDiskAndMemorySize(int64 & OutDiskSize,int64 & OutMemorySize)
```

### `ComputeTextureSourceChannelMinMax` (pure)
Scan the texture source pixels to compute the min & max values of the RGBA channels. Uses texture source, not available in runtime games. Causes texture source data to be loaded, is computed by scanning pixels when called. Will set Min=Max=zero and return false on failure
```cpp
bool ComputeTextureSourceChannelMinMax(FLinearColor & OutColorMin, FLinearColor & OutColorMax)
```

### `Blueprint_GetTextureSourceIdString`
Return the ID for the texture source. If the source isn't valid or editor data isn't available, returns false.
```cpp
bool Blueprint_GetTextureSourceIdString(FString& OutTextureSourceId)
```

