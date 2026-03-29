# ULocalFogVolumeComponent

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `LocalFogVolumeComponent.h`
**Specifiers:** `ClassGroup = Rendering, collapsecategories, hidecategories = (Object, Mobility, Activation, "Components|Activation"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `RadialFogExtinction` | `float` | ReadOnly | The density of the radial fog representing its extinction coefficient at the cen |
| `HeightFogExtinction` | `float` | ReadOnly | The density of the radial fog representing its extinction coefficient at height  |
| `HeightFogFalloff` | `float` | ReadOnly | Controls how the density decreases as height increases. Smaller values make the  |
| `HeightFogOffset` | `float` | ReadOnly | Height offset, relative to the actor Z position. |
| `FogPhaseG` | `float` | ReadOnly | Controls the phase `G` parameter, describing the directionality of the scatterin |
| `FogAlbedo` | `FLinearColor` | ReadOnly | Controls the albedo of this fog volume. |
| `FogEmissive` | `FLinearColor` | ReadOnly | Controls the emissive color of this fog volume. |
| `FogSortPriority` | `int32` | ReadOnly | The priority can be used as a way to override the sorting by distance. A lower v |
