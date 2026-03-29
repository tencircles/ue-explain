# ATriggerBase

An actor used to generate collision events (begin/end overlap) in the level.

**Parent:** `AActor`
**Module:** Engine
**Header:** `TriggerBase.h`
**Specifiers:** `ClassGroup=Common, abstract, ConversionRoot, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `CollisionComponent` | `TObjectPtr<UShapeComponent>` | ReadOnly | Shape component used for collision |
| `SpriteComponent` | `TObjectPtr<UBillboardComponent>` | ReadOnly | Billboard used to see the trigger in the editor |
