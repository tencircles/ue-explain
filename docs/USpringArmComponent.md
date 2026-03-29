# USpringArmComponent

**Parent:** `USceneComponent`
**Module:** GameFramework
**Header:** `SpringArmComponent.h`
**Specifiers:** `ClassGroup=Camera, meta=(BlueprintSpawnableComponent`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `TargetArmLength` | `float` | ReadWrite | Natural length of the spring arm when there are no collisions |
| `SocketOffset` | `FVector` | ReadWrite | offset at end of spring arm; use this instead of the relative offset of the atta |
| `TargetOffset` | `FVector` | ReadWrite | Offset at start of spring, applied in world space. Use this if you want a world- |
| `ProbeSize` | `float` | ReadWrite | How big should the query probe sphere be (in unreal units) |
| `ProbeChannel` | `TEnumAsByte<ECollisionChannel>` | ReadWrite | Collision channel of the query probe (defaults to ECC_Camera) |
| `bDoCollisionTest:1` | `uint32` | ReadWrite | If true, do a collision test using ProbeChannel and ProbeSize to prevent camera  |
| `bUsePawnControlRotation:1` | `uint32` | ReadWrite | If this component is placed on a pawn, should it use the view/control rotation o |
| `1` | `uint32 bInheritPitch :` | ReadWrite | Should we inherit pitch from parent component. Does nothing if using Absolute Ro |
| `1` | `uint32 bInheritYaw :` | ReadWrite | Should we inherit yaw from parent component. Does nothing if using Absolute Rota |
| `1` | `uint32 bInheritRoll :` | ReadWrite | Should we inherit roll from parent component. Does nothing if using Absolute Rot |
| `1` | `uint32 bEnableCameraLag :` | ReadWrite | If true, camera lags behind target position to smooth its movement. @see CameraL |
| `1` | `uint32 bEnableCameraRotationLag :` | ReadWrite | If true, camera lags behind target rotation to smooth its movement. @see CameraR |
| `1` | `uint32 bUseCameraLagSubstepping :` | ReadWrite | If bUseCameraLagSubstepping is true, sub-step camera damping so that it handles  |
| `1` | `uint32 bDrawDebugLagMarkers :` | ReadWrite | If true and camera location lag is enabled, draws markers at the camera target ( |
| `CameraLagSpeed` | `float` | ReadWrite | If bEnableCameraLag is true, controls how quickly camera reaches target position |
| `CameraRotationLagSpeed` | `float` | ReadWrite | If bEnableCameraRotationLag is true, controls how quickly camera reaches target  |
| `CameraLagMaxTimeStep` | `float` | ReadWrite | Max time step used when sub-stepping camera lag. |
| `CameraLagMaxDistance` | `float` | ReadWrite | Max distance the camera target may lag behind the current location. If set to ze |
| `1` | `uint32 bClampToMaxPhysicsDeltaTime :` | ReadWrite | If true AND the view target is simulating using physics then use the same max ti |
