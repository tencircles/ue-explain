# UGameplayEffect

UGameplayEffect 	The GameplayEffect definition. This is the data asset defined in the editor that drives everything. This is only blueprintable to allow for templating gameplay effects. Gameplay effects should NOT contain blueprint graphs.

**Parent:** `UObject`
**Module:** GAS
**Header:** `GameplayEffect.h`
**Specifiers:** `Blueprintable, PrioritizeCategories="Status Duration GameplayEffect GameplayCues Stacking", meta = (ShortTooltip = "A GameplayEffect modifies attributes and tags."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Period` | `FScalableFloat` | ReadOnly | Period in seconds. 0.0 for non-periodic effects |
| `bExecutePeriodicEffectOnApplication` | `bool` | ReadOnly | If true, the effect executes on application and then at every period interval. I |
| `PeriodicInhibitionPolicy` | `EGameplayEffectPeriodInhibitionRemovedPolicy` | ReadOnly | How we should respond when a periodic gameplay effect is no longer inhibited |
| `Modifiers` | `TArray<FGameplayModifierInfo>` | ReadOnly | Array of modifiers that will affect the target of this effect |
| `Executions` | `TArray<FGameplayEffectExecutionDefinition>` | ReadOnly | Array of executions that will affect the target of this effect |
| `ConditionalGameplayEffects` | `TArray<FConditionalGameplayEffect>` | ReadOnly |  |
| `OverflowEffects` | `TArray<TSubclassOf<UGameplayEffect>>` | ReadOnly | Effects to apply when a stacking effect "overflows" its stack count through anot |
| `bDenyOverflowApplication` | `bool` | ReadOnly | If true, stacking attempts made while at the stack count will fail, resulting in |
| `bClearStackOnOverflow` | `bool` | ReadOnly | If true, the entire stack of the effect will be cleared once it overflows |
| `PrematureExpirationEffectClasses` | `TArray<TSubclassOf<UGameplayEffect>>` | ReadOnly |  |
| `RoutineExpirationEffectClasses` | `TArray<TSubclassOf<UGameplayEffect>>` | ReadOnly |  |
| `bRequireModifierSuccessToTriggerCues` | `bool` | ReadOnly | If true, cues will only trigger when GE modifiers succeed being applied (whether |
| `GameplayCues` | `TArray<FGameplayEffectCue>` | ReadOnly | Cues to trigger non-simulated reactions in response to this GameplayEffect such  |
| `UIData` | `TObjectPtr<class UGameplayEffectUIData>` | ReadOnly |  |
| `InheritableGameplayEffectTags` | `FInheritedTagContainer` | ReadOnly |  |
| `InheritableOwnedTagsContainer` | `FInheritedTagContainer` | ReadOnly |  |
| `InheritableBlockedAbilityTagsContainer` | `FInheritedTagContainer` | ReadOnly |  |
| `OngoingTagRequirements` | `FGameplayTagRequirements` | ReadOnly |  |
| `ApplicationTagRequirements` | `FGameplayTagRequirements` | ReadOnly |  |
| `RemovalTagRequirements` | `FGameplayTagRequirements` | ReadOnly |  |
| `RemoveGameplayEffectsWithTags` | `FInheritedTagContainer` | ReadOnly |  |
| `GrantedApplicationImmunityTags` | `FGameplayTagRequirements` | ReadOnly |  |
| `GrantedApplicationImmunityQuery` | `FGameplayEffectQuery` | ReadOnly |  |
| `RemoveGameplayEffectQuery` | `FGameplayEffectQuery` | ReadOnly |  |
| `StackingType` | `EGameplayEffectStackingType` | ReadOnly | How this GameplayEffect stacks with other instances of this same GameplayEffect |
| `StackLimitCount` | `int32` | ReadOnly | Stack limit for StackingType |
| `StackDurationRefreshPolicy` | `EGameplayEffectStackingDurationPolicy` | ReadOnly | Policy for how the effect duration should be refreshed while stacking |
| `StackPeriodResetPolicy` | `EGameplayEffectStackingPeriodPolicy` | ReadOnly | Policy for how the effect period should be reset (or not) while stacking |
| `StackExpirationPolicy` | `EGameplayEffectStackingExpirationPolicy` | ReadOnly | Policy for how to handle duration expiring on this gameplay effect |
| `GrantedAbilities` | `TArray<FGameplayAbilitySpecDef>` | ReadOnly |  |
| ... | | | +1 more |
