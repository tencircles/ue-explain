# UDataTable

Imported spreadsheet table.

**Parent:** none
**Module:** Engine
**Header:** `DataTable.h`
**Specifiers:** `MinimalAPI, BlueprintType, AutoExpandCategories = "DataTable,ImportOptions", Meta = (LoadBehavior = "LazyOnDemand"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `DataTable` | `TObjectPtr<const UDataTable>` | ReadWrite | Pointer to table we want a row from |
| `RowName` | `FName` | ReadWrite | Name of row in the table that we want |
| `DataTable` | `TObjectPtr<const class UDataTable>` | ReadWrite | Pointer to table we want a row from |
| `ColumnName` | `FName` | ReadWrite | Name of column in the table that we want |
| `RowContents` | `FName` | ReadWrite | Contents of rows in the table that we want |
