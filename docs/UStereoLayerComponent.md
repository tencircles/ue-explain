# UStereoLayerComponent

A geometry layer within the stereo rendered viewport.

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `StereoLayerComponent.h`
**Specifiers:** `ClassGroup="HeadMountedDisplay", hidecategories=(Object,LOD,Lighting,TextureStreaming`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bLiveTexture:1` | `uint32` | ReadWrite | True if the stereo layer texture needs to update itself every frame(scene captur |
| `1` | `uint32 bSupportsDepth :` | ReadWrite | True if the stereo layer needs to support depth intersections with the scene geo |
| `bNoAlphaChannel:1` | `uint32` | ReadWrite | True if the texture should not use its own alpha channel (1.0 will be substitute |
| `Texture` | `TObjectPtr<class UTexture>` | ReadOnly | Texture displayed on the stereo layer (if stereoscopic textures are supported on |
| `LeftTexture` | `TObjectPtr<class UTexture>` | ReadOnly | Texture displayed on the stereo layer for left eye, if stereoscopic textures are |
| `1` | `uint32 bQuadPreserveTextureRatio :` | ReadWrite | True if the quad should internally set it's Y value based on the set texture's d |
| `AdditionalFlags` | `TArray<FName>` | ReadOnly | Additional flags not included in IStereoLayers::ELayerFlags |
| `QuadSize` | `FVector2D` | ReadOnly | Size of the rendered stereo layer quad |
| `UVRect` | `FBox2D` | ReadOnly | UV coordinates mapped to the quad face |
| `StereoLayerType` | `TEnumAsByte<enum EStereoLayerType>` | ReadOnly | Specifies how and where the quad is rendered to the screen |
| `Shape` | `TObjectPtr<UStereoLayerShape>` | ReadOnly | Specifies which shape of layer it is.  Note that some shapes will be supported o |
| `Priority` | `int32` | ReadOnly | Render priority among all stereo layers, higher priority render on top of lower  |

## Functions

### `GetTexture`
@return the texture mapped to the stereo layer.
```cpp
UTexture* GetTexture()
```

### `GetLeftTexture`
@return the texture mapped to the stereo layer for left eye, if stereoscopic layer textures are supported on the platform.
```cpp
UTexture* GetLeftTexture()
```

### `GetQuadSize`
@return the height and width of the rendered quad
```cpp
FVector2D GetQuadSize()
```

### `GetUVRect`
@return the UV coordinates mapped to the quad face
```cpp
FBox2D GetUVRect()
```

### `GetPriority`
@return the render priority
```cpp
int32 GetPriority()
```

