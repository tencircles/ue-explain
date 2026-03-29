# UWidgetComponent

The widget component provides a surface in the 3D environment on which to render widgets normally rendered to the screen. Widgets are first rendered to a render target, then that render target is displayed in the world. Material Properties set by this component on whatever material overrides the default. SlateUI [Texture] BackColor [Vector] TintColorAndOpacity [Vector] OpacityFromTexture [Scalar]

**Parent:** `UMeshComponent`
**Module:** UMG
**Header:** `WidgetComponent.h`
**Specifiers:** `Blueprintable, ClassGroup="UserInterface", hidecategories=(Object,Activation,"Components|Activation",Sockets,Base,Lighting,LOD,Mesh`

## Functions

### `GetManuallyRedraw`
@see bManuallyRedraw
```cpp
bool GetManuallyRedraw()
```

### `GetTwoSided`
Gets whether the widget is two-sided or not
```cpp
bool GetTwoSided()
```

### `GetTickWhenOffscreen`
Gets whether the widget ticks when offscreen or not
```cpp
bool GetTickWhenOffscreen()
```

### `SetTickWhenOffscreen`
Sets whether the widget ticks when offscreen or not
```cpp
void SetTickWhenOffscreen(const bool bWantTickWhenOffscreen)
```

### `GetPivot`
Returns the pivot point where the UI is rendered about the origin.
```cpp
FVector2D GetPivot()
```

### `SetPivot`
```cpp
void SetPivot(const FVector2D& InPivot)
```

### `GetDrawAtDesiredSize`
```cpp
bool GetDrawAtDesiredSize()
```

### `SetDrawAtDesiredSize`
```cpp
void SetDrawAtDesiredSize(bool bInDrawAtDesiredSize)
```

### `GetRedrawTime`
```cpp
float GetRedrawTime()
```

### `SetRedrawTime`
```cpp
void SetRedrawTime(float InRedrawTime)
```

### `GetWidgetSpace`
```cpp
EWidgetSpace GetWidgetSpace()
```

### `SetWidgetSpace`
```cpp
void SetWidgetSpace(EWidgetSpace NewSpace)
```

### `GetGeometryMode`
@see EWidgetGeometryMode, @see GetCylinderArcAngle()
```cpp
EWidgetGeometryMode GetGeometryMode()
```

### `SetGeometryMode`
```cpp
void SetGeometryMode(EWidgetGeometryMode InGeometryMode)
```

### `GetCylinderArcAngle`
Defines the curvature of the widget component when using EWidgetGeometryMode::Cylinder; ignored otherwise.
```cpp
double GetCylinderArcAngle()
```

### `SetCylinderArcAngle`
Defines the curvature of the widget component when using EWidgetGeometryMode::Cylinder; ignored otherwise.
```cpp
void SetCylinderArcAngle(const double InCylinderArcAngle)
```

### `GetWindowFocusable`
@see bWindowFocusable
```cpp
bool GetWindowFocusable()
```

### `GetWindowVisiblility`
Gets the visibility of the virtual window created to host the widget focusable.
```cpp
EWindowVisibility GetWindowVisiblility()
```

