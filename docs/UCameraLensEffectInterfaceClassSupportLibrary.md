# UCameraLensEffectInterfaceClassSupportLibrary

**Parent:** `UBlueprintFunctionLibrary`
**Module:** Camera
**Header:** `CameraLensEffectInterface.h`

## Functions

### `GetInterfaceClass` (pure)
Returns the class represented by this lens effect wrapper...
```cpp
TSubclassOf<AActor> GetInterfaceClass(const FCameraLensInterfaceClassSupport& CameraLens)
```

### `IsInterfaceClassValid`
Check whether or not the interface class is valid
```cpp
void IsInterfaceClassValid(const FCameraLensInterfaceClassSupport& CameraLens, EInterfaceValidResult& Result)
```

### `IsInterfaceValid`
Evaluate the live interface to see if it is a valid reference.
```cpp
void IsInterfaceValid(const TScriptInterface<ICameraLensEffectInterface>& CameraLens, EInterfaceValidResult& Result)
```

### `SetInterfaceClass`
Set the represented class of the passed in variable. Note: Check the tooltips on the individual pins. You cannot bypass the validation by connecting a wires to this node!! @param Class MUST implement CameraLensEffectInterface - when connecting variables to the input, take care that the input class does in fact implement the interface. @param Var The wrapper (for validation purposes) of the lens effect class.
```cpp
void SetInterfaceClass(UPARAM(meta = (MustImplement = "CameraLensEffectInterface")
```

