# UScaleBox

Allows you to place content with a desired size and have it scale to meet the constraints placed on this box's alloted area.  If you needed to have a background image scale to fill an area but not become distorted with different aspect ratios, or if you need to auto fit some text to an area, this is the control for you. Single Child Aspect Ratio

**Parent:** `UContentWidget`
**Module:** UMG
**Header:** `ScaleBox.h`
**Specifiers:** `config=Engine, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Stretch` | `TEnumAsByte<EStretch::Type>` | ReadWrite | The stretching rule to apply when content is stretched |
| `StretchDirection` | `TEnumAsByte<EStretchDirection::Type>` | ReadWrite | Controls in what direction content can be scaled |
| `UserSpecifiedScale` | `float` | ReadWrite | Optional scale that can be specified by the User. Used only for UserSpecified st |
| `IgnoreInheritedScale` | `bool` | ReadWrite | Optional bool to ignore the inherited scale. Applies inverse scaling to countera |
