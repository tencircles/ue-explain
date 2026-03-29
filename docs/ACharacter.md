# ACharacter

Characters are Pawns that have a mesh, collision, and built-in movement logic. They are responsible for all physical interaction between the player or AI and the world, and also implement basic networking and input models. They are designed for a vertically-oriented player representation that can walk, jump, fly, and swim through the world using CharacterMovementComponent. @see APawn, UCharacterMovementComponent @see https://docs.unrealengine.com/latest/INT/Gameplay/Framework/Pawn/Character

**Parent:** `APawn`
**Module:** GameFramework
**Header:** `Character.h`
**Specifiers:** `config=Game, BlueprintType, meta=(ShortTooltip="A character is a type of Pawn that includes the ability to walk around."`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Mesh` | `TObjectPtr<USkeletalMeshComponent>` | ReadOnly | The main skeletal mesh associated with this Character (optional sub-object). |
| `CharacterMovement` | `TObjectPtr<UCharacterMovementComponent>` | ReadOnly | Movement component used for movement logic in various movement modes (walking, f |
| `CapsuleComponent` | `TObjectPtr<UCapsuleComponent>` | ReadOnly | The CapsuleComponent being used for movement collision (by CharacterMovement). A |
| `CrouchedEyeHeight` | `float` | ReadWrite | Default crouched eye height |
| `bIsCrouched:1` | `uint8` | ReadOnly | Set by character movement to specify that this Character is currently crouched. |
| `bPressedJump:1` | `uint8` | ReadOnly | When true, player wants to jump |
| `1` | `uint8 bWasJumping :` | ReadOnly | Tracks whether or not the character was already jumping last frame. |
| `JumpKeyHoldTime` | `float` | ReadOnly | Jump key Held Time. This is the time that the player has held the jump key, in s |
| `JumpForceTimeRemaining` | `float` | ReadOnly | Amount of jump force time remaining, if JumpMaxHoldTime > 0. |
| `ProxyJumpForceStartedTime` | `float` | ReadOnly | Track last time a jump force started for a proxy. |
| `JumpMaxHoldTime` | `float` | ReadWrite | The max time the jump key can be held. Note that if StopJumping() is not called  |
| `JumpMaxCount` | `int32` | ReadWrite | The max number of jumps the character can perform. Note that if JumpMaxHoldTime  |
| `JumpCurrentCount` | `int32` | ReadOnly | Tracks the current number of jumps performed. This is incremented in CheckJumpIn |
| `JumpCurrentCountPreJump` | `int32` | ReadOnly | Represents the current number of jumps performed before CheckJumpInput modifies  |

## Functions

### `GetBaseTranslationOffset`
Get the saved translation offset of mesh. This is how much extra offset is applied from the center of the capsule.
```cpp
FVector GetBaseTranslationOffset()
```

### `GetBaseRotationOffsetRotator`
Get the saved rotation offset of mesh. This is how much extra rotation is applied from the capsule rotation.
```cpp
FRotator GetBaseRotationOffsetRotator()
```

