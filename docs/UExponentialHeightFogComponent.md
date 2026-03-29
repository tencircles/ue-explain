# UExponentialHeightFogComponent

Used to create fogging effects such as clouds but with a density that is related to the height of the fog.

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `ExponentialHeightFogComponent.h`
**Specifiers:** `ClassGroup=Rendering, collapsecategories, hidecategories=(Object, Mobility`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `FogDensity` | `float` | ReadOnly | Global density factor. |
| `FogHeightFalloff` | `float` | ReadOnly | Height density factor, controls how the density increases as height decreases. S |
| `SecondFogData` | `FExponentialHeightFogData` | ReadOnly | Settings for the second fog. Setting the density of this to 0 means it doesn't h |
| `FogInscatteringLuminance` | `FLinearColor` | ReadOnly | Note: when r.SupportExpFogMatchesVolumetricFog = 1, this value is ignored and th |
| `SkyAtmosphereAmbientContributionColorScale` | `FLinearColor` | ReadOnly | Color used to modulate the SkyAtmosphere component contribution to the non direc |
| `InscatteringColorCubemap` | `TObjectPtr<class UTextureCube>` | ReadOnly | Cubemap that can be specified for fog color, which is useful to make distant, he |
| `InscatteringColorCubemapAngle` | `float` | ReadOnly | Angle to rotate the InscatteringColorCubemap around the Z axis. |
| `InscatteringTextureTint` | `FLinearColor` | ReadOnly | Tint color used when InscatteringColorCubemap is specified, for quick edits with |
| `FullyDirectionalInscatteringColorDistance` | `float` | ReadOnly | Distance at which InscatteringColorCubemap should be used directly for the Insca |
| `NonDirectionalInscatteringColorDistance` | `float` | ReadOnly | Distance at which only the average color of InscatteringColorCubemap should be u |
| `DirectionalInscatteringExponent` | `float` | ReadOnly | Controls the size of the directional inscattering cone, which is used to approxi |
| `DirectionalInscatteringStartDistance` | `float` | ReadOnly | Controls the start distance from the viewer of the directional inscattering, whi |
| `DirectionalInscatteringLuminance` | `FLinearColor` | ReadOnly | Controls the color of the directional inscattering, which is used to approximate |
| `FogMaxOpacity` | `float` | ReadOnly | Maximum opacity of the fog. A value of 1 means the fog can become fully opaque a |
| `StartDistance` | `float` | ReadOnly | Distance from the camera that the fog will start, in world units. |
| `EndDistance` | `float` | ReadOnly | Distance from the camera, on the horizontal XY plane, that the fog will end inte |
| `FogCutoffDistance` | `float` | ReadOnly | Scene elements past this distance will not have fog applied.  This is useful for |
| `bEnableVolumetricFog` | `bool` | ReadOnly | Whether to enable Volumetric fog.  Scalability settings control the resolution o |
| `VolumetricFogScatteringDistribution` | `float` | ReadOnly | Controls the scattering phase function - how much incoming light scatters in var |
| `VolumetricFogAlbedo` | `FColor` | ReadOnly | The height fog particle reflectiveness used by volumetric fog. Water particles i |
| `VolumetricFogEmissive` | `FLinearColor` | ReadOnly | Light emitted by height fog.  This is a density so more light is emitted the fur |
| `VolumetricFogExtinctionScale` | `float` | ReadOnly | Scales the height fog particle extinction amount used by volumetric fog.  Values |
| `VolumetricFogDistance` | `float` | ReadOnly | Distance over which volumetric fog should be computed, after the start distance. |
| `VolumetricFogStartDistance` | `float` | ReadOnly | Distance from the camera that the volumetric fog will start, in world units. |
| `VolumetricFogNearFadeInDistance` | `float` | ReadOnly | Distance over which volumetric fog will fade in from the start distance. |
| `VolumetricFogStaticLightingScatteringIntensity` | `float` | ReadOnly |  |
| `bOverrideLightColorsWithFogInscatteringColors` | `bool` | ReadOnly | Whether to use FogInscatteringColor for the Sky Light volumetric scattering colo |
| `1` | `uint8 bHoldout :` | ReadOnly | If this is True, this primitive will render black with an alpha of 0, but all se |
| `1` | `uint8 bRenderInMainPass :` | ReadOnly | If true, this component will be rendered in the main pass (basepass, transparenc |
