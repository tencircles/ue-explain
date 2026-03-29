# UWrapBoxSlot

The Slot for the UWrapBox, contains the widget that is flowed vertically

**Parent:** `UPanelSlot`
**Module:** UMG
**Header:** `WrapBoxSlot.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Padding` | `FMargin` | ReadWrite | The padding area between the slot and the content it contains. |
| `FillSpanWhenLessThan` | `float` | ReadWrite | If the total available space in the wrap panel drops below this threshold, this  |
| `HorizontalAlignment` | `TEnumAsByte<EHorizontalAlignment>` | ReadWrite | The alignment of the object horizontally. |
| `VerticalAlignment` | `TEnumAsByte<EVerticalAlignment>` | ReadWrite | The alignment of the object vertically. |
| `bFillEmptySpace` | `bool` | ReadWrite | Should this slot fill the remaining space on the line? |
| `bForceNewLine` | `bool` | ReadWrite | Should this slot start on a new line? |
