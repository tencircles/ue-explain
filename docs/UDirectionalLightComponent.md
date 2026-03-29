# UDirectionalLightComponent

A light component that has parallel rays. Will provide a uniform lighting across any affected surface (eg. The Sun). This will affect all objects in the defined light-mass importance volume.

**Parent:** `ULightComponent`
**Module:** Components
**Header:** `DirectionalLightComponent.h`
**Specifiers:** `Blueprintable, ClassGroup=Lights, hidecategories=(Object, LightProfiles`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ShadowCascadeBiasDistribution` | `float` | ReadOnly | Controls the depth bias scaling across cascades. This allows to mitigage the sha |
| `bEnableLightShaftOcclusion:1` | `uint32` | ReadOnly | Whether to occlude fog and atmosphere inscattering with screenspace blurred occl |
| `OcclusionMaskDarkness` | `float` | ReadOnly | Controls how dark the occlusion masking is, a value of 1 results in no darkening |
| `OcclusionDepthRange` | `float` | ReadOnly | Everything closer to the camera than this distance will occlude light shafts. |
| `LightShaftOverrideDirection` | `FVector` | ReadOnly | Can be used to make light shafts come from somewhere other than the light's actu |
| `DynamicShadowDistanceMovableLight` | `float` | ReadOnly | How far Cascaded Shadow Map dynamic shadows will cover for a movable light, meas |
| `DynamicShadowDistanceStationaryLight` | `float` | ReadOnly | How far Cascaded Shadow Map dynamic shadows will cover for a stationary light, m |
| `DynamicShadowCascades` | `int32` | ReadOnly | Number of cascades to split the view frustum into for the whole scene dynamic sh |
| `CascadeDistributionExponent` | `float` | ReadOnly | Controls whether the cascades are distributed closer to the camera (larger expon |
| `CascadeTransitionFraction` | `float` | ReadOnly | Proportion of the fade region between cascades. Pixels within the fade region of |
| `ShadowDistanceFadeoutFraction` | `float` | ReadOnly | Controls the size of the fade out region at the far extent of the dynamic shadow |
| `1` | `uint32 bUseInsetShadowsForMovableObjects :` | ReadOnly | Stationary lights only: Whether to use per-object inset shadows for movable comp |
| `FarShadowCascadeCount` | `int32` | ReadOnly | 0: no Far Shadow Cascades, otherwise the number of cascades between DynamicShado |
| `FarShadowDistance` | `float` | ReadOnly | Distance at which the far shadow cascade should end.  Far shadows will cover the |
| `DistanceFieldShadowDistance` | `float` | ReadOnly | Distance at which the ray traced shadow cascade should end.  Distance field shad |
| `ForwardShadingPriority` | `int32` | ReadOnly | Forward lighting priority for the single directional light that will be used for |
| `LightSourceAngle` | `float` | ReadOnly | Angle subtended by light source in degrees (also known as angular diameter). Def |
| `LightSourceSoftAngle` | `float` | ReadOnly | Angle subtended by soft light source in degrees. |
| `ShadowSourceAngleFactor` | `float` | ReadOnly | Shadow source angle factor, relative to the light source angle. Defaults to 1.0  |
| `TraceDistance` | `float` | ReadOnly | Determines how far shadows can be cast, in world units.  Larger values increase  |
| `1` | `uint32 bAtmosphereSunLight :` | ReadOnly | Whether the directional light can interact with the atmosphere, cloud and genera |
| `AtmosphereSunLightIndex` | `int32` | ReadOnly | Two atmosphere lights are supported. For instance: a sun and a moon, or two suns |
| `AtmosphereSunDiskColorScale` | `FLinearColor` | ReadOnly | A color multiplied with the sun disk luminance. |
| `1` | `uint32 bPerPixelAtmosphereTransmittance :` | ReadOnly | Whether to apply atmosphere transmittance per pixel on opaque meshes, instead of |
| `1` | `uint32 bCastShadowsOnClouds :` | ReadOnly | Whether the light should cast any shadows from opaque meshes onto clouds. This i |
| `1` | `uint32 bCastShadowsOnAtmosphere :` | ReadOnly | Whether the light should cast any shadows from opaque meshes onto the atmosphere |
| `1` | `uint32 bCastCloudShadows :` | ReadOnly | Whether the light should cast any shadows from clouds onto the atmosphere and ot |
| `CloudShadowStrength` | `float` | ReadOnly | The overall strength of the cloud shadow, higher value will block more light. |
| `CloudShadowOnAtmosphereStrength` | `float` | ReadOnly | The strength of the shadow on atmosphere. Disabled when 0. |
| `CloudShadowOnSurfaceStrength` | `float` | ReadOnly | The strength of the shadow on opaque and transparent meshes. Disabled when 0. |
| ... | | | +8 more |
