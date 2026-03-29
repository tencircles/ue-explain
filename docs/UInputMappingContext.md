# UInputMappingContext

UInputMappingContext : A collection of key to action mappings for a specific input context Could be used to: 	Store predefined controller mappings (allow switching between controller config variants). TODO: Build a system allowing redirects of UInputMappingContexts to handle this. 	Define per-vehicle control mappings 	Define context specific mappings (e.g. I switch from a gun (shoot action) to a grappling hook (reel in, reel out, disconnect actions). 	Define overlay mappings to be applied on top of existing control mappings (e.g. Hero specific action mappings in a MOBA)

**Parent:** `UDataAsset`
**Module:** EnhancedInput
**Header:** `InputMappingContext.h`
**Specifiers:** `BlueprintType, config = Input`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Mappings` | `TArray<FEnhancedActionKeyMapping>` | ReadOnly | List of key to action mappings. |
| `ContextDescription` | `FText` | ReadOnly | Localized context descriptor |

## Functions

### `MapKey`
Map a key to an action within the mapping context.
```cpp
FEnhancedActionKeyMapping& MapKey(const UInputAction* Action, FKey ToKey)
```

### `UnmapKey`
Unmap a key from an action within the mapping context.
```cpp
void UnmapKey(const UInputAction* Action, FKey Key)
```

### `UnmapAction`
```cpp
void UnmapAction(const UInputAction* Action)
```

### `UnmapAllKeysFromAction`
Unmap all key maps to an action within the mapping context.
```cpp
void UnmapAllKeysFromAction(const UInputAction* Action)
```

### `UnmapAll`
Unmap everything within the mapping context.
```cpp
void UnmapAll()
```

