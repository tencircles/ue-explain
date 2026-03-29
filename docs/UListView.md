# UListView

A virtualized list that allows up to thousands of items to be displayed. An important distinction to keep in mind here is "Item" vs. "Entry" The list itself is based on a list of n items, but only creates as many entry widgets as can fit on screen. For example, a scrolling ListView of 200 items with 5 currently visible will only have created 5 entry widgets. To make a widget usable as an entry in a ListView, it must inherit from the IUserObjectListEntry interface.

**Parent:** `UListViewBase`
**Module:** UMG
**Header:** `ListView.h`
**Specifiers:** `meta = (EntryInterface = "/Script/UMG.UserObjectListEntry"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `WidgetStyle` | `FTableViewStyle` | ReadOnly |  |
| `ScrollBarStyle` | `FScrollBarStyle` | ReadOnly |  |
| `Orientation` | `TEnumAsByte<EOrientation>` | ReadOnly | The scroll & layout orientation of the list. ListView and TileView only. Vertica |
| `SelectionMode` | `TEnumAsByte<ESelectionMode::Type>` | ReadOnly |  |
| `ConsumeMouseWheel` | `EConsumeMouseWheel` | ReadOnly |  |
| `bClearSelectionOnClick` | `bool` | ReadOnly |  |
| `bIsFocusable` | `bool` | ReadOnly |  |
| `bReturnFocusToSelection` | `bool` | ReadOnly |  |
| `ScrollIntoViewAlignment` | `EScrollIntoViewAlignment` | ReadOnly | Sets where to scroll a widget to when using explicit navigation |
| `HorizontalEntrySpacing` | `float` | ReadOnly |  |
| `VerticalEntrySpacing` | `float` | ReadOnly |  |
| `ScrollBarPadding` | `FMargin` | ReadWrite |  |

## Functions

### `GetHorizontalEntrySpacing`
Get the horizontal spacing between entries.
```cpp
float GetHorizontalEntrySpacing()
```

### `GetVerticalEntrySpacing`
Get the vertical spacing between entries.
```cpp
float GetVerticalEntrySpacing()
```

