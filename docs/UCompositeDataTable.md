# UCompositeDataTable

Data table composed of a stack of other data tables.

**Parent:** none
**Module:** Engine
**Header:** `CompositeDataTable.h`
**Specifiers:** `MinimalAPI, BlueprintType, hideCategories=(ImportOptions,ImportSource`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `ParentTables` | `TArray<TObjectPtr<UDataTable>>` | ReadOnly | Parent tables Tables with higher indices override data in tables with lower indi |
