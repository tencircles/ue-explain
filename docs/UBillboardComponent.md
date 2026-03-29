# UBillboardComponent

A 2d texture that will be rendered always facing the camera.

**Parent:** `UPrimitiveComponent`
**Module:** Components
**Header:** `BillboardComponent.h`
**Specifiers:** `ClassGroup=Rendering, collapsecategories, hidecategories=(Object,Activation,"Components|Activation",Physics,Collision,Lighting,Mesh,PhysicsVolume`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Sprite` | `TObjectPtr<class UTexture2D>` | ReadWrite |  |
| `bIsScreenSizeScaled:1` | `uint32` | ReadWrite |  |
| `ScreenSize` | `float` | ReadWrite |  |
| `U` | `float` | ReadWrite |  |
| `UL` | `float` | ReadWrite |  |
| `V` | `float` | ReadWrite |  |
| `VL` | `float` | ReadWrite |  |
| `OpacityMaskRefVal` | `float` | ReadWrite | The billboard is not rendered where texture opacity < OpacityMaskRefVal |
| `bUseInEditorScaling` | `bool` | ReadWrite | Whether to use in-editor arrow scaling (i.e. to be affected by the global arrow  |
