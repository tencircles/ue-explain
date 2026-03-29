# UCameraShakeSourceComponent

**Parent:** `USceneComponent`
**Module:** Camera
**Header:** `CameraShakeSourceComponent.h`
**Specifiers:** `Blueprintable, meta = (BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Attenuation` | `ECameraShakeAttenuation` | ReadWrite | The attenuation profile for how camera shakes' intensity falls off with distance |
| `InnerAttenuationRadius` | `float` | ReadWrite | Under this distance from the source, the camera shakes are at full intensity |
| `OuterAttenuationRadius` | `float` | ReadWrite | Outside of this distance from the source, the camera shakes don't apply at all |
| `CameraShake` | `TSubclassOf<UCameraShakeBase>` | ReadWrite | The camera shake class to use for this camera shake source actor |
| `bAutoStart` | `bool` | ReadWrite | Whether to auto start when created |
