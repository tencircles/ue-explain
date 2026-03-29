# UAbilitySystemBlueprintLibrary

Blueprint library for ability system. Many of these functions are useful to call from native as well

**Parent:** `UBlueprintFunctionLibrary`
**Module:** GAS
**Header:** `AbilitySystemBlueprintLibrary.h`
**Specifiers:** `meta=(ScriptName="AbilitySystemLibrary"`

## Functions

### `GetAbilitySystemComponent` (pure)
Tries to find an ability system component on the actor, will use AbilitySystemInterface or fall back to a component search
```cpp
UAbilitySystemComponent* GetAbilitySystemComponent(AActor* Actor)
```

### `SendGameplayEventToActor`
This function can be used to trigger an ability on the actor in question with useful payload data. NOTE: GetAbilitySystemComponent is called on the actor to find a good component, and if the component isn't found, the event will not be sent.
```cpp
void SendGameplayEventToActor(AActor* Actor, UPARAM(meta=(GameplayTagFilter="GameplayEventTagsCategory")
```

### `IsValid` (pure)
Returns true if the attribute actually exists
```cpp
bool IsValid(FGameplayAttribute Attribute)
```

### `GetFloatAttribute` (pure)
Returns the value of Attribute from the ability system component belonging to Actor.
```cpp
float GetFloatAttribute(const AActor* Actor, FGameplayAttribute Attribute, bool& bSuccessfullyFoundAttribute)
```

### `GetFloatAttributeFromAbilitySystemComponent` (pure)
Returns the value of Attribute from the ability system component AbilitySystem.
```cpp
float GetFloatAttributeFromAbilitySystemComponent(const UAbilitySystemComponent* AbilitySystem, FGameplayAttribute Attribute, bool& bSuccessfullyFoundAttribute)
```

### `GetFloatAttributeBase` (pure)
Returns the base value of Attribute from the ability system component belonging to Actor.
```cpp
float GetFloatAttributeBase(const AActor* Actor, FGameplayAttribute Attribute, bool& bSuccessfullyFoundAttribute)
```

### `GetFloatAttributeBaseFromAbilitySystemComponent` (pure)
Returns the base value of Attribute from the ability system component AbilitySystemComponent.
```cpp
float GetFloatAttributeBaseFromAbilitySystemComponent(const UAbilitySystemComponent* AbilitySystemComponent, FGameplayAttribute Attribute, bool& bSuccessfullyFoundAttribute)
```

### `EvaluateAttributeValueWithTags` (pure)
Returns the value of Attribute from the ability system component AbilitySystem after evaluating it with source and target tags. bSuccess indicates the success or failure of this operation.
```cpp
float EvaluateAttributeValueWithTags(UAbilitySystemComponent* AbilitySystem, FGameplayAttribute Attribute, const FGameplayTagContainer& SourceTags, const FGameplayTagContainer& TargetTags, bool& bSuccess)
```

### `EvaluateAttributeValueWithTagsAndBase` (pure)
Returns the value of Attribute from the ability system component AbilitySystem after evaluating it with source and target tags using the passed in base value instead of the real base value. bSuccess indicates the success or failure of this operation.
```cpp
float EvaluateAttributeValueWithTagsAndBase(UAbilitySystemComponent* AbilitySystem, FGameplayAttribute Attribute, const FGameplayTagContainer& SourceTags, const FGameplayTagContainer& TargetTags, float BaseValue, bool& bSuccess)
```

### `EqualEqual_GameplayAttributeGameplayAttribute` (pure)
Simple equality operator for gameplay attributes
```cpp
bool EqualEqual_GameplayAttributeGameplayAttribute(FGameplayAttribute AttributeA, FGameplayAttribute AttributeB)
```

### `NotEqual_GameplayAttributeGameplayAttribute` (pure)
Simple inequality operator for gameplay attributes
```cpp
bool NotEqual_GameplayAttributeGameplayAttribute(FGameplayAttribute AttributeA, FGameplayAttribute AttributeB)
```

### `GetDebugStringFromGameplayAttribute` (pure)
Returns FString representation of a gameplay attribute's set class and name, in the form of AttrSetName.AttrName (or just AttrName if not part of a set).
```cpp
FString GetDebugStringFromGameplayAttribute(const FGameplayAttribute& Attribute)
```

