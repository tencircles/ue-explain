# UWidgetInteractionComponent

This is a component to allow interaction with the Widget Component.  This class allows you to simulate a sort of laser pointer device, when it hovers over widgets it will send the basic signals to show as if the mouse were moving on top of it.  You'll then tell the component to simulate key presses, like Left Mouse, down and up, to simulate a mouse click.

**Parent:** `USceneComponent`
**Module:** UMG
**Header:** `WidgetInteractionComponent.h`
**Specifiers:** `ClassGroup="UserInterface", meta=(BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `VirtualUserIndex` | `int32` | ReadWrite | Represents the Virtual User Index.  Each virtual user should be represented by a |
| `PointerIndex` | `int32` | ReadWrite | Each user virtual controller or virtual finger tips being simulated should use a |
| `TraceChannel` | `TEnumAsByte<ECollisionChannel>` | ReadWrite | The trace channel to use when tracing for widget components in the world. |
| `InteractionDistance` | `float` | ReadWrite | The distance in game units the component should be able to interact with a widge |
| `InteractionSource` | `EWidgetInteractionSource` | ReadWrite | Should we project from the world location of the component?  If you set this to  |
| `bEnableHitTesting` | `bool` | ReadWrite | Should the interaction component perform hit testing (Automatic or Custom) and a |
| `bShowDebug` | `bool` | ReadWrite | Shows some debugging lines and a hit sphere to help you debug interactions. |
| `DebugSphereLineThickness` | `float` | ReadWrite | Determines the line thickness of the debug sphere. |
| `DebugLineThickness` | `float` | ReadWrite | Determines the thickness of the debug lines. |
| `DebugColor` | `FLinearColor` | ReadWrite | Determines the color of the debug lines. |
