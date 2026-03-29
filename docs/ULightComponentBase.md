# ULightComponentBase

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `LightComponentBase.h`
**Specifiers:** `abstract, HideCategories=(Trigger,Activation,"Components|Activation",Physics`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Intensity` | `float` | ReadOnly | Total energy that the light emits. |
| `LightColor` | `FColor` | ReadOnly | Filter color of the light. Note that this can change the light's effective inten |
| `bAffectsWorld:1` | `uint32` | ReadOnly | Whether the light can affect the world, or whether it is disabled. A disabled li |
| `CastShadows:1` | `uint32` | ReadOnly | Whether the light should cast any shadows. |
| `CastStaticShadows:1` | `uint32` | ReadOnly | Whether the light should cast shadows from static objects.  Also requires Cast S |
| `CastDynamicShadows:1` | `uint32` | ReadOnly | Whether the light should cast shadows from dynamic objects.  Also requires Cast  |
| `bAffectTranslucentLighting:1` | `uint32` | ReadOnly | Whether the light affects translucency or not.  Disabling this can save GPU time |
| `1` | `uint32 bTransmission :` | ReadOnly | Whether light from this light transmits through surfaces with subsurface scatter |
| `1` | `uint32 bCastVolumetricShadow :` | ReadOnly | Whether the light shadows volumetric fog.  Disabling this can save GPU time. |
| `1` | `uint32 bCastDeepShadow :` | ReadOnly | Whether the light should cast high quality hair-strands self-shadowing. When thi |
| `CastRaytracedShadow` | `TEnumAsByte<ECastRayTracedShadow::Type>` | ReadOnly |  |
| `1` | `uint32 bAffectReflection :` | ReadOnly | Whether the light affects objects in reflections, when ray-traced reflection is  |
| `1` | `uint32 bAffectGlobalIllumination :` | ReadOnly | Whether the light affects global illumination, when ray-traced global illuminati |
| `DeepShadowLayerDistribution` | `float` | ReadOnly | Change the deep shadow layers distribution 0:linear distribution (uniform layer  |
| `IndirectLightingIntensity` | `float` | ReadOnly | Scales the indirect lighting contribution from this light. A value of 0 disables |
| `VolumetricScatteringIntensity` | `float` | ReadOnly | Intensity of the volumetric scattering from this light.  This scales Intensity a |
| `SamplesPerPixel` | `int` | ReadOnly | Samples per pixel for ray tracing |
