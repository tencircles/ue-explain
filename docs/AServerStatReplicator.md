# AServerStatReplicator

Class used to replicate server "stat net" data over. For server only values, the client data is is overwritten when bUpdateStatNet == true. For data that both the client and server set, the server data will only overwrite if bUpdateStatNet == true && bOverwriteClientStats == true.

**Parent:** none
**Module:** Engine
**Header:** `ServerStatReplicator.h`
**Specifiers:** `BlueprintType, MinimalAPI`
