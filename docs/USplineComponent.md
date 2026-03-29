# USplineComponent

A spline component is a spline shape which can be used for other purposes (e.g. animating objects). It contains debug rendering capabilities. 	@see https://docs.unrealengine.com/latest/INT/Resources/ContentExamples/Blueprint_Splines

**Parent:** `UPrimitiveComponent`
**Module:** Components
**Header:** `SplineComponent.h`
**Specifiers:** `ClassGroup=Utility, ShowCategories = (Mobility`

## Properties

| Name | Type | Access | Description |
|------|------|--------|-------------|
| `Duration` | `float` | ReadWrite | Specifies the duration of the spline in seconds |
| `bStationaryEndpoints` | `bool` | ReadWrite | Whether the endpoints of the spline are considered stationary when traversing th |
| `bInputSplinePointsToConstructionScript` | `bool` | ReadWrite | Whether the spline points should be passed to the User Construction Script so th |
| `bDrawDebug` | `bool` | ReadWrite | If true, the spline will be rendered if the Splines showflag is set. |
| `DefaultUpVector` | `FVector` | ReadWrite | Default up vector in local space to be used when calculating transforms along th |
