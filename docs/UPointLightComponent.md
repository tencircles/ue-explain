# UPointLightComponent

A light component which emits light from a single point equally in all directions.

**Parent:** `ULocalLightComponent`
**Module:** Components
**Header:** `PointLightComponent.h`
**Specifiers:** `Blueprintable, ClassGroup=(Lights,Common`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bUseInverseSquaredFalloff:1` | `uint32` | ReadOnly | Whether to use physically based inverse squared distance falloff, where Attenuat |
| `LightFalloffExponent` | `float` | ReadOnly | Controls the radial falloff of the light when UseInverseSquaredFalloff is disabl |
| `SourceRadius` | `float` | ReadOnly | Radius of light source shape. Note that light sources shapes which intersect sha |
| `SoftSourceRadius` | `float` | ReadOnly | Soft radius of light source shape. Note that light sources shapes which intersec |
| `SourceLength` | `float` | ReadOnly | Length of light source shape. Note that light sources shapes which intersect sha |
