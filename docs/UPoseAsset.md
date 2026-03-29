# UPoseAsset

Pose Asset that can be blended by weight of curves

**Parent:** `UAnimationAsset`
**Module:** Animation
**Header:** `PoseAsset.h`
**Specifiers:** `MinimalAPI, BlueprintType`

## Functions

### `RenamePose`
Renames a specific pose
```cpp
void RenamePose(const FName& OriginalPoseName, const FName& NewPoseName)
```

### `GetPoseNames` (pure)
Returns the name of all contained poses
```cpp
void GetPoseNames(TArray<FName>& PoseNames)
```

### `GetBasePoseName` (pure)
Returns base pose name, only valid when additive, NAME_None indicates reference pose
```cpp
FName GetBasePoseName()
```

### `SetBasePoseName`
Set base pose index by name, NAME_None indicates reference pose - returns true if set successfully
```cpp
bool SetBasePoseName(const FName& NewBasePoseName)
```

