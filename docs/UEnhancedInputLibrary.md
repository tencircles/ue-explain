# UEnhancedInputLibrary

**Parent:** `UBlueprintFunctionLibrary`
**Module:** EnhancedInput
**Header:** `EnhancedInputLibrary.h`

## Functions

### `RequestRebuildControlMappingsUsingContext`
Flag all enhanced input subsystems making use of the mapping context for reapplication of all control mappings at the end of this frame. @param Context				Mappings will be rebuilt for all subsystems utilizing this context. @param bForceImmediately		The mapping changes will be applied synchronously, rather than at the end of the frame, making them available to the input system on the same frame.
```cpp
void RequestRebuildControlMappingsUsingContext(const UInputMappingContext* Context, bool bForceImmediately = false)
```

### `BreakInputActionValue` (pure)
Breaks an ActionValue into X, Y, Z. Axes not supported by value type will be 0.
```cpp
void BreakInputActionValue(FInputActionValue InActionValue, double& X, double& Y, double& Z, EInputActionValueType& Type)
```

### `MakeInputActionValueOfType` (pure)
Builds an ActionValue from X, Y, Z. Inherits type from an existing ActionValue. Ignores axis values unused by the provided value type. @note Intended for use in Input Modifier Modify Raw overloads to modify an existing Input Action Value.
```cpp
FInputActionValue MakeInputActionValueOfType(double X, double Y, double Z, const EInputActionValueType ValueType)
```

### `MakeInputActionValue` (pure)
```cpp
FInputActionValue MakeInputActionValue(double X, double Y, double Z, const FInputActionValue& MatchValueType)
```

### `GetPlayerMappableKeySettings` (pure)
Returns the Player Mappable Key Settings owned by the Action Key Mapping or by the referenced Input Action, or nothing based of the Setting Behavior.
```cpp
UPlayerMappableKeySettings* GetPlayerMappableKeySettings(UPARAM(ref)
```

### `GetMappingName` (pure)
Returns the name of the mapping based on setting behavior used. If no name is found in the Mappable Key Settings it will return the name set in Player Mappable Options if bIsPlayerMappable is true.
```cpp
FName GetMappingName(UPARAM(ref)
```

### `IsActionKeyMappingPlayerMappable` (pure)
Returns true if this Action Key Mapping either holds a Player Mappable Key Settings or is set bIsPlayerMappable.
```cpp
bool IsActionKeyMappingPlayerMappable(UPARAM(ref)
```

### `GetBoundActionValue` (pure)
GetInputActionvalue internal accessor function for actions that have been bound to from a UEnhancedInputComponent
```cpp
FInputActionValue GetBoundActionValue(AActor* Actor, const UInputAction* Action)
```

### `Conv_InputActionValueToBool` (pure)
Interpret an InputActionValue as a boolean input
```cpp
bool Conv_InputActionValueToBool(FInputActionValue InValue)
```

### `Conv_InputActionValueToAxis1D` (pure)
Interpret an InputActionValue as a 1D axis (double) input
```cpp
double Conv_InputActionValueToAxis1D(FInputActionValue InValue)
```

### `Conv_InputActionValueToAxis2D` (pure)
Interpret an InputActionValue as a 2D axis (Vector2D) input
```cpp
FVector2D Conv_InputActionValueToAxis2D(FInputActionValue InValue)
```

### `Conv_InputActionValueToAxis3D` (pure)
Interpret an InputActionValue as a 3D axis (Vector) input
```cpp
FVector Conv_InputActionValueToAxis3D(FInputActionValue ActionValue)
```

### `Conv_InputActionValueToString` (pure)
Converts a FInputActionValue to a string
```cpp
FString Conv_InputActionValueToString(FInputActionValue ActionValue)
```

### `Conv_TriggerEventValueToString` (pure)
Converts an ETriggerEvent to a string
```cpp
FString Conv_TriggerEventValueToString(const ETriggerEvent TriggerEvent)
```

### `GetFirstPlayerMappableKeySlot` (pure)
```cpp
FPlayerMappableKeySlot& GetFirstPlayerMappableKeySlot()
```

### `GetSecondPlayerMappableKeySlot` (pure)
```cpp
FPlayerMappableKeySlot& GetSecondPlayerMappableKeySlot()
```

### `GetThirdPlayerMappableKeySlot` (pure)
```cpp
FPlayerMappableKeySlot& GetThirdPlayerMappableKeySlot()
```

### `GetFourthPlayerMappableKeySlot` (pure)
```cpp
FPlayerMappableKeySlot& GetFourthPlayerMappableKeySlot()
```

### `FlushPlayerInput`
Flushes the player controller's pressed keys @see APlayerController::FlushPressedKeys
```cpp
void FlushPlayerInput(APlayerController* PlayerController)
```

