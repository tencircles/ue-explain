# URetainerBox

The Retainer Box renders children widgets to a render target first before later rendering that render target to the screen.  This allows both frequency and phase to be controlled so that the UI can actually render less often than the frequency of the main game render.  It also has the side benefit of allow materials to be applied to the render target after drawing the widgets to apply a simple post process. Single Child Caching / Performance

**Parent:** `UContentWidget`
**Module:** UMG
**Header:** `RetainerBox.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bRetainRender` | `bool` | ReadWrite |  |
| `RenderOnInvalidation` | `bool` | ReadOnly | Should this widget redraw the contents it has every time it receives an invalida |
| `RenderOnPhase` | `bool` | ReadOnly | Should this widget redraw the contents it has every time the phase occurs. |
| `Phase` | `int32` | ReadOnly | The Phase this widget will draw on. If the Phase is 0, and the PhaseCount is 1,  |
| `PhaseCount` | `int32` | ReadOnly | The PhaseCount controls how many phases are possible know what to modulus the cu |
| `EffectMaterial` | `TObjectPtr<UMaterialInterface>` | ReadWrite | The effect to optionally apply to the render target.  We will set the texture sa |
| `TextureParameter` | `FName` | ReadWrite | The texture sampler parameter of the @EffectMaterial, that we'll set to the rend |
| `bShowEffectsInDesigner` | `bool` | ReadOnly | If true, retained rendering occurs in designer |
