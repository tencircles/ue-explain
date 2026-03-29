# UFontFace

A font face asset contains the raw payload data for a source TTF/OTF file as used by FreeType. During cook this asset type generates a ".ufont" file containing the raw payload data (unless loaded "Inline").

**Parent:** `UObject`
**Module:** Engine
**Header:** `FontFace.h`
**Specifiers:** `hidecategories=Object, autoexpandcategories=FontFace, MinimalAPI, BlueprintType`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SourceFilename` | `FString` | ReadOnly | The filename of the font face we were created from. This may not always exist on |
| `Hinting` | `EFontHinting` | ReadWrite | The hinting algorithm to use with the font face. |
| `LoadingPolicy` | `EFontLoadingPolicy` | ReadWrite | Enum controlling how this font face should be loaded at runtime. See the enum fo |
| `LayoutMethod` | `EFontLayoutMethod` | ReadWrite | Which method should we use when laying out the font? Try changing this if you no |
| `StrikeBrushHeightPercentage` | `int32` | ReadWrite | The percentage of the font height to draw the strike brush at. 0% is the bottom, |
