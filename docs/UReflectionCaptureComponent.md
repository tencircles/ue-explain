# UReflectionCaptureComponent

-> will be exported to EngineDecalClasses.h

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `ReflectionCaptureComponent.h`
**Specifiers:** `abstract, hidecategories=(Collision, Object, Physics, SceneComponent, Activation, "Components|Activation", Mobility`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ReflectionSourceType` | `EReflectionSourceType` | ReadOnly | Indicates where to get the reflection source from. |
| `Cubemap` | `TObjectPtr<class UTextureCube>` | ReadOnly | Cubemap to use for reflection if ReflectionSourceType is set to RS_SpecifiedCube |
| `SourceCubemapAngle` | `float` | ReadOnly | Angle to rotate the source cubemap when SourceType is set to SLS_SpecifiedCubema |
| `Brightness` | `float` | ReadOnly | A brightness control to scale the captured scene's reflection intensity. |
| `CaptureOffset` | `FVector` | ReadWrite | World space offset to apply before capturing. |
