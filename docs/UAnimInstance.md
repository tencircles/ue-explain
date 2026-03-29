# UAnimInstance

**Parent:** `UObject`
**Module:** Animation
**Header:** `AnimInstance.h`
**Specifiers:** `transient, Blueprintable, hideCategories=AnimInstance, BlueprintType, Within=SkeletalMeshComponent, MinimalAPI`

## Functions

### `GetReceiveNotifiesFromLinkedInstances` (pure)
Get whether to process notifies from any linked anim instances
```cpp
bool GetReceiveNotifiesFromLinkedInstances()
```

### `SetReceiveNotifiesFromLinkedInstances`
Set whether to process notifies from any linked anim instances
```cpp
void SetReceiveNotifiesFromLinkedInstances(bool bSet)
```

### `GetPropagateNotifiesToLinkedInstances` (pure)
Get whether to propagate notifies to any linked anim instances
```cpp
bool GetPropagateNotifiesToLinkedInstances()
```

### `SetPropagateNotifiesToLinkedInstances`
Set whether to propagate notifies to any linked anim instances
```cpp
void SetPropagateNotifiesToLinkedInstances(bool bSet)
```

### `IsUsingMainInstanceMontageEvaluationData`
```cpp
bool IsUsingMainInstanceMontageEvaluationData()
```

### `SetUseMainInstanceMontageEvaluationData`
```cpp
void SetUseMainInstanceMontageEvaluationData(bool bSet)
```

