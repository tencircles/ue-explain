# ADebugCameraController

Camera controller that allows you to fly around a level mostly unrestricted by normal movement rules. To turn it on, please press Alt+C or both (left and right) analogs on XBox pad, or use the "ToggleDebugCamera" console command. Check the debug camera bindings in DefaultPawn.cpp for the camera controls.

**Parent:** none
**Module:** Engine
**Header:** `DebugCameraController.h`
**Specifiers:** `config=Game, MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `SpeedScale` | `float` | ReadOnly | Allows control over the speed of the spectator pawn. This scales the speed based |
| `InitialMaxSpeed` | `float` | ReadOnly | Initial max speed of the spectator pawn when we start possession. |
| `InitialAccel` | `float` | ReadOnly | Initial acceleration of the spectator pawn when we start possession. |
| `InitialDecel` | `float` | ReadOnly | Initial deceleration of the spectator pawn when we start possession. |
