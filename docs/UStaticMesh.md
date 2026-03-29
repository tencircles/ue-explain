# UStaticMesh

A StaticMesh is a piece of geometry that consists of a static set of polygons. Static Meshes can be translated, rotated, and scaled, but they cannot have their vertices animated in any way. As such, they are more efficient to render than other types of geometry such as USkeletalMesh, and they are often the basic building block of levels created in the engine. @see https://docs.unrealengine.com/latest/INT/Engine/Content/Types/StaticMeshes @see AStaticMeshActor, UStaticMeshComponent

**Parent:** `UStreamableRenderAsset`
**Module:** Engine
**Header:** `StaticMesh.h`
**Specifiers:** `hidecategories=Object, customconstructor, MinimalAPI, BlueprintType, config=Engine`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `StaticMeshPaintSupport` | `EStaticMeshPaintSupport` | ReadWrite | Whether to support per instance texture color mesh painting on components using  |
| `LODForCollision` | `int32` | ReadWrite | Specifies which mesh LOD to use for complex (per-poly) collision. 	Sometimes it  |

## Functions

### `IsLODScreenSizeAutoComputed`
```cpp
bool IsLODScreenSizeAutoComputed()
```

### `GetMinimumLODForQualityLevels` (pure)
```cpp
void GetMinimumLODForQualityLevels(TMap<FName, int32>& QualityLevelMinimumLODs)
```

### `GetMinimumLODForQualityLevel` (pure)
```cpp
int32 GetMinimumLODForQualityLevel(const FName& QualityLevel)
```

### `SetMinLODForQualityLevels`
```cpp
void SetMinLODForQualityLevels(const TMap<EPerQualityLevels, int32>& QualityLevelMinimumLODs, int32 Default = -1)
```

### `GetMinLODForQualityLevels` (pure)
```cpp
void GetMinLODForQualityLevels(TMap<EPerQualityLevels, int32>& QualityLevelMinimumLODs, int32& Default)
```

### `GetMinimumLODForPlatforms` (pure)
```cpp
void GetMinimumLODForPlatforms(TMap<FName, int32>& PlatformMinimumLODs)
```

### `GetMinimumLODForPlatform` (pure)
```cpp
int32 GetMinimumLODForPlatform(const FName& PlatformName)
```

### `SetMinimumLODForPlatforms`
```cpp
void SetMinimumLODForPlatforms(const TMap<FName, int32>& PlatformMinimumLODs)
```

### `SetMinimumLODForPlatform`
```cpp
void SetMinimumLODForPlatform(const FName& PlatformName, int32 InMinLOD)
```

