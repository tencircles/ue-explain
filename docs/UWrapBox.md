# UWrapBox

Arranges widgets left-to-right or top-to-bottom dependently of the orientation.  When the widgets exceed the wrapSize it will place widgets on the next line. Many Children Flows Wraps

**Parent:** `UPanelWidget`
**Module:** UMG
**Header:** `WrapBox.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `InnerSlotPadding` | `FVector2D` | ReadWrite | The inner slot padding goes between slots sharing borders |
| `WrapSize` | `float` | ReadWrite | When this size is exceeded, elements will start appearing on the next line. |
| `bExplicitWrapSize` | `bool` | ReadWrite | Use explicit wrap size whenever possible. It greatly simplifies layout calculati |
| `HorizontalAlignment` | `TEnumAsByte<EHorizontalAlignment>` | ReadWrite | The alignment of each line of wrapped content. |
| `Orientation` | `TEnumAsByte<EOrientation>` | ReadWrite | Determines if the Wrap Box should arranges the widgets left-to-right or top-to-b |
