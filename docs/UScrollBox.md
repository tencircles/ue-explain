# UScrollBox

An arbitrary scrollable collection of widgets.  Great for presenting 10-100 widgets in a list.  Doesn't support virtualization.

**Parent:** `UPanelWidget`
**Module:** UMG
**Header:** `ScrollBox.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ScrollAnimationInterpolationSpeed` | `float` | ReadWrite |  |
| `bEnableTouchScrolling` | `bool` | ReadWrite | True to allow scrolling using touch input. |
| `WidgetStyle` | `FScrollBoxStyle` | ReadWrite | The style |
| `WidgetBarStyle` | `FScrollBarStyle` | ReadWrite | The bar style |
| `Orientation` | `TEnumAsByte<EOrientation>` | ReadWrite | The orientation of the scrolling and stacking in the box. |
| `ScrollBarVisibility` | `ESlateVisibility` | ReadWrite | Visibility |
| `ConsumeMouseWheel` | `EConsumeMouseWheel` | ReadWrite | When mouse wheel events should be consumed. |
| `ScrollbarThickness` | `FVector2D` | ReadWrite | The thickness of the scrollbar thumb |
| `ScrollbarPadding` | `FMargin` | ReadWrite | The margin around the scrollbar |
| `AlwaysShowScrollbar` | `bool` | ReadWrite |  |
| `AlwaysShowScrollbarTrack` | `bool` | ReadWrite |  |
| `AllowOverscroll` | `bool` | ReadWrite | Disable to stop scrollbars from activating inertial overscrolling |
| `BackPadScrolling` | `bool` | ReadOnly | Whether to back pad this scroll box, allowing user to scroll backward until chil |
| `FrontPadScrolling` | `bool` | ReadOnly | Whether to front pad this scroll box, allowing user to scroll forward until chil |
| `bAnimateWheelScrolling` | `bool` | ReadWrite | True to lerp smoothly when wheel scrolling along the scroll box |
| `NavigationDestination` | `EDescendantScrollDestination` | ReadWrite | Sets where to scroll a widget to when using explicit navigation or if ScrollWhen |
| `NavigationScrollPadding` | `float` | ReadOnly | The amount of padding to ensure exists between the item being navigated to, at t |
| `ScrollWhenFocusChanges` | `EScrollWhenFocusChanges` | ReadWrite | Scroll behavior when user focus is given to a child widget |
| `bAllowRightClickDragScrolling` | `bool` | ReadWrite | Option to disable right-click-drag scrolling |
| `WheelScrollMultiplier` | `float` | ReadWrite | The multiplier to apply when wheel scrolling |
