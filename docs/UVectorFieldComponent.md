# UVectorFieldComponent

A Component referencing a vector field.

**Parent:** `UPrimitiveComponent`
**Module:** Components
**Header:** `VectorFieldComponent.h`
**Specifiers:** `ClassGroup=Rendering, hidecategories=Object, meta=(BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `VectorField` | `TObjectPtr<class UVectorField>` | ReadWrite | The vector field asset. |
| `Tightness` | `float` | ReadWrite | How tightly particles follow the vector field. |

## Functions

### `SetIntensity`
Set the intensity of the vector field. @param NewIntensity - The new intensity of the vector field.
```cpp
void SetIntensity(float NewIntensity)
```

