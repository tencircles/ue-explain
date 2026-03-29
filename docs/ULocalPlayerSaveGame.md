# ULocalPlayerSaveGame

Abstract subclass of USaveGame that provides utility functions that let you associate a Save Game object with a specific local player. These objects can also be loaded using the functions on GameplayStatics, but you would need to call functions like InitializeSaveGame manually. For simple games, it is fine to blueprint this class directly and add parameters and override functions in blueprint, but for complicated games you will want to subclass this in native code and set up proper versioning.

**Parent:** `USaveGame`
**Module:** GameFramework
**Header:** `SaveGame.h`
**Specifiers:** `abstract, Blueprintable, BlueprintType, MinimalAPI`
