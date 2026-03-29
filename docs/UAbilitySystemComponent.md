# UAbilitySystemComponent

The core ActorComponent for interfacing with the GameplayAbilities System

**Parent:** `UGameplayTasksComponent`
**Module:** GAS
**Header:** `AbilitySystemComponent.h`
**Specifiers:** `ClassGroup=AbilitySystem, hidecategories=(Object,LOD,Lighting,Transform,Sockets,TextureStreaming`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `AffectedAnimInstanceTag` | `FName` | ReadWrite | The linked Anim Instance that this component will play montages in. Use NAME_Non |
| `ActivatableAbilities` | `FGameplayAbilitySpecContainer` | ReadOnly |  |

## Functions

### `K2_InitStats`
```cpp
void K2_InitStats(TSubclassOf<class UAttributeSet> Attributes, const UDataTable* DataTable)
```

### `GetAllAttributes` (pure)
Returns a list of all attributes for this abilty system component
```cpp
void GetAllAttributes(TArray<FGameplayAttribute>& OutAttributes)
```

### `GetGameplayAttributeValue` (pure)
Returns the current value of the given gameplay attribute, or zero if the attribute is not found. NOTE: This doesn't take predicted gameplay effect modifiers into consideration, so the value may not be accurate on clients at all times. @param Attribute The gameplay attribute to query @param bFound Set to true if the attribute exists in this component
```cpp
float GetGameplayAttributeValue(FGameplayAttribute Attribute, bool& bFound)
```

### `BP_ApplyGameplayEffectSpecToTarget`
Applies a previously created gameplay effect spec to a target
```cpp
FActiveGameplayEffectHandle BP_ApplyGameplayEffectSpecToTarget(const FGameplayEffectSpecHandle& SpecHandle, UAbilitySystemComponent* Target)
```

### `BP_ApplyGameplayEffectSpecToSelf`
Applies a previously created gameplay effect spec to this component
```cpp
FActiveGameplayEffectHandle BP_ApplyGameplayEffectSpecToSelf(const FGameplayEffectSpecHandle& SpecHandle)
```

### `RemoveActiveGameplayEffect`
Removes GameplayEffect by Handle. StacksToRemove=-1 will remove all stacks.
```cpp
bool RemoveActiveGameplayEffect(FActiveGameplayEffectHandle Handle, int32 StacksToRemove=-1)
```

### `RemoveActiveGameplayEffectBySourceEffect`
Remove active gameplay effects whose backing definition are the specified gameplay effect class @param GameplayEffect					Class of gameplay effect to remove; Does nothing if left null @param InstigatorAbilitySystemComponent	If specified, will only remove gameplay effects applied from this instigator ability system component @param StacksToRemove					Number of stacks to remove, -1 means remove all
```cpp
void RemoveActiveGameplayEffectBySourceEffect(TSubclassOf<UGameplayEffect> GameplayEffect, UAbilitySystemComponent* InstigatorAbilitySystemComponent, int32 StacksToRemove = -1)
```

### `MakeOutgoingSpec`
Get an outgoing GameplayEffectSpec that is ready to be applied to other things.
```cpp
FGameplayEffectSpecHandle MakeOutgoingSpec(TSubclassOf<UGameplayEffect> GameplayEffectClass, float Level, FGameplayEffectContextHandle Context)
```

### `MakeEffectContext`
Create an EffectContext for the owner of this AbilitySystemComponent
```cpp
FGameplayEffectContextHandle MakeEffectContext()
```

### `GetGameplayEffectCount` (pure)
Get the count of the specified source effect on the ability system component. For non-stacking effects, this is the sum of all active instances. For stacking effects, this is the sum of all valid stack counts. If an instigator is specified, only effects from that instigator are counted. @param SourceGameplayEffect					Effect to get the count of @param OptionalInstigatorFilterComponent		If specified, only count effects applied by this ability system component @return Count of the specified source effect
```cpp
int32 GetGameplayEffectCount(TSubclassOf<UGameplayEffect> SourceGameplayEffect, UAbilitySystemComponent* OptionalInstigatorFilterComponent, bool bEnforceOnGoingCheck = true)
```

### `GetGameplayEffectCount_IfLoaded` (pure)
Get the count of the specified source effect on the ability system component. For non-stacking effects, this is the sum of all active instances. For stacking effects, this is the sum of all valid stack counts. If an instigator is specified, only effects from that instigator are counted. @param SoftSourceGameplayEffect				Effect to get the count of. If this is not currently loaded, the count is 0 @param OptionalInstigatorFilterComponent		If specified, only count effects applied by this ability system component @return Count of the specified source effect
```cpp
int32 GetGameplayEffectCount_IfLoaded(TSoftClassPtr<UGameplayEffect> SoftSourceGameplayEffect, UAbilitySystemComponent* OptionalInstigatorFilterComponent, bool bEnforceOnGoingCheck = true)
```

### `UpdateActiveGameplayEffectSetByCallerMagnitude`
Dynamically update the set-by-caller magnitude for an active gameplay effect
```cpp
void UpdateActiveGameplayEffectSetByCallerMagnitude(FActiveGameplayEffectHandle ActiveHandle, UPARAM(meta=(Categories = "SetByCaller")
```

