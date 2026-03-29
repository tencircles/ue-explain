# UVolumetricCloudComponent

A component that represents a participating media material around a planet, e.g. clouds.

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `VolumetricCloudComponent.h`
**Specifiers:** `ClassGroup = Rendering, collapsecategories, hidecategories = (Object, Mobility, Activation, "Components|Activation"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `LayerBottomAltitude` | `float` | ReadOnly | The altitude at which the cloud layer starts. (kilometers above the ground) |
| `LayerHeight` | `float` | ReadOnly | The height of the the cloud layer. (kilometers above the layer bottom altitude) |
| `TracingStartMaxDistance` | `float` | ReadOnly | The maximum distance of the volumetric surface, i.e. cloud layer upper and lower |
| `TracingStartDistanceFromCamera` | `float` | ReadOnly | The distance from which the tracing will start. This is useful when the camera f |
| `TracingMaxDistanceMode` | `EVolumetricCloudTracingMaxDistanceMode` | ReadOnly | Mode to select how the tracing max distance should be interpreted. DistanceFromP |
| `TracingMaxDistance` | `float` | ReadOnly | The maximum distance that will be traced inside the cloud layer. (kilometers) |
| `PlanetRadius` | `float` | ReadOnly | The planet radius used when there is not SkyAtmosphere component present in the  |
| `GroundAlbedo` | `FColor` | ReadOnly | The ground albedo used to light the cloud from below with respect to the sun lig |
| `Material` | `TObjectPtr<UMaterialInterface>` | ReadOnly | The material describing the cloud volume. It must be a Volume domain material. |
| `1` | `uint32 bUsePerSampleAtmosphericLightTransmittance :` | ReadOnly | Whether to apply atmosphere transmittance per sample, instead of using the light |
| `SkyLightCloudBottomOcclusion` | `float` | ReadOnly | Occlude the sky light contribution at the bottom of the cloud layer. This is a f |
| `ViewSampleCountScale` | `float` | ReadOnly | Scale the tracing sample count in primary views. Quality level scalability CVARs |
| `ReflectionViewSampleCountScaleValue` | `float` | ReadOnly | Scale the tracing sample count in reflection views. Quality level scalability CV |
| `ShadowViewSampleCountScale` | `float` | ReadOnly | Scale the shadow tracing sample count in primary views, only used with Advanced  |
| `ShadowReflectionViewSampleCountScaleValue` | `float` | ReadOnly | Scale the shadow tracing sample count in reflection views, only used with Advanc |
| `ShadowTracingDistance` | `float` | ReadOnly | The shadow tracing distance in kilometers, only used with Advanced Output ray ma |
| `StopTracingTransmittanceThreshold` | `float` | ReadOnly | When the mean transmittance is below this threshold, we stop tracing. This is a  |
| `AerialPespectiveRayleighScatteringStartDistance` | `float` | ReadOnly | Specify the aerial perspective start distance on cloud for Rayleigh scattering o |
| `AerialPespectiveRayleighScatteringFadeDistance` | `float` | ReadOnly | Specify the distance over which the Rayleigh scattering will linearly ramp up to |
| `AerialPespectiveMieScatteringStartDistance` | `float` | ReadOnly | Specify the aerial perspective start distance on cloud for Mie scattering only.  |
| `AerialPespectiveMieScatteringFadeDistance` | `float` | ReadOnly | Specify the distance over which the Rayleigh scattering will linearly ramp up to |
| `1` | `uint8 bHoldout :` | ReadOnly | If this is True, this primitive will render black with an alpha of 0, but all se |
| `1` | `uint8 bRenderInMainPass :` | ReadOnly | If true, this component will be rendered in the main pass (basepass, transparenc |
