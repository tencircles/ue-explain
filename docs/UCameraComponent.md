# UCameraComponent

Represents a camera viewpoint and settings, such as projection type, field of view, and post-process overrides. The default behavior for an actor used as the camera view target is to look for an attached camera component and use its location, rotation, and settings.

**Parent:** `USceneComponent`
**Module:** Camera
**Header:** `CameraComponent.h`
**Specifiers:** `HideCategories=(Mobility, Rendering, LOD`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `FieldOfView` | `float` | ReadWrite | The horizontal field of view (in degrees) in perspective mode (ignored in Orthog |
| `FirstPersonFieldOfView` | `float` | ReadWrite | The horizontal field of view (in degrees) used for primitives tagged as "IsFirst |
| `FirstPersonScale` | `float` | ReadWrite | The scale to apply to primitives tagged as "IsFirstPerson". This is used to scal |
| `OrthoWidth` | `float` | ReadWrite | The desired width (in world units) of the orthographic view (ignored in Perspect |
| `bAutoCalculateOrthoPlanes` | `bool` | ReadWrite | Automatically determine a min/max Near/Far clip plane position depending on Orth |
| `AutoPlaneShift` | `float` | ReadWrite | Manually adjusts the planes of this camera, maintaining the distance between the |
| `OrthoNearClipPlane` | `float` | ReadWrite | The near plane distance of the orthographic view (in world units) |
| `OrthoFarClipPlane` | `float` | ReadWrite | The far plane distance of the orthographic view (in world units) |
| `bUpdateOrthoPlanes` | `bool` | ReadWrite | Adjusts the near/far planes and the view origin of the current camera automatica |
| `bUseCameraHeightAsViewTarget` | `bool` | ReadWrite | If UpdateOrthoPlanes is enabled, this setting will use the cameras current heigh |
| `AspectRatio` | `float` | ReadWrite | Aspect Ratio (Width/Height) |
| `AspectRatioAxisConstraint` | `TEnumAsByte<EAspectRatioAxisConstraint>` | ReadWrite | Override for the default aspect ratio axis constraint defined on the local playe |
| `1` | `uint8 bConstrainAspectRatio :` | ReadWrite | If bConstrainAspectRatio is true, black bars will be added if the destination vi |
| `1` | `uint8 bOverrideAspectRatioAxisConstraint :` | ReadWrite | Whether to override the default aspect ratio axis constraint defined on the loca |
| `1` | `uint8 bUseFieldOfViewForLOD :` | ReadWrite | If true, account for the field of view angle when computing which level of detai |
| `Overscan` | `float` | ReadWrite | Amount to increase the view frustum by, from 0.0 for no increase to 1.0 for 100% |
| `bScaleResolutionWithOverscan` | `bool` | ReadWrite | Indicates that the resolution should be scaled by the overscan amount so that th |
| `bCropOverscan` | `bool` | ReadWrite | Indicates that the overscanned pixels should be cropped at the end of the render |
| `bDrawFrustumAllowed` | `bool` | ReadWrite | The Frustum visibility flag for draw frustum component initialization |
| `1` | `uint8 bCameraMeshHiddenInGame :` | ReadWrite | If the camera mesh is visible in game. Only relevant when running editor builds. |
| `1` | `uint8 bLockToHmd :` | ReadWrite | True if the camera's orientation and position should be locked to the HMD |
| `1` | `uint8 bUsePawnControlRotation :` | ReadWrite | If this camera component is placed on a pawn, should it use the view/control rot |
| `1` | `uint8 bEnableFirstPersonFieldOfView :` | ReadWrite | True if the first person field of view should be used for primitives tagged as " |
| `1` | `uint8 bEnableFirstPersonScale :` | ReadWrite | True if the first person scale should be used for primitives tagged as "IsFirstP |
| `ProjectionMode` | `TEnumAsByte<ECameraProjectionMode::Type>` | ReadWrite | The type of camera |
| `CameraMesh` | `TObjectPtr<class UStaticMesh>` | ReadWrite |  |
| `PostProcessBlendWeight` | `float` | ReadWrite | Indicates if PostProcessSettings should be used when using this Camera to view t |
| `PostProcessSettings` | `struct FPostProcessSettings` | ReadWrite | Post process settings to use for this camera. Don't forget to check the properti |

## Functions

### `SetFieldOfView`
```cpp
void SetFieldOfView(float InFieldOfView)
```

### `SetFirstPersonFieldOfView`
```cpp
void SetFirstPersonFieldOfView(float InFirstPersonFieldOfView)
```

### `SetFirstPersonScale`
```cpp
void SetFirstPersonScale(float InFirstPersonScale)
```

### `SetOrthoWidth`
```cpp
void SetOrthoWidth(float InOrthoWidth)
```

### `SetAutoCalculateOrthoPlanes`
```cpp
void SetAutoCalculateOrthoPlanes(bool bAutoCalculate)
```

### `SetAutoPlaneShift`
```cpp
void SetAutoPlaneShift(float InAutoPlaneShift)
```

### `SetOrthoNearClipPlane`
```cpp
void SetOrthoNearClipPlane(float InOrthoNearClipPlane)
```

### `SetOrthoFarClipPlane`
```cpp
void SetOrthoFarClipPlane(float InOrthoFarClipPlane)
```

### `SetUpdateOrthoPlanes`
```cpp
void SetUpdateOrthoPlanes(bool bInUpdateOrthoPlanes)
```

### `SetUseCameraHeightAsViewTarget`
```cpp
void SetUseCameraHeightAsViewTarget(bool bInUseCameraHeightAsViewTarget)
```

### `SetAspectRatio`
```cpp
void SetAspectRatio(float InAspectRatio)
```

### `SetAspectRatioAxisConstraint`
```cpp
void SetAspectRatioAxisConstraint(EAspectRatioAxisConstraint InAspectRatioAxisConstraint)
```

### `SetConstraintAspectRatio`
```cpp
void SetConstraintAspectRatio(bool bInConstrainAspectRatio)
```

### `SetUseFieldOfViewForLOD`
```cpp
void SetUseFieldOfViewForLOD(bool bInUseFieldOfViewForLOD)
```

### `SetOverscan`
```cpp
void SetOverscan(float InOverscan)
```

### `SetScaleResolutionWithOverscan`
Sets whether to scale the resolution by the amount of overscan so that the original view frustum remains the same resolution. Note that when enabled, increasing overscan will result in increased rendering workload, potentially decreasing performance as resolution increases
```cpp
void SetScaleResolutionWithOverscan(bool bInScaleResolutionWithOverscan)
```

### `SetCropOverscan`
Sets whether to crop the overscanned pixels at the end of the rendering pipeline, allowing the overscanned pixels to be used in post process effects that need extra pixels beyond the view frustum (e.g. lens distortion) without having to render those pixels to the screen. When bScaleResolutionWithOverscan is enabled, the cropped image will have the same resolution as the original non-overscanned image, but when disabled, the cropped image will be a lower resolution.
```cpp
void SetCropOverscan(bool bInCropOverscan)
```

### `SetEnableFirstPersonFieldOfView`
```cpp
void SetEnableFirstPersonFieldOfView(bool bInEnableFirstPersonFieldOfView)
```

### `SetEnableFirstPersonScale`
```cpp
void SetEnableFirstPersonScale(bool bInEnableFirstPersonScale)
```

### `SetProjectionMode`
```cpp
void SetProjectionMode(ECameraProjectionMode::Type InProjectionMode)
```

### `SetPostProcessBlendWeight`
```cpp
void SetPostProcessBlendWeight(float InPostProcessBlendWeight)
```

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

