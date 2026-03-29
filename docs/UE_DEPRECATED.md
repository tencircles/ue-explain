# UE_DEPRECATED

UPlayerMappableInputConfig This represents one set of Player Mappable controller/keymappings. You can use this input config to create the default mappings for your player to start with in your game. It provides an easy way to get only the player mappable key actions, and it can be used to add multiple UInputMappingContext's at once to the player. Populate this data asset with Input Mapping Contexts that have player mappable actions in them.

**Parent:** none
**Module:** EnhancedInput
**Header:** `PlayerMappableInputConfig.h`
**Specifiers:** `BlueprintType, Meta = (DisplayName = "Player Mappable Input Config", ShortTooltip = "Data asset used to define a set of player mappable controller/keyboard mappings."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ConfigName` | `FName` | ReadOnly | The unique name of this config that can be used when saving it |
| `ConfigDisplayName` | `FText` | ReadOnly | The display name that can be used |
| `bIsDeprecated` | `bool` | ReadOnly | A flag that can be used to mark this Input Config as deprecated to your player/d |
| `Metadata` | `TObjectPtr<UObject>` | ReadOnly | Metadata that can used to store any other related items to your key mapping such |
| `Contexts` | `TMap<TObjectPtr<UInputMappingContext>, int32>` | ReadOnly | Mapping contexts that make up this Input Config with their associated priority. |

## Functions

### `GetPlayerMappableKeys`
Get all the player mappable keys in this config.
```cpp
TArray<FEnhancedActionKeyMapping> GetPlayerMappableKeys()
```

### `GetMappingByName`
Returns the action key mapping for the mapping that matches the given name
```cpp
FEnhancedActionKeyMapping GetMappingByName(const FName MappingName)
```

### `GetKeysBoundToAction`
Returns all the keys mapped to a specific Input Action in this mapping config.
```cpp
TArray<FEnhancedActionKeyMapping> GetKeysBoundToAction(const UInputAction* InAction)
```

### `ResetToDefault`
Resets this mappable config to use the keys
```cpp
void ResetToDefault()
```

### `GetMetadata`
Get all the player mappable keys in this config.
```cpp
UObject* GetMetadata()
```

