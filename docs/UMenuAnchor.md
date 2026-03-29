# UMenuAnchor

The Menu Anchor allows you to specify an location that a popup menu should be anchored to, and should be summoned from. Single Child Popup

**Parent:** `UContentWidget`
**Module:** UMG
**Header:** `MenuAnchor.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `MenuClass` | `TSubclassOf<class UUserWidget>` | ReadOnly | The widget class to spawn when the menu is required.  Creates the widget freshly |
| `Placement` | `TEnumAsByte<EMenuPlacement>` | ReadWrite | The placement location of the summoned widget. |
| `bFitInWindow` | `bool` | ReadWrite | Should the menu anchor attempt to fit the menu inside the window. |
| `ShouldDeferPaintingAfterWindowContent` | `bool` | ReadOnly |  |
| `UseApplicationMenuStack` | `bool` | ReadOnly | Does this menu behave like a normal stacked menu? Set it to false to control the |
