# APainCausingVolume

Volume that causes damage over time to any Actor that overlaps its collision.

**Parent:** `APhysicsVolume`
**Module:** GameFramework
**Header:** `PainCausingVolume.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bPainCausing:1` | `uint32` | ReadWrite | Whether volume currently causes damage. |
| `DamagePerSec` | `float` | ReadWrite | Damage done per second to actors in this volume when bPainCausing=true |
| `DamageType` | `TSubclassOf<UDamageType>` | ReadWrite | Type of damage done |
| `PainInterval` | `float` | ReadWrite | If pain causing, time between damage applications. |
| `bEntryPain:1` | `uint32` | ReadWrite | if bPainCausing, cause pain when something enters the volume in addition to dama |
