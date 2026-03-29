# ue-explain

Quick reference for UE5 classes. Auto-generated from UE 5.5 source headers.

**446 classes. Properties. Functions. Source comments. Searchable.**

## Usage

```bash
# Look up a class
python ue-explain.py ACharacter

# Search by name
python ue-explain.py --search Movement

# List all classes
python ue-explain.py --list

# Stats
python ue-explain.py --stats
```

## What's Included

Each class entry has:
- Class description (from source comments)
- Parent class
- Module and header file
- Blueprint-visible properties (type, read/write access, description)
- Blueprint-callable functions (signature, description)

## Regenerating

If you have UE source access, regenerate from headers:

```bash
# 1. Copy headers into headers/ directory
# 2. Run parser
python parse_headers.py
```

## Contributing

Entries are auto-generated and imperfect. PRs welcome to:
- Fix parsing artifacts (bitfield declarations, template types)
- Add usage examples to class entries
- Improve descriptions beyond what source comments provide
- Add "Common Pitfalls" sections

## Coverage

- GameFramework: Actor, Pawn, Character, Controller, GameMode, etc.
- Components: SceneComponent, PrimitiveComponent, MeshComponent, etc.
- Engine: World, Level, GameInstance, AssetManager, etc.
- Camera: CameraComponent, PlayerCameraManager, etc.
- Animation: AnimInstance, AnimMontage, etc.
- Enhanced Input: InputAction, InputMappingContext, etc.
- Gameplay Abilities: AbilitySystemComponent, GameplayAbility, GameplayEffect, etc.

## License

MIT. UE5 source headers are subject to Epic Games' license terms.
