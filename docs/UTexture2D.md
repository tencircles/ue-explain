# UTexture2D

**Parent:** `UTexture`
**Module:** Engine
**Header:** `Texture2D.h`
**Specifiers:** `hidecategories=Object, MinimalAPI, BlueprintType`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `AddressX` | `TEnumAsByte<enum TextureAddress>` | ReadWrite | The addressing mode to use for the X axis. |
| `AddressY` | `TEnumAsByte<enum TextureAddress>` | ReadWrite | The addressing mode to use for the Y axis. |

## Functions

### `Blueprint_GetCPUCopy`
```cpp
FSharedImageConstRefBlueprint Blueprint_GetCPUCopy()
```

### `Blueprint_GetSizeX`
Gets the X size of the texture, in pixels
```cpp
int32 Blueprint_GetSizeX()
```

### `Blueprint_GetSizeY`
Gets the Y size of the texture, in pixels
```cpp
int32 Blueprint_GetSizeY()
```

