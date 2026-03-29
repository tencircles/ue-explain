# UDamageType

A DamageType is intended to define and describe a particular form of damage and to provide an avenue for customizing responses to damage from various sources. For example, a game could make a DamageType_Fire set it up to ignite the damaged actor. DamageTypes are never instanced and should be treated as immutable data holders with static code functionality.  They should never be stateful.

**Parent:** `UObject`
**Module:** GameFramework
**Header:** `DamageType.h`
**Specifiers:** `MinimalAPI, const, Blueprintable, BlueprintType`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bCausedByWorld:1` | `uint32` | ReadWrite | True if this damagetype is caused by the world (falling off level, into lava, et |
| `bScaleMomentumByMass:1` | `uint32` | ReadWrite | True to scale imparted momentum by the receiving pawn's mass for pawns using cha |
| `1` | `uint32 bRadialDamageVelChange :` | ReadWrite | When applying radial impulses, whether to treat as impulse or velocity change. |
| `DamageImpulse` | `float` | ReadWrite | The magnitude of impulse to apply to the Actors damaged by this type. |
| `DestructibleImpulse` | `float` | ReadWrite | How large the impulse should be applied to destructible meshes |
| `DestructibleDamageSpreadScale` | `float` | ReadWrite | How much the damage spreads on a destructible mesh |
| `DamageFalloff` | `float` | ReadWrite | Damage fall-off for radius damage (exponent).  Default 1.0=linear, 2.0=square of |
