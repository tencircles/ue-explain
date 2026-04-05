# Fab Listing: UE Explain

## Title
UE Explain - UE5 Class Reference for AI Agents

## Tagline
446 UE5 class entries. Properties, functions, descriptions. Instant context for any engine class. Free and open source.

## Category
Tools & Plugins > Engine Tools

## Price
Free

## Tags
Reference, Documentation, Classes, API, UE5, AI, MCP, Editor Tools, Learning

## Description

UE Explain is a searchable reference of 446 UE5 classes, auto-generated from engine source headers. Properties, functions, parent classes, modules, and source comments, all in one place.

Built for AI coding agents that need engine context, but useful for any developer who wants quick lookups without opening the docs site.

**What's included per class:**
- Class description (from source comments)
- Parent class
- Module and header file
- Blueprint-visible properties (type, read/write access, description)
- Blueprint-callable functions (signature, description)

**Usage:**
```
python ue-explain.py ACharacter
python ue-explain.py --search Movement
python ue-explain.py --list
python ue-explain.py --stats
```

**Coverage:**
- GameFramework: Actor, Pawn, Character, Controller, GameMode
- Components: SceneComponent, PrimitiveComponent, MeshComponent
- Engine: World, Level, GameInstance, AssetManager
- Camera: CameraComponent, PlayerCameraManager
- Animation: AnimInstance, AnimMontage
- Enhanced Input: InputAction, InputMappingContext
- Gameplay Abilities: AbilitySystemComponent, GameplayAbility, GameplayEffect

**Requirements:**
- Python 3.10+

**Also from Silent Factory:**
- Unreal MCP ($19.99): 140 tools for full Blueprint read/write, level editing, materials, animation, and more.

## Technical Details

Features:
- 446 UE5 class reference entries
- Searchable by name or keyword
- Auto-generated from UE 5.5 source headers
- Regeneratable if you have UE source access
- Python CLI

Number of Blueprints: 0
Number of C++ Classes: 0
Network Replicated: No
Supported Development Platforms: Windows, Mac, Linux
Documentation: https://github.com/tencircles/ue-explain
