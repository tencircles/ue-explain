# UPlayerMappableKeySettings

Hold setting information of an Action Input or a Action Key Mapping for setting screen and save purposes.

**Parent:** `UObject`
**Module:** EnhancedInput
**Header:** `PlayerMappableKeySettings.h`
**Specifiers:** `DefaultToInstanced, EditInlineNew, DisplayName="Player Mappable Key Settings"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Metadata` | `TObjectPtr<UObject>` | ReadOnly | Metadata that can used to store any other related items to this key mapping such |
| `Name` | `FName` | ReadOnly | A unique name for this player mapping to be saved with. |
| `DisplayName` | `FText` | ReadOnly | The localized display name of this key mapping. Use this when displaying the map |
| `DisplayCategory` | `FText` | ReadOnly | The category that this player mapping is in |
| `SupportedKeyProfiles` | `FGameplayTagContainer` | ReadOnly | If this key mapping should only be added when a specific key profile is equipped |
