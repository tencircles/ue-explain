# USkyAtmosphereComponent

A component that represents a planet atmosphere material and simulates sky and light scattering within it. @see https://docs.unrealengine.com/en-US/Engine/Actors/FogEffects/SkyAtmosphere/index.html

**Parent:** `USceneComponent`
**Module:** Components
**Header:** `SkyAtmosphereComponent.h`
**Specifiers:** `ClassGroup = Rendering, collapsecategories, hidecategories = (Object, Mobility, Activation, "Components|Activation"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TransformMode` | `ESkyAtmosphereTransformMode` | ReadOnly | The ground albedo that will tint the atmosphere when the sun light will bounce o |
| `BottomRadius` | `float` | ReadOnly | The radius in kilometers from the center of the planet to the ground level. |
| `GroundAlbedo` | `FColor` | ReadOnly | The ground albedo that will tint the atmosphere when the sun light will bounce o |
| `AtmosphereHeight` | `float` | ReadOnly | The height of the atmosphere layer above the ground in kilometers. |
| `MultiScatteringFactor` | `float` | ReadOnly | Factor applied to multiple scattering only (after the sun light has bounced arou |
| `TraceSampleCountScale` | `float` | ReadOnly | Scale the atmosphere tracing sample count. Quality level scalability The sample  |
| `RayleighScatteringScale` | `float` | ReadOnly | Rayleigh scattering coefficient scale. |
| `RayleighScattering` | `FLinearColor` | ReadOnly | The Rayleigh scattering coefficients resulting from molecules in the air at an a |
| `RayleighExponentialDistribution` | `float` | ReadOnly | The altitude in kilometer at which Rayleigh scattering effect is reduced to 40%. |
| `MieScatteringScale` | `float` | ReadOnly | Mie scattering coefficient scale. |
| `MieScattering` | `FLinearColor` | ReadOnly | The Mie scattering coefficients resulting from particles in the air at an altitu |
| `MieAbsorptionScale` | `float` | ReadOnly | Mie absorption coefficient scale. |
| `MieAbsorption` | `FLinearColor` | ReadOnly | The Mie absorption coefficients resulting from particles in the air at an altitu |
| `MieAnisotropy` | `float` | ReadOnly | A value of 0 mean light is uniformly scattered. A value closer to 1 means lights |
| `MieExponentialDistribution` | `float` | ReadOnly | The altitude in kilometer at which Mie effects are reduced to 40%. |
| `OtherAbsorptionScale` | `float` | ReadOnly | Absorption coefficients for another atmosphere layer. Density increase from 0 to |
| `OtherAbsorption` | `FLinearColor` | ReadOnly | Absorption coefficients for another atmosphere layer. Density increase from 0 to |
| `OtherTentDistribution` | `FTentDistribution` | ReadOnly | Represents the altitude based tent distribution of absorption particles in the a |
| `SkyLuminanceFactor` | `FLinearColor` | ReadOnly | Scales the luminance of pixels representing the sky. This will impact the captur |
| `AerialPespectiveViewDistanceScale` | `float` | ReadOnly | Makes the aerial perspective look thicker by scaling distances from view to surf |
| `HeightFogContribution` | `float` | ReadOnly | Scale the sky and atmosphere lights contribution to the height fog when SupportS |
| `TransmittanceMinLightElevationAngle` | `float` | ReadOnly | The minimum elevation angle in degree that should be used to evaluate the sun tr |
| `AerialPerspectiveStartDepth` | `float` | ReadOnly | The distance (kilometers) at which we start evaluating the aerial perspective. H |
| `1` | `uint8 bHoldout :` | ReadOnly | If this is True, this primitive will render black with an alpha of 0, but all se |
| `1` | `uint8 bRenderInMainPass :` | ReadOnly | If true, this component will be rendered in the main pass (basepass, transparenc |
