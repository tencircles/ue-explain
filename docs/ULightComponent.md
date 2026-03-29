# ULightComponent

**Parent:** `ULightComponentBase`
**Module:** Components
**Header:** `LightComponent.h`
**Specifiers:** `abstract, HideCategories=(Trigger,Activation,"Components|Activation",Physics`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Temperature` | `float` | ReadOnly | Color temperature in Kelvin of the blackbody illuminant. White (D65) is 6500K. |
| `1` | `uint32 bUseTemperature :` | ReadOnly | false: use white (D65) as illuminant. |
| `SpecularScale` | `float` | ReadOnly | Multiplier on specular highlights. Use only with great care! Any value besides 1 |
| `DiffuseScale` | `float` | ReadOnly | Multiplier on diffuse lighting. Use only with great care! Any value besides 1 is |
| `ShadowResolutionScale` | `float` | ReadOnly | Scales the resolution of shadowmaps used to shadow this light.  By default shado |
| `ShadowBias` | `float` | ReadOnly | Controls how accurate self shadowing of whole scene shadows from this light are. |
| `ShadowSlopeBias` | `float` | ReadOnly | Controls how accurate self shadowing of whole scene shadows from this light are. |
| `ShadowSharpen` | `float` | ReadOnly | Amount to sharpen shadow filtering |
| `ContactShadowLength` | `float` | ReadWrite | Length of screen space ray trace for sharp contact shadows. Zero is disabled. |
| `1` | `uint32 ContactShadowLengthInWS :` | ReadWrite | Where Length of screen space ray trace for sharp contact shadows is in world spa |
| `ContactShadowCastingIntensity` | `float` | ReadWrite | Intensity of the shadows cast by primitives with "cast contact shadow" enabled.  |
| `ContactShadowNonCastingIntensity` | `float` | ReadWrite | Intensity of the shadows cast by primitives with "cast contact shadow" disabled. |
| `CastTranslucentShadows:1` | `uint32` | ReadOnly | Whether the light is allowed to cast dynamic shadows from translucency. |
| `bCastShadowsFromCinematicObjectsOnly:1` | `uint32` | ReadOnly | Whether the light should only cast shadows from components marked as bCastCinema |
| `1` | `uint32 bForceCachedShadowsForMovablePrimitives :` | ReadOnly | Enables cached shadows for movable primitives for this light even if r.shadow.ca |
| `1` | `uint32 bAllowMegaLights :` | ReadOnly | Whether to allow this light to use MegaLights, if it is enabled in the project s |
| `MegaLightsShadowMethod` | `TEnumAsByte<EMegaLightsShadowMethod::Type>` | ReadOnly | Selects which shadowing method should MegaLights use for this light. RayTracing  |
| `LightingChannels` | `FLightingChannels` | ReadOnly | Channels that this light should affect. These channels only apply to opaque mate |
| `LightFunctionMaterial` | `TObjectPtr<class UMaterialInterface>` | ReadOnly | The light function material to be applied to this light. Note that only non-ligh |
| `LightFunctionScale` | `FVector` | ReadOnly | Scales the light function projection.  X and Y scale in the directions perpendic |
| `IESTexture` | `TObjectPtr<class UTextureLightProfile>` | ReadOnly | IES texture (light profiles from real world measured data) |
| `1` | `uint32 bUseIESBrightness :` | ReadOnly | true: take light brightness from IES profile, false: use the light brightness -  |
| `IESBrightnessScale` | `float` | ReadOnly | Global scale for IES brightness contribution. Only available when "Use IES Brigh |
| `LightFunctionFadeDistance` | `float` | ReadOnly | Distance at which the light function should be completely faded to DisabledBrigh |
| `DisabledBrightness` | `float` | ReadOnly | Brightness factor applied to the light when the light function is specified but  |
| `bEnableLightShaftBloom:1` | `uint32` | ReadOnly | Whether to render light shaft bloom from this light. For directional lights, the |
| `BloomScale` | `float` | ReadOnly | Scales the additive color. |
| `BloomThreshold` | `float` | ReadOnly | Scene color must be larger than this to create bloom in the light shafts. |
| `BloomMaxBrightness` | `float` | ReadOnly | After exposure is applied, scene color brightness larger than BloomMaxBrightness |
| `BloomTint` | `FColor` | ReadOnly | Multiplies against scene color to create the bloom color. |
| ... | | | +2 more |
