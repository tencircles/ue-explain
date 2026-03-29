# ADefaultPawn

DefaultPawn implements a simple Pawn with spherical collision and built-in flying movement. @see UFloatingPawnMovement

**Parent:** `APawn`
**Module:** GameFramework
**Header:** `DefaultPawn.h`
**Specifiers:** `config=Game, Blueprintable, BlueprintType, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `BaseTurnRate` | `float` | ReadOnly | Base turn rate, in deg/sec. Other scaling may affect final turn rate. |
| `BaseLookUpRate` | `float` | ReadOnly | Base lookup rate, in deg/sec. Other scaling may affect final lookup rate. |
| `MovementComponent` | `TObjectPtr<UPawnMovementComponent>` | ReadOnly | DefaultPawn movement component |
| `CollisionComponent` | `TObjectPtr<USphereComponent>` | ReadOnly | DefaultPawn collision component |
| `MeshComponent` | `TObjectPtr<UStaticMeshComponent>` | ReadOnly | The mesh associated with this Pawn. |
| `bAddDefaultMovementBindings:1` | `uint32` | ReadOnly | If true, adds default input bindings for movement and camera look. |
