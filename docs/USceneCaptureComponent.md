# USceneCaptureComponent

-> will be exported to EngineDecalClasses.h

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `SceneCaptureComponent.h`
**Specifiers:** `abstract, hidecategories=(Collision, Object, Physics, SceneComponent, Mobility`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `PrimitiveRenderMode` | `ESceneCapturePrimitiveRenderMode` | ReadWrite | Controls what primitives get rendered into the scene capture. |
| `1` | `uint8 bCaptureEveryFrame :` | ReadWrite | Whether to update the capture's contents every frame.  If disabled, the componen |
| `1` | `uint8 bCaptureOnMovement :` | ReadWrite | Whether to update the capture's contents on movement.  Disable if you are going  |
| `1` | `uint8 bCaptureGpuNextRender :` | ReadWrite | Capture a GPU frame for this scene capture, next time it renders (capture progra |
| `1` | `uint8 bDumpGpuNextRender :` | ReadWrite | Run DumpGPU for this scene capture, next time it renders. |
| `bAlwaysPersistRenderingState` | `bool` | ReadWrite | Whether to persist the rendering state even if bCaptureEveryFrame==false.  This  |
| `HiddenActors` | `TArray<TObjectPtr<AActor>>` | ReadWrite | The actors to hide in the scene capture. |
| `ShowOnlyActors` | `TArray<TObjectPtr<AActor>>` | ReadWrite | The only actors to be rendered by this scene capture, if PrimitiveRenderMode is  |
| `MaxViewDistanceOverride` | `float` | ReadWrite | if > 0, sets a maximum render distance override.  Can be used to cull distant ob |
| `CaptureSortPriority` | `int32` | ReadOnly | Capture priority within the frame to sort scene capture on GPU to resolve interd |
| `bUseRayTracingIfEnabled` | `bool` | ReadWrite | Whether to use ray tracing for this capture. Ray Tracing must be enabled in the  |
