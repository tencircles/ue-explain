# UTimecodeProvider

A class responsible of fetching a timecode from a source. Note, FApp::GetTimecode and FApp::GetTimecodeFramerate should be used to retrieve the current system Timecode and Framerate.

**Parent:** `UObject`
**Module:** Engine
**Header:** `TimecodeProvider.h`
**Specifiers:** `abstract, MinimalAPI`

## Functions

### `FetchTimecode`
Fetch current timecode from its source. e.g. From hardware/network/file/etc. It is recommended to cache the fetched timecode.
```cpp
bool FetchTimecode(FQualifiedFrameTime& OutFrameTime)
```

### `FetchAndUpdate`
Update the state of the provider. Call it to ensure timecode and state are updated. It is suggested to fetch timecode from its source and cache it for the getters.
```cpp
void FetchAndUpdate()
```

### `GetFrameRate`
Return the frame rate of the frame time.
```cpp
FFrameRate GetFrameRate()
```

