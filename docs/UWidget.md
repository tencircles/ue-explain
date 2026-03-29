# UWidget

This is the base class for all wrapped Slate controls that are exposed to UObjects.

**Parent:** `UVisual`
**Module:** UMG
**Header:** `Widget.h`
**Specifiers:** `Abstract, BlueprintType, Blueprintable, CustomFieldNotify, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Slot` | `TObjectPtr<UPanelSlot>` | ReadOnly | The parent slot of the UWidget.  Allows us to easily inline edit the layout cont |
| `ToolTipText` | `FText` | ReadWrite | Tooltip text to show when the user hovers over the widget with the mouse |
| `ToolTipWidget` | `TObjectPtr<UWidget>` | ReadWrite | Tooltip widget to show when the user hovers over the widget with the mouse |
| `RenderTransform` | `FWidgetTransform` | ReadWrite | The render transform of the widget allows for arbitrary 2D transforms to be appl |
| `RenderTransformPivot` | `FVector2D` | ReadWrite | The render transform pivot controls the location about which transforms are appl |
| `FlowDirectionPreference` | `EFlowDirectionPreference` | ReadWrite | Allows you to set a new flow direction |
| `bIsEnabled:1` | `uint8` | ReadWrite | Sets whether this widget can be modified interactively by the user |
| `bIsVolatile:1` | `uint8` | ReadOnly | If true prevents the widget or its child's geometry or layout information from b |
| `Cursor` | `TEnumAsByte<EMouseCursor::Type>` | ReadWrite | The cursor to show when the mouse is over the widget |
| `Clipping` | `EWidgetClipping` | ReadWrite | Controls how the clipping behavior of this widget.  Normally content that overfl |
| `Visibility` | `ESlateVisibility` | ReadWrite | The visibility of the widget |
| `PixelSnapping` | `EWidgetPixelSnapping` | ReadWrite | If the widget will draw snapped to the nearest pixel.  Improves clarity but migh |
| `RenderOpacity` | `float` | ReadWrite | The opacity of the widget |
| `Navigation` | `TObjectPtr<class UWidgetNavigation>` | ReadOnly | The navigation object for this widget is optionally created if the user has conf |