### `UpdateActiveGameplayEffectSetByCallerMagnitudes`
Dynamically update multiple set-by-caller magnitudes for an active gameplay effect
```cpp
void UpdateActiveGameplayEffectSetByCallerMagnitudes(FActiveGameplayEffectHandle ActiveHandle, const TMap<FGameplayTag, float>& NewSetByCallerValues)
```

### `SetActiveGameplayEffectLevel`
Updates the level of an already applied gameplay effect. The intention is that this is 'seemless' and doesnt behave like removing/reapplying
```cpp
void SetActiveGameplayEffectLevel(FActiveGameplayEffectHandle ActiveHandle, int32 NewLevel)
```

### `SetActiveGameplayEffectLevelUsingQuery`
Updates the level of an already applied gameplay effect. The intention is that this is 'seemless' and doesnt behave like removing/reapplying
```cpp
void SetActiveGameplayEffectLevelUsingQuery(FGameplayEffectQuery Query, int32 NewLevel)
```

### `GetGameplayEffectMagnitude`
Raw accessor to ask the magnitude of a gameplay effect, not necessarily always correct. How should outside code (UI, etc) ask things like 'how much is this gameplay effect modifying my damage by' (most likely we want to catch this on the backend - when damage is applied we can get a full dump/history of how the number got to where it is. But still we may need polling methods like below (how much would my damage be)
```cpp
float GetGameplayEffectMagnitude(FActiveGameplayEffectHandle Handle, FGameplayAttribute Attribute)
```

### `GetGameplayTagCount` (pure)
Returns the current count of the given gameplay tag. This includes both loose tags, and tags granted by gameplay effects and abilities. This function can be called on the client, but it may not display the most current count on the server. @param GameplayTag The gameplay tag to query
```cpp
int32 GetGameplayTagCount(FGameplayTag GameplayTag)
```

### `BP_ApplyGameplayEffectToTarget`
Apply a gameplay effect to passed in target
```cpp
FActiveGameplayEffectHandle BP_ApplyGameplayEffectToTarget(TSubclassOf<UGameplayEffect> GameplayEffectClass, UAbilitySystemComponent *Target, float Level, FGameplayEffectContextHandle Context)
```

### `BP_ApplyGameplayEffectToSelf`
Apply a gameplay effect to self
```cpp
FActiveGameplayEffectHandle BP_ApplyGameplayEffectToSelf(TSubclassOf<UGameplayEffect> GameplayEffectClass, float Level, FGameplayEffectContextHandle EffectContext)
```

### `GetActiveEffects` (pure)
Returns list of active effects, for a query
```cpp
TArray<FActiveGameplayEffectHandle> GetActiveEffects(const FGameplayEffectQuery& Query)
```

### `GetActiveEffectsWithAllTags` (pure)
Returns list of active effects that have all of the passed in tags
```cpp
TArray<FActiveGameplayEffectHandle> GetActiveEffectsWithAllTags(FGameplayTagContainer Tags)
```

### `RemoveActiveEffectsWithTags`
Removes all active effects that contain any of the tags in Tags
```cpp
int32 RemoveActiveEffectsWithTags(FGameplayTagContainer Tags)
```

### `RemoveActiveEffectsWithSourceTags`
Removes all active effects with captured source tags that contain any of the tags in Tags
```cpp
int32 RemoveActiveEffectsWithSourceTags(FGameplayTagContainer Tags)
```

### `RemoveActiveEffectsWithAppliedTags`
Removes all active effects that apply any of the tags in Tags
```cpp
int32 RemoveActiveEffectsWithAppliedTags(FGameplayTagContainer Tags)
```

### `RemoveActiveEffectsWithGrantedTags`
Removes all active effects that grant any of the tags in Tags
```cpp
int32 RemoveActiveEffectsWithGrantedTags(FGameplayTagContainer Tags)
```

### `IsGameplayCueActive`
Allows polling to see if a GameplayCue is active. We expect most GameplayCue handling to be event based, but some cases we may need to check if a GameplayCue is active (Animation Blueprint for example)
```cpp
bool IsGameplayCueActive(const FGameplayTag GameplayCueTag)
```

### `K2_GiveAbility`
Grants a Gameplay Ability and returns its handle. This will be ignored if the actor is not authoritative. @param AbilityClass Type of ability to grant @param Level Level to grant the ability at @param InputID Input ID value to bind ability activation to.
```cpp
FGameplayAbilitySpecHandle K2_GiveAbility(TSubclassOf<UGameplayAbility> AbilityClass, int32 Level = 0, int32 InputID = -1)
```

### `K2_GiveAbilityAndActivateOnce`
Grants a Gameplay Ability, activates it once, and removes it. This will be ignored if the actor is not authoritative. @param AbilityClass Type of ability to grant @param Level Level to grant the ability at @param InputID Input ID value to bind ability activation to.
```cpp
FGameplayAbilitySpecHandle K2_GiveAbilityAndActivateOnce(TSubclassOf<UGameplayAbility> AbilityClass, int32 Level = 0, int32 InputID = -1)
```

### `ClearAllAbilities`
Wipes all 'given' abilities. This will be ignored if the actor is not authoritative.
```cpp
void ClearAllAbilities()
```

### `ClearAllAbilitiesWithInputID`
Clears all abilities bound to a given Input ID This will be ignored if the actor is not authoritative @param InputID The numeric Input ID of the abilities to remove
```cpp
void ClearAllAbilitiesWithInputID(int32 InputID = 0)
```

