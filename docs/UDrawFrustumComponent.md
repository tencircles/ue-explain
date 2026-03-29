# UDrawFrustumComponent

**Parent:** `UPrimitiveComponent`
**Module:** Components
**Header:** `DrawFrustumComponent.h`
**Specifiers:** `collapsecategories, hidecategories=Object, editinlinenew, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bFrustumEnabled` | `bool` | ReadWrite | Enable or disable frustum visualization for this camera |
| `FrustumColor` | `FColor` | ReadWrite | Color to draw the wireframe frustum. |
| `FrustumAngle` | `float` | ReadWrite | Angle of longest dimension of view shape. If the angle is 0 then an orthographic |
| `FrustumAspectRatio` | `float` | ReadWrite | Ratio of horizontal size over vertical size. |
| `FrustumStartDist` | `float` | ReadWrite | Distance from origin to start drawing the frustum. |
| `FrustumEndDist` | `float` | ReadWrite | Distance from origin to stop drawing the frustum. |
| `Texture` | `TObjectPtr<class UTexture>` | ReadWrite | optional texture to show on the near plane |
