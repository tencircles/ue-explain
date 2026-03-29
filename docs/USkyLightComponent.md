# USkyLightComponent

**Parent:** `ULightComponentBase`
**Module:** Components
**Header:** `SkyLightComponent.h`
**Specifiers:** `Blueprintable, ClassGroup=Lights, HideCategories=(Trigger,Activation,"Components|Activation",Physics`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bRealTimeCapture` | `bool` | ReadOnly | When enabled, the sky will be captured and convolved to achieve dynamic diffuse  |
| `SourceType` | `TEnumAsByte<enum ESkyLightSourceType>` | ReadOnly | Indicates where to get the light contribution from. |
| `Cubemap` | `TObjectPtr<class UTextureCube>` | ReadOnly | Cubemap to use for sky lighting if SourceType is set to SLS_SpecifiedCubemap. |
| `SourceCubemapAngle` | `float` | ReadOnly | Angle to rotate the source cubemap when SourceType is set to SLS_SpecifiedCubema |
| `CubemapResolution` | `int32` | ReadOnly | Maximum resolution for the very top processed cubemap mip. Must be a power of 2. |
| `SkyDistanceThreshold` | `float` | ReadOnly | Distance from the sky light at which any geometry should be treated as part of t |
| `bCaptureEmissiveOnly` | `bool` | ReadOnly | Only capture emissive materials. Skips all lighting making the capture cheaper.  |
| `bLowerHemisphereIsBlack` | `bool` | ReadOnly | Whether all distant lighting from the lower hemisphere should be set to LowerHem |
| `LowerHemisphereColor` | `FLinearColor` | ReadOnly |  |
| `OcclusionMaxDistance` | `float` | ReadOnly | Max distance that the occlusion of one point will affect another. Higher values  |
| `Contrast` | `float` | ReadOnly | Contrast S-curve applied to the computed AO.  A value of 0 means no contrast inc |
| `OcclusionExponent` | `float` | ReadOnly | Exponent applied to the computed AO.  Values lower than 1 brighten occlusion ove |
| `MinOcclusion` | `float` | ReadOnly | Controls the darkest that a fully occluded area can get.  This tends to destroy  |
| `OcclusionTint` | `FColor` | ReadOnly | Tint color on occluded areas, artistic control. |
| `1` | `uint32 bCloudAmbientOcclusion :` | ReadOnly | Whether the cloud should occlude sky contribution within the atmosphere (progres |
| `CloudAmbientOcclusionStrength` | `float` | ReadOnly | The strength of the ambient occlusion, higher value will block more light. |
| `CloudAmbientOcclusionExtent` | `float` | ReadOnly | The world space radius of the cloud ambient occlusion map around the camera in k |
| `CloudAmbientOcclusionMapResolutionScale` | `float` | ReadOnly | Scale the cloud ambient occlusion map resolution, base resolution is 512. The re |
| `CloudAmbientOcclusionApertureScale` | `float` | ReadOnly | Controls the cone aperture angle over which the sky occlusion due to volumetric  |
| `OcclusionCombineMode` | `TEnumAsByte<enum EOcclusionCombineMode>` | ReadOnly | Controls how occlusion from Distance Field Ambient Occlusion is combined with Sc |
