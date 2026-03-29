# USlateAccessibleWidgetData

A container for all accessible properties for a UWidget that will be passed to the underlying SWidget. Any property here must also be added to UWidget.h and synchronized. See UWidget for more information.

**Parent:** `UObject`
**Module:** UMG
**Header:** `SlateWrapperTypes.h`
**Specifiers:** `DefaultToInstanced`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Value` | `float` | ReadWrite | The parameter of the size rule. |
| `SizeRule` | `TEnumAsByte<ESlateSizeRule::Type>` | ReadWrite | The sizing rule of the content. |
