# USceneCaptureComponentCube

Used to capture a 'snapshot' of the scene from a 6 planes and feed it to a render target.

**Parent:** `USceneCaptureComponent`
**Module:** Components
**Header:** `SceneCaptureComponentCube.h`
**Specifiers:** `hidecategories = (Collision, Object, Physics, SceneComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TextureTarget` | `TObjectPtr<class UTextureRenderTargetCube>` | ReadWrite | Temporary render target that can be used by the editor. |
| `bCaptureRotation` | `bool` | ReadWrite | Preserve the rotation of the actor when updating the capture. The default behavi |
| `PostProcessBlendWeight` | `float` | ReadWrite | Range (0.0, 1.0) where 0 indicates no effect, 1 indicates full effect. |
