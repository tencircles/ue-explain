# UTextRenderComponent

Renders text in the world with given font. Contains usual font related attributes such as Scale, Alignment, Color etc.

**Parent:** `UPrimitiveComponent`
**Module:** Components
**Header:** `TextRenderComponent.h`
**Specifiers:** `ClassGroup=Rendering, hidecategories=(Object,LOD,Physics,TextureStreaming,Activation,"Components|Activation",Collision`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Text` | `FText` | ReadOnly | Text content, can be multi line using <br> as line separator |
| `TextMaterial` | `TObjectPtr<class UMaterialInterface>` | ReadOnly | Text material |
| `Font` | `TObjectPtr<class UFont>` | ReadOnly | Text font |
| `HorizontalAlignment` | `TEnumAsByte<enum EHorizTextAligment>` | ReadOnly | Horizontal text alignment |
| `VerticalAlignment` | `TEnumAsByte<enum EVerticalTextAligment>` | ReadOnly | Vertical text alignment |
| `TextRenderColor` | `FColor` | ReadOnly | Color of the text, can be accessed as vertex color |
| `XScale` | `float` | ReadOnly | Horizontal scale, default is 1.0 |
| `YScale` | `float` | ReadOnly | Vertical scale, default is 1.0 |
| `WorldSize` | `float` | ReadOnly | Vertical size of the fonts largest character in world units. Transform, XScale a |
| `HorizSpacingAdjust` | `float` | ReadOnly | Horizontal adjustment per character, default is 0.0 |
| `VertSpacingAdjust` | `float` | ReadOnly | Vertical adjustment per character, default is 0.0 |
| `bAlwaysRenderAsText:1` | `uint32` | ReadOnly | Allows text to draw unmodified when using debug visualization modes. |
