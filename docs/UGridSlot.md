# UGridSlot

A slot for UGridPanel, these slots all share the same size as the largest slot in the grid.

**Parent:** `UPanelSlot`
**Module:** UMG
**Header:** `GridSlot.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Padding` | `FMargin` | ReadWrite | The padding area between the slot and the content it contains. |
| `HorizontalAlignment` | `TEnumAsByte<EHorizontalAlignment>` | ReadWrite | The alignment of the object horizontally. |
| `VerticalAlignment` | `TEnumAsByte<EVerticalAlignment>` | ReadWrite | The alignment of the object vertically. |
| `Row` | `int32` | ReadWrite | The row index of the cell this slot is in |
| `RowSpan` | `int32` | ReadWrite |  |
| `Column` | `int32` | ReadWrite | The column index of the cell this slot is in |
| `ColumnSpan` | `int32` | ReadWrite |  |
| `Layer` | `int32` | ReadWrite | Positive values offset this cell to be hit-tested and drawn on top of others. De |
| `Nudge` | `FVector2D` | ReadWrite | Offset this slot's content by some amount; positive values offset to lower right |
