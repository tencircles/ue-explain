# UInputModifier

**Parent:** `UObject`
**Module:** EnhancedInput
**Header:** `InputModifiers.h`
**Specifiers:** `Abstract, Blueprintable, EditInlineNew, CollapseCategories, Config = Input, defaultconfig, configdonotcheckdefaults`

## Functions

### `ModifyRaw`
ModifyRaw Will be called by each modifier in the modifier chain @param CurrentValue - The modified value returned by the previous modifier in the chain, or the base raw value if this is the first modifier in the chain.
```cpp
FInputActionValue ModifyRaw(const UEnhancedPlayerInput* PlayerInput, FInputActionValue CurrentValue, float DeltaTime)
```

