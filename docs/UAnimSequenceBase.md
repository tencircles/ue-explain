# UAnimSequenceBase

**Parent:** `UAnimationAsset`
**Module:** Animation
**Header:** `AnimSequenceBase.h`
**Specifiers:** `abstract, BlueprintType, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SequenceLength` | `float` | ReadOnly |  |
| `DataModel` | `TObjectPtr<UAnimDataModel>` | ReadOnly |  |
| `DataModelInterface` | `TScriptInterface<IAnimationDataModel>` | ReadOnly | IAnimationDataModel instance containing (source) animation data |
| `Controller` | `TScriptInterface<IAnimationDataController>` | ReadOnly | UAnimDataController instance set to operate on DataModel |
