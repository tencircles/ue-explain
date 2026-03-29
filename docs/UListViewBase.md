# UListViewBase

Bare-bones base class to make creating custom UListView widgets easier. Child classes should also inherit from ITypedUMGListView<T> to get a basic public ListView API for free. Child classes will own the actual SListView<T> widgets, but this provides some boilerplate functionality for generating entries. To generate a row for the child list, use GenerateTypedRow with the appropriate SObjectTableRow<T> type for your list Additionally, the entry widget class can be filtered for a particular class and interface with the EntryClass and EntryInterface metadata arguments This can be specified either on the class directly (see below) or on any BindWidget FProperty Example: class UMyUserWidget : public UUserWidget { 		UPROPERTY(BindWidget, meta = (EntryClass = MyListEntryWidget)) 		UListView* ListView_InventoryItems; }

**Parent:** `UWidget`
**Module:** UMG
**Header:** `ListViewBase.h`
**Specifiers:** `Abstract, NotBlueprintable, hidedropdown, meta = (EntryInterface = UserListEntry`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `EntryWidgetClass` | `TSubclassOf<UUserWidget>` | ReadOnly | Note: Options for this property can be configured via class and property metadat |
| `WheelScrollMultiplier` | `float` | ReadOnly | The multiplier to apply when wheel scrolling |
| `bEnableScrollAnimation` | `bool` | ReadOnly | True to enable lerped animation when scrolling through the list |
| `ScrollingAnimationInterpolationSpeed` | `float` | ReadOnly | The speed to apply when lerping in the scroll animation. |
| `bInEnableTouchAnimatedScrolling` | `bool` | ReadOnly | True to enable lerped animation when scrolling through the list with touch |
| `bAllowDragging` | `bool` | ReadOnly | True to allow dragging of row widgets in the list |
