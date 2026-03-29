# USceneCaptureComponent2D

Used to capture a 'snapshot' of the scene from a single plane and feed it to a render target.

**Parent:** `USceneCaptureComponent`
**Module:** Components
**Header:** `SceneCaptureComponent2D.h`
**Specifiers:** `hidecategories=(Collision, Object, Physics, SceneComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ProjectionType` | `TEnumAsByte<ECameraProjectionMode::Type>` | ReadWrite |  |
| `FOVAngle` | `float` | ReadWrite | Camera field of view (in degrees). |
| `OrthoWidth` | `float` | ReadWrite | The desired width (in world units) of the orthographic view (ignored in Perspect |
| `bAutoCalculateOrthoPlanes` | `bool` | ReadWrite | Automatically determine a min/max Near/Far clip plane position depending on Orth |
| `AutoPlaneShift` | `float` | ReadWrite | Manually adjusts the planes of this camera, maintaining the distance between the |
| `bUpdateOrthoPlanes` | `bool` | ReadWrite | Adjusts the near/far planes and the view origin of the current camera automatica |
| `bUseCameraHeightAsViewTarget` | `bool` | ReadWrite | If UpdateOrthoPlanes is enabled, this setting will use the cameras current heigh |
| `Overscan` | `float` | ReadWrite | Amount to increase the view frustum by, from 0.0 for no increase to 1.0 for 100% |
| `TextureTarget` | `TObjectPtr<class UTextureRenderTarget2D>` | ReadWrite | Output render target of the scene capture that can be read in materials. |
| `CompositeMode` | `TEnumAsByte<enum ESceneCaptureCompositeMode>` | ReadWrite | When enabled, the scene capture will composite into the render target instead of |
| `PostProcessBlendWeight` | `float` | ReadWrite | Range (0.0, 1.0) where 0 indicates no effect, 1 indicates full effect. |
| `1` | `uint32 bOverride_CustomNearClippingPlane :` | ReadWrite |  |
| `CustomNearClippingPlane` | `float` | ReadWrite | Set bOverride_CustomNearClippingPlane to true if you want to use a custom clippi |
| `bUseCustomProjectionMatrix` | `bool` | ReadWrite | Whether a custom projection matrix will be used during rendering. Use with cauti |
| `CustomProjectionMatrix` | `FMatrix` | ReadWrite | The custom projection matrix to use |
| `bEnableOrthographicTiling` | `bool` | ReadWrite | Render the scene in n frames (i.e TileCount) - Ignored in Perspective mode, work |
| `NumXTiles` | `int32` | ReadWrite | Number of X tiles to render. Ignored in Perspective mode, works only in Orthogra |
| `NumYTiles` | `int32` | ReadWrite | Number of Y tiles to render. Ignored in Perspective mode, works only in Orthogra |
| `bEnableClipPlane` | `bool` | ReadWrite | Enables a clip plane while rendering the scene capture which is useful for porta |
| `ClipPlaneBase` | `FVector` | ReadWrite | Base position for the clip plane, can be any position on the plane. |
| `ClipPlaneNormal` | `FVector` | ReadWrite | Normal for the plane. |
| `bRenderInMainRenderer` | `bool` | ReadWrite | Render scene capture as additional render passes of the main renderer rather tha |
| `1` | `uint32 bCameraCutThisFrame :` | ReadWrite | True if we did a camera cut this frame. Automatically reset to false at every ca |
| `1` | `uint32 bConsiderUnrenderedOpaquePixelAsFullyTranslucent :` | ReadWrite | Whether to only render exponential height fog on opaque pixels which were render |
| `1` | `uint32 bMainViewFamily :` | ReadWrite | Render with main view family (where bIsMainViewFamily == true) |
| `1` | `uint32 bMainViewResolution :` | ReadWrite | Render with main view resolution, ignoring the dimensions in the resource.  Enab |
| `1` | `uint32 bMainViewCamera :` | ReadWrite | Render with main view camera.  Enables Main View Family and Resolution.  Tempora |
| `1` | `uint32 bIgnoreScreenPercentage :` | ReadWrite | When rendering with main view resolution, ignore screen percentage scale and ren |
| `MainViewResolutionDivisor` | `FIntPoint` | ReadWrite | Divisor when rendering at Main View Resolution. |
| `UserSceneTextureBaseColor` | `FName` | ReadWrite | Expose BaseColor as a UserSceneTexture.  Requires "Render In Main Renderer".  En |
| ... | | | +2 more |

## Functions

### `AddOrUpdateBlendable`
Adds an Blendable (implements IBlendableInterface) to the array of Blendables (if it doesn't exist) and update the weight
```cpp
void AddOrUpdateBlendable(TScriptInterface<IBlendableInterface> InBlendableObject, float InWeight = 1.0f)
```

### `RemoveBlendable`
Removes a blendable.
```cpp
void RemoveBlendable(TScriptInterface<IBlendableInterface> InBlendableObject)
```

