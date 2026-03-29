# ULocalLightComponent

A light component which emits light from a single point equally in all directions.

**Parent:** `ULightComponent`
**Module:** Components
**Header:** `LocalLightComponent.h`
**Specifiers:** `abstract, ClassGroup=(Lights,Common`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `IntensityUnits` | `ELightUnits` | ReadOnly | Units used for the intensity. The peak luminous intensity is measured in candela |
| `InverseExposureBlend` | `float` | ReadOnly | Blend Factor used to blend between Intensity and Intensity/Exposure. This is use |
| `AttenuationRadius` | `float` | ReadOnly | Bounds the light's visible influence. This clamping of the light's influence is  |
