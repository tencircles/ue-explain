# USizeBox

A widget that allows you to specify the size it reports to have and desire.  Not all widgets report a desired size that you actually desire.  Wrapping them in a SizeBox lets you have the Size Box force them to be a particular size. Single Child Fixed Size

**Parent:** `UContentWidget`
**Module:** UMG
**Header:** `SizeBox.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `WidthOverride` | `float` | ReadWrite | When specified, ignore the content's desired size and report the WidthOverride a |
| `HeightOverride` | `float` | ReadWrite | When specified, ignore the content's desired size and report the HeightOverride  |
| `MinDesiredWidth` | `float` | ReadWrite | When specified, will report the MinDesiredWidth if larger than the content's des |
| `MinDesiredHeight` | `float` | ReadWrite | When specified, will report the MinDesiredHeight if larger than the content's de |
| `MaxDesiredWidth` | `float` | ReadWrite | When specified, will report the MaxDesiredWidth if smaller than the content's de |
| `MaxDesiredHeight` | `float` | ReadWrite | When specified, will report the MaxDesiredHeight if smaller than the content's d |
| `MinAspectRatio` | `float` | ReadWrite |  |
| `MaxAspectRatio` | `float` | ReadWrite |  |
