# UAnimMontage

Any property you're adding to AnimMontage and parent class has to be considered for Child Asset Child Asset is considered to be only asset mapping feature using everything else in the class For example, you can just use all parent's setting  for the montage, but only remap assets This isn't magic bullet unfortunately and it is consistent effort of keeping the data synced with parent If you add new property, please make sure those property has to be copied for children. If it does, please add the copy in the function RefreshParentAssetData

**Parent:** `UAnimCompositeBase`
**Module:** Animation
**Header:** `AnimMontage.h`
**Specifiers:** `config=Engine, hidecategories=(UObject, Length`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `BlendModeIn` | `EMontageBlendMode` | ReadOnly |  |
| `BlendModeOut` | `EMontageBlendMode` | ReadOnly |  |
| `BlendProfileIn` | `TObjectPtr<UBlendProfile>` | ReadOnly | The blend profile to use. |
| `BlendProfileOut` | `TObjectPtr<UBlendProfile>` | ReadOnly | The blend profile to use. |

## Functions

### `GetBlendInArgs` (pure)
```cpp
FAlphaBlendArgs GetBlendInArgs()
```

### `GetBlendOutArgs` (pure)
```cpp
FAlphaBlendArgs GetBlendOutArgs()
```

### `GetDefaultBlendInTime` (pure)
```cpp
float GetDefaultBlendInTime()
```

### `GetDefaultBlendOutTime`
```cpp
float GetDefaultBlendOutTime()
```

### `IsValidAdditiveSlot` (pure)
Check if this slot has a valid additive animation for the specified slot. The slot name should not include the group name. i.e. for "DefaultGroup.DefaultSlot", the slot name is "DefaultSlot".
```cpp
bool IsValidAdditiveSlot(const FName& SlotNodeName)
```

### `GetNumSections` (pure)
Returns the number of sections this montage has
```cpp
int32 GetNumSections()
```

