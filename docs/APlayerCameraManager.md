# APlayerCameraManager

~============================================================================= A PlayerCameraManager is responsible for managing the camera for a particular player. It defines the final view properties used by other systems (e.g. the renderer), meaning you can think of it as your virtual eyeball in the world. It can compute the final camera properties directly, or it can arbitrate/blend between other objects or actors that influence the camera (e.g. blending from one CameraActor to another). The PlayerCameraManagers primary external responsibility is to reliably respond to various Get*() functions, such as GetCameraViewPoint. Most everything else is implementation detail and overrideable by user projects. By default, a PlayerCameraManager maintains a "view target", which is the primary actor the camera is associated with. It can also apply various "post" effects to the final view state, such as camera animations, shakes, post-process effects or special effects such as dirt on the lens. @see https://docs.unrealengine.com/latest/INT/Gameplay/Framework/Camera

**Parent:** `AActor`
**Module:** Camera
**Header:** `PlayerCameraManager.h`
**Specifiers:** `notplaceable, transient, BlueprintType, Blueprintable, Config=Engine, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TransformComponent` | `TObjectPtr<class USceneComponent>` | ReadOnly | Dummy component we can use to attach things to the camera. |
| `DefaultFOV` | `float` | ReadWrite | FOV to use by default. |
| `DefaultOrthoWidth` | `float` | ReadWrite | The default desired width (in world units) of the orthographic view (ignored in  |
| `DefaultAspectRatio` | `float` | ReadWrite | Default aspect ratio. Most of the time the value from a camera component will be |
| `DefaultModifiers` | `TArray< TSubclassOf<UCameraModifier> >` | ReadOnly | List of modifiers to create by default for this camera |
| `FreeCamDistance` | `float` | ReadWrite | Distance to place free camera from view target (used in certain CameraStyles) |
| `FreeCamOffset` | `FVector` | ReadWrite | Offset to Z free camera position (used in certain CameraStyles) |
| `ViewTargetOffset` | `FVector` | ReadWrite | Offset to view target (used in certain CameraStyles) |
| `1` | `uint32 bIsOrthographic :` | ReadWrite | True when this camera should use an orthographic perspective instead of FOV |
| `1` | `uint32 bAutoCalculateOrthoPlanes :` | ReadWrite | True when this camera should automatically calculated the Near+Far planes |
| `AutoPlaneShift` | `float` | ReadWrite | Manually adjusts the planes of this camera, maintaining the distance between the |
| `1` | `uint32 bUpdateOrthoPlanes :` | ReadWrite | Adjusts the near/far planes and the view origin of the current camera automatica |
| `1` | `uint32 bUseCameraHeightAsViewTarget :` | ReadWrite | If UpdateOrthoPlanes is enabled, this setting will use the cameras current heigh |
| `1` | `uint32 bDefaultConstrainAspectRatio :` | ReadWrite | True if black bars should be added if the destination view has a different aspec |
| `1` | `uint32 bClientSimulatingViewTarget :` | ReadWrite | True if clients are handling setting their own viewtarget and the server should  |
| `1` | `uint32 bUseClientSideCameraUpdates :` | ReadOnly | True if server will use camera positions replicated from the client instead of c |
| `1` | `uint32 bGameCameraCutThisFrame :` | ReadOnly | True if we did a camera cut this frame. Automatically reset to false every frame |
| `ViewPitchMin` | `float` | ReadWrite | Minimum view pitch, in degrees. |
| `ViewPitchMax` | `float` | ReadWrite | Maximum view pitch, in degrees. |
| `ViewYawMin` | `float` | ReadWrite | Minimum view yaw, in degrees. |
| `ViewYawMax` | `float` | ReadWrite | Maximum view yaw, in degrees. |
| `ViewRollMin` | `float` | ReadWrite | Minimum view roll, in degrees. |
| `ViewRollMax` | `float` | ReadWrite | Maximum view roll, in degrees. |

## Functions

### `SetGameCameraCutThisFrame`
Sets the bGameCameraCutThisFrame flag to true (indicating we did a camera cut this frame; useful for game code to call, e.g., when performing a teleport that should be seamless)
```cpp
void SetGameCameraCutThisFrame()
```

