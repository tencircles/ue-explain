# UEnhancedInputPlatformData

A base class that can be used to store platform specific data for Enhanced Input. Make a subclass of this to add some additional options for per-platform settings

**Parent:** `UObject`
**Module:** EnhancedInput
**Header:** `EnhancedInputPlatformSettings.h`
**Specifiers:** `Abstract, Blueprintable, ClassGroup = Input, meta = (Category = "EnhancedInput"`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `MappingContextRedirects` | `TMap<TObjectPtr<const UInputMappingContext>, TObjectPtr<const UInputMappingContext>>` | ReadOnly | Maps one Input Mapping Context to another. This can be used to replace specific  |
