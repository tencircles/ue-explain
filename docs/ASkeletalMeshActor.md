# ASkeletalMeshActor

SkeletalMeshActor is an instance of a USkeletalMesh in the world. Skeletal meshes are deformable meshes that can be animated and change their geometry at run-time. Skeletal meshes dragged into the level from the Content Browser are automatically converted to StaticMeshActors. @see https://docs.unrealengine.com/latest/INT/Engine/Content/Types/SkeletalMeshes @see USkeletalMesh

**Parent:** `AActor`
**Module:** Animation
**Header:** `SkeletalMeshActor.h`
**Specifiers:** `ClassGroup=ISkeletalMeshes, Blueprintable, ComponentWrapperClass, ConversionRoot, meta=(ChildCanTick`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bShouldDoAnimNotifies:1` | `uint32` | ReadWrite | Whether or not this actor should respond to anim notifies - CURRENTLY ONLY AFFEC |
| `SkeletalMeshComponent` | `TObjectPtr<class USkeletalMeshComponent>` | ReadOnly |  |