### `AppendTargetDataHandle`
Copies targets from HandleToAdd to TargetHandle
```cpp
FGameplayAbilityTargetDataHandle AppendTargetDataHandle(FGameplayAbilityTargetDataHandle TargetHandle, const FGameplayAbilityTargetDataHandle& HandleToAdd)
```

### `AbilityTargetDataFromLocations` (pure)
Creates a target data with a source and destination location
```cpp
FGameplayAbilityTargetDataHandle AbilityTargetDataFromLocations(const FGameplayAbilityTargetingLocationInfo& SourceLocation, const FGameplayAbilityTargetingLocationInfo& TargetLocation)
```

### `AbilityTargetDataFromHitResult` (pure)
Creates a target data with a single hit result
```cpp
FGameplayAbilityTargetDataHandle AbilityTargetDataFromHitResult(const FHitResult& HitResult)
```

### `GetDataCountFromTargetData` (pure)
Returns number of target data objects, not necessarily number of distinct targets
```cpp
int32 GetDataCountFromTargetData(const FGameplayAbilityTargetDataHandle& TargetData)
```

### `AbilityTargetDataFromActor` (pure)
Creates single actor target data
```cpp
FGameplayAbilityTargetDataHandle AbilityTargetDataFromActor(AActor* Actor)
```

### `AbilityTargetDataFromActorArray` (pure)
Creates actor array target data
```cpp
FGameplayAbilityTargetDataHandle AbilityTargetDataFromActorArray(const TArray<AActor*>& ActorArray, bool OneTargetPerHandle)
```

### `FilterTargetData` (pure)
Create a new target data handle with filtration performed on the data
```cpp
FGameplayAbilityTargetDataHandle FilterTargetData(const FGameplayAbilityTargetDataHandle& TargetDataHandle, FGameplayTargetDataFilterHandle ActorFilterClass)
```

### `MakeFilterHandle` (pure)
Create a handle for filtering target data, filling out all fields
```cpp
FGameplayTargetDataFilterHandle MakeFilterHandle(FGameplayTargetDataFilter Filter, AActor* FilterActor)
```

### `MakeSpecHandle` (pure)
```cpp
FGameplayEffectSpecHandle MakeSpecHandle(UGameplayEffect* InGameplayEffect, AActor* InInstigator, AActor* InEffectCauser, float InLevel = 1.0f)
```

### `MakeSpecHandleByClass`
Create a spec handle, filling out all fields
```cpp
FGameplayEffectSpecHandle MakeSpecHandleByClass(TSubclassOf<UGameplayEffect> GameplayEffect, AActor* Instigator, AActor* EffectCauser, float Level = 1.0f)
```

### `CloneSpecHandle` (pure)
Create a spec handle, cloning another
```cpp
FGameplayEffectSpecHandle CloneSpecHandle(AActor* InNewInstigator, AActor* InEffectCauser, FGameplayEffectSpecHandle GameplayEffectSpecHandle_Clone)
```

### `GetActorsFromTargetData` (pure)
Returns all actors targeted, for a given index
```cpp
TArray<AActor*> GetActorsFromTargetData(const FGameplayAbilityTargetDataHandle& TargetData, int32 Index)
```

### `GetAllActorsFromTargetData` (pure)
Returns all actors targeted
```cpp
TArray<AActor*> GetAllActorsFromTargetData(const FGameplayAbilityTargetDataHandle& TargetData)
```

### `DoesTargetDataContainActor` (pure)
Returns true if the given TargetData has the actor passed in targeted
```cpp
bool DoesTargetDataContainActor(const FGameplayAbilityTargetDataHandle& TargetData, int32 Index, AActor* Actor)
```

### `TargetDataHasActor` (pure)
Returns true if the given TargetData has at least 1 actor targeted
```cpp
bool TargetDataHasActor(const FGameplayAbilityTargetDataHandle& TargetData, int32 Index)
```

### `TargetDataHasHitResult` (pure)
Returns true if the target data has a hit result
```cpp
bool TargetDataHasHitResult(const FGameplayAbilityTargetDataHandle& HitResult, int32 Index)
```

### `GetHitResultFromTargetData` (pure)
Returns the hit result for a given index if it exists
```cpp
FHitResult GetHitResultFromTargetData(const FGameplayAbilityTargetDataHandle& HitResult, int32 Index)
```

### `TargetDataHasOrigin` (pure)
Returns true if the target data has an origin
```cpp
bool TargetDataHasOrigin(const FGameplayAbilityTargetDataHandle& TargetData, int32 Index)
```

