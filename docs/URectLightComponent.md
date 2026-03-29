# URectLightComponent

A light component which emits light from a rectangle.

**Parent:** `ULocalLightComponent`
**Module:** Components
**Header:** `RectLightComponent.h`
**Specifiers:** `Blueprintable, ClassGroup=(Lights`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SourceWidth` | `float` | ReadOnly | Width of light source rect. Note that light sources shapes which intersect shado |
| `SourceHeight` | `float` | ReadOnly | Height of light source rect. Note that light sources shapes which intersect shad |
| `BarnDoorAngle` | `float` | ReadOnly | Angle of barn door attached to the light source rect. |
| `BarnDoorLength` | `float` | ReadOnly | Length of barn door attached to the light source rect. |
| `LightFunctionConeAngle` | `float` | ReadOnly | Aperture of cone angle for the perspective projection of the light function mate |
| `SourceTexture` | `TObjectPtr<class UTexture>` | ReadOnly | Texture mapped to the light source rectangle |
