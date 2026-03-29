# UPostBufferUpdate

Widget that when drawn, will trigger the slate post buffer to update. Does not draw anything itself. This allows for you to perform layered UI / sampling effects with the GetSlatePost material functions, by placing this widget after UI you would like to be processed / sampled is drawn. No Children

**Parent:** `UWidget`
**Module:** UMG
**Header:** `PostBufferUpdate.h`
**Specifiers:** `MinimalAPI`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `bPerformDefaultPostBufferUpdate` | `bool` | ReadWrite | True if we should do the default post buffer update of the scene before any UI.  |
