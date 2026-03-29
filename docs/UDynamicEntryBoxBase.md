# UDynamicEntryBoxBase

Base for widgets that support a dynamic number of auto-generated entries at both design- and run-time. Contains all functionality needed to create, construct, and cache an arbitrary number of entry widgets, but exposes no means of entry creation or removal It's up to child classes to decide how they want to perform the population (some may do so entirely on their own without exposing a thing) @see UDynamicEntryBox for a ready-to-use version

**Parent:** `UWidget`
**Module:** UMG
**Header:** `DynamicEntryBoxBase.h`
**Specifiers:** `Abstract, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `EntrySpacing` | `FVector2D` | ReadWrite | The padding to apply between entries in the box. Note horizontal boxes only use  |
| `SpacingPattern` | `TArray<FVector2D>` | ReadOnly | @todo DanH EntryBox: Consider giving a callback option as well/instead. Then thi |
| `EntryBoxType` | `EDynamicBoxType` | ReadOnly | The type of box panel into which created entries are added. Some differences in  |
| `EntrySizeRule` | `FSlateChildSize` | ReadOnly | Sizing rule to apply to generated entries. Horizontal/Vertical boxes only. |
| `EntryHorizontalAlignment` | `TEnumAsByte<EHorizontalAlignment>` | ReadOnly | Horizontal alignment of generated entries. Horizontal/Vertical/Wrap boxes only. |
| `EntryVerticalAlignment` | `TEnumAsByte<EVerticalAlignment>` | ReadOnly | Vertical alignment of generated entries. Horizontal/Vertical/Wrap boxes only. |
| `MaxElementSize` | `int32` | ReadOnly | The maximum size of each entry in the dominant axis of the box. Vertical/Horizon |
| `RadialBoxSettings` | `FRadialBoxSettings` | ReadWrite | Settings only relevant to RadialBox |
