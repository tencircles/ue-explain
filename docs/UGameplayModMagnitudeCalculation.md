# UGameplayModMagnitudeCalculation

Class used to perform custom gameplay effect modifier calculations, either via blueprint or native code

**Parent:** `UGameplayEffectCalculation`
**Module:** GAS
**Header:** `GameplayModMagnitudeCalculation.h`
**Specifiers:** `BlueprintType, Blueprintable, Abstract`

## Functions

### `K2_GetCapturedAttributeMagnitude` (pure)
Gets the captured magnitude value for the given Attribute For this to work correctly, the Attribute needs to be added to the Relevant Attributes to Capture array @param EffectSpec The Gameplay Effect Spec to get the info from @param Attribute The attribute to query @return The magnitude value if found, zero otherwise
```cpp
float K2_GetCapturedAttributeMagnitude(const FGameplayEffectSpec& EffectSpec, FGameplayAttribute Attribute, const FGameplayTagContainer& SourceTags, const FGameplayTagContainer& TargetTags)
```

### `GetSetByCallerMagnitudeByTag` (pure)
Extracts the Set by Caller Magnitude from a Gameplay Effect Spec @param EffectSpec The Gameplay Effect Spec to get the info from @param Tag The effect tag to query @return The magnitude value if found, zero otherwise
```cpp
float GetSetByCallerMagnitudeByTag(const FGameplayEffectSpec& EffectSpec, const FGameplayTag& Tag)
```

### `GetSetByCallerMagnitudeByName` (pure)
Extracts the Set by Caller Magnitude from a Gameplay Effect Spec @param EffectSpec The Gameplay Effect Spec to get the info from @param MagnitudeName The effect name to query @return The magnitude value if found, zero otherwise
```cpp
float GetSetByCallerMagnitudeByName(const FGameplayEffectSpec& EffectSpec, const FName& MagnitudeName)
```

### `GetSourceAggregatedTags` (pure)
Copies and returns the source aggregated tags from a Gameplay Effect Spec @param EffectSpec The Gameplay Effect Spec to get the info from @return Gameplay Tag Container with the copied tags. The container will be empty if no captured source tags exist.
```cpp
FGameplayTagContainer GetSourceAggregatedTags(const FGameplayEffectSpec& EffectSpec)
```

### `GetTargetAggregatedTags` (pure)
Copies and returns the target aggregated tags from a Gameplay Effect Spec @param EffectSpec The Gameplay Effect Spec to get the info from @return Gameplay Tag Container with the copied tags. The container will be empty if no captured source tags exist.
```cpp
FGameplayTagContainer GetTargetAggregatedTags(const FGameplayEffectSpec& EffectSpec)
```

