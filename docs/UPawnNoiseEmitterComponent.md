# UPawnNoiseEmitterComponent

PawnNoiseEmitterComponent tracks noise event data used by SensingComponents to hear a Pawn. This component is intended to exist on either a Pawn or its Controller. It does nothing on network clients.

**Parent:** `UActorComponent`
**Module:** Components
**Header:** `PawnNoiseEmitterComponent.h`
**Specifiers:** `ClassGroup=AI, meta=(BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `NoiseLifetime` | `float` | ReadWrite | After this amount of time, new sound events will overwrite previous sounds even  |
