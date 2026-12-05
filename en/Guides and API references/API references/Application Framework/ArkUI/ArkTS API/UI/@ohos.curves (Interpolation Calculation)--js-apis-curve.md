---
title: "@ohos.curves (Interpolation Calculation)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-curve
fileName: js-apis-curve
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:34"
---
# @ohos.curves (Interpolation Calculation)

This module provides the capability of setting interpolation curves for animations, which is used to construct step curve objects, cubic Bézier curve objects, spring curve objects, spring animation curve objects, responsive spring animation curve objects, interpolating spring curve objects, and custom curve objects.

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { curves } from '@kit.ArkUI';
```

#### curves.initCurve9+

initCurve(curve?: Curve): ICurve

Implements initialization for the interpolation curve, which is used to create an interpolation curve based on the input parameter.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| curve | [Curve](#curve) | No | Curve type. Default value: **Curve.Linear** |

**Return value**

| Type | Description |
| --- | --- |
| [ICurve](#icurve9) | Interpolation object of the curve. You can use the **interpolate** method to obtain the interpolation at a specified normalized time point. |

#### Curve

Defines an interpolation curve. For details about the curves and animations, see [Bezier Curve](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/animation-attributes-0000001797117229#section18901156102713).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Linear | 0 | The animation speed keeps unchanged. |
| Ease | 1 | The animation starts at a low speed and then accelerates. It slows down before the animation ends. The cubic-bezier curve (0.25, 0.1, 0.25, 1.0) is used. |
| EaseIn | 2 | The animation starts at a low speed and then picks up speed until the end. The cubic-bezier curve (0.42, 0.0, 1.0, 1.0) is used. |
| EaseOut | 3 | The animation ends at a low speed. The cubic-bezier curve (0.0, 0.0, 0.58, 1.0) is used. |
| EaseInOut | 4 | The animation starts and ends at a low speed. The cubic-bezier curve (0.42, 0.0, 0.58, 1.0) is used. |
| FastOutSlowIn | 5 | The animation uses the standard cubic-bezier curve (0.4, 0.0, 0.2, 1.0). |
| LinearOutSlowIn | 6 | The animation uses the deceleration cubic-bezier curve (0.0, 0.0, 0.2, 1.0). |
| FastOutLinearIn | 7 | The animation uses the acceleration cubic-bezier curve (0.4, 0.0, 1.0, 1.0). |
| ExtremeDeceleration | 8 | The animation uses the extreme deceleration cubic-bezier curve (0.0, 0.0, 0.0, 1.0). |
| Sharp | 9 | The animation uses the sharp cubic-bezier curve (0.33, 0.0, 0.67, 1.0). |
| Rhythm | 10 | The animation uses the rhythm cubic-bezier curve (0.7, 0.0, 0.2, 1.0). |
| Smooth | 11 | The animation uses the smooth cubic-bezier curve (0.4, 0.0, 0.4, 1.0). |
| Friction | 12 | The animation uses the damping cubic-bezier curve (0.2, 0.0, 0.2, 1.0). |

**Example**

```
import { curves } from '@kit.ArkUI';
curves.initCurve(Curve.EaseIn); // Create a default ease-in curve, where the interpolation starts slowly and then picks up speed.
```

#### curves.stepsCurve9+

stepsCurve(count: number, end: boolean): ICurve

Constructs a step curve object, which divides the animation process into several equal intervals, with a step change occurring at the start or end of each interval.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| count | number | Yes | Number of steps. The value must be a positive integer. Value range: [1, +∞) **NOTE** If a value less than 1 is set, the value **1** is used. If a non-integer value is passed, the value is rounded down. |
| end | boolean | Yes | Whether the step change occurs at the start or end of each interval. - **true**: The step change occurs at the end of each interval. - **false**: The step change occurs at the start of each interval. |

**Return value**

| Type | Description |
| --- | --- |
| [ICurve](#icurve9) | Interpolation object of the curve. You can use the **interpolate** method to obtain the interpolation at a specified normalized time point. |

**Example**

```
import { curves } from '@kit.ArkUI';
curves.stepsCurve(9, true);  // Create a step curve.
```

#### curves.cubicBezierCurve9+

cubicBezierCurve(x1: number, y1: number, x2: number, y2: number): ICurve

Creates a cubic Bézier curve object. The x-coordinates (x1 and x2) of the two control points of the curve must be from 0 to 1.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x1 | number | Yes | X coordinate of the first point on the Bezier curve. Value range: [0, 1] **NOTE** A value less than 0 is treated as **0**. A value greater than 1 is treated as **1**. |
| y1 | number | Yes | Y coordinate of the first point on the Bezier curve. Value range: (-∞, +∞) **NOTE** If the value is within the range of [0, 1], the curve does not exceed the start and end values of the animation. If the value is not within the range of [0, 1], the curve exceeds the start and end values during the animation. |
| x2 | number | Yes | X coordinate of the second point on the Bezier curve. Value range: [0, 1] **NOTE** A value less than 0 is treated as **0**. A value greater than 1 is treated as **1**. |
| y2 | number | Yes | Y coordinate of the second point on the Bezier curve. Value range: (-∞, +∞) **NOTE** If the value is within the range of [0, 1], the curve does not exceed the start and end values of the animation. If the value is not within the range of [0, 1], the curve exceeds the start and end values during the animation. |

**Return value**

| Type | Description |
| --- | --- |
| [ICurve](#icurve9) | Interpolation object of the curve. You can use the **interpolate** method to obtain the interpolation at a specified normalized time point. |

**Example**

```
import { curves } from '@kit.ArkUI';
curves.cubicBezierCurve(0.1, 0.0, 0.1, 1.0); // Create a cubic Bézier curve.
```

#### curves.springCurve9+

springCurve(velocity: number, mass: number, stiffness: number, damping: number): ICurve

Creates a spring curve. The curve shape is subject to the spring parameters, and the animation duration is subject to the duration parameter in the animation parameters.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| velocity | number | Yes | Initial velocity. It is applied by external factors to the spring animation, designed to help ensure the smooth transition from the previous motion state. The velocity is the normalized velocity, and its value is equal to the actual velocity at the beginning of the animation divided by the animation attribute change value. Value range: (-∞, +∞) |
| mass | number | Yes | Mass, which influences the inertia in the spring system. The greater the mass, the greater the amplitude of the oscillation, and the slower the speed of restoring to the equilibrium position. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |
| stiffness | number | Yes | Stiffness. It is the degree to which an object deforms by resisting the force applied. In a spring system, the greater the stiffness, the stronger the ability to resist deformation, and the faster the speed of restoring to the equilibrium position. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |
| damping | number | Yes | Damping. The damping coefficient in a spring system is used to describe the oscillation and attenuation of the system after being disturbed. The larger the damping, the smaller the number of oscillations of elastic motion, and the smaller the oscillation amplitude. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |

**Return value**

| Type | Description |
| --- | --- |
| [ICurve](#icurve9) | Interpolation object of the curve. You can use the **interpolate** method to obtain the interpolation at a specified normalized time point. |

**Example**

```
import { curves } from '@kit.ArkUI';
curves.springCurve(10, 1, 228, 30); // Create a spring curve.
```

#### curves.springMotion9+

springMotion(response?: number, dampingFraction?: number, overlapDuration?: number): ICurve

Creates a spring animation curve. Unlike [curves.springCurve](#curvesspringcurve9), which uses spring physics parameters, **springMotion** uses responsive parameters to construct a curve and supports velocity inheritance between animations. It is recommended for continuous spring animations that require velocity inheritance. If multiple spring animations are applied to the same attribute of an object, each animation replaces their predecessor and inherits the velocity.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| response | number | No | Duration of one complete oscillation. Default value: **0.55** Unit: s Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the default value **0.55** is used. |
| dampingFraction | number | No | Damping coefficient. **0**: undamped. In this case, the spring oscillates forever. > 0 and < 1: underdamped. In this case, the spring overshoots the equilibrium position. **1**: critically damped. > 1: overdamped. In this case, the spring approaches equilibrium gradually. Default value: **0.825** Value range: [0, +∞) **NOTE** A value less than 0 evaluates to the default value **0.825**. |
| overlapDuration | number | No | Duration for animations to overlap, in seconds. When animation inheritance occurs and the responses of the two spring animations are inconsistent, the response parameter smoothly transitions within the duration specified by **overlapDuration**. If **overlapDuration** is set to **0**, the response parameter does not smoothly transition but immediately switches to the new response value. Default value: **0** Unit: s Value range: [0, +∞) **NOTE** A value less than 0 evaluates to the default value **0**. The spring animation curve is physics-based. Its duration depends on the **springMotion** parameters and the previous velocity, rather than the **duration** parameter in [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty), [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation), and [pageTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation). The time cannot be normalized. Therefore, the interpolation cannot be obtained using the **interpolate** API of the curve. |

**Return value**

| Type | Description |
| --- | --- |
| [ICurve](#icurve9) | Curve. **NOTE** The spring animation curve is physics-based. Its duration depends on the **springMotion** parameters and the previous velocity, rather than the **duration** parameter in [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty), [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation), or [pageTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation). The time cannot be normalized. Therefore, the interpolation cannot be obtained using the [interpolate](#interpolate9) function of the curve. |

**Example**

```
import { curves } from '@kit.ArkUI';
curves.springMotion(); // Create a spring animation curve with default settings.
curves.springMotion(0.5); // Create a spring animation curve with the specified response value.
curves.springMotion(0.5, 0.6); // Create a spring animation curve with the specified response and dampingFraction values.
curves.springMotion(0.5, 0.6, 0); // Create a spring animation curve with the specified parameter values.
```

#### curves.responsiveSpringMotion9+

responsiveSpringMotion(response?: number, dampingFraction?: number, overlapDuration?: number): ICurve

Creates a responsive spring animation curve. It is a special case of [springMotion](#curvesspringmotion9), with the only difference in the default values. It can be used together with **springMotion**.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| response | number | No | See **response** in **springMotion**. Default value: **0.15** Unit: s Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the default value **0.15** is used. |
| dampingFraction | number | No | See **dampingFraction** in **springMotion**. Default value: **0.86** Value range: [0, +∞) **NOTE** A value less than 0 evaluates to the default value **0.86**. |
| overlapDuration | number | No | See **overlapDuration** in **springMotion**. When **overlapDuration** is set to **0**, the **response** parameter does not undergo a smooth transition. Instead, it immediately switches to the new response value. Default value: **0.25** Unit: s Value range: [0, +∞) **NOTE** A value less than 0 evaluates to the default value **0.25**. **ResponsiveSpringMotion** is a special case of **springMotion**, with the only difference in the default values. To apply custom settings for a spring animation, you are advised to use **springMotion**. When using **responsiveSpringMotion**, you are advised to retain the default settings. The duration of the responsive spring animation depends on the **responsiveSpringMotion** parameters and the previous velocity, rather than the duration parameter in [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty), [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation), and [pageTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation). In addition, the interpolation cannot be obtained using the **interpolate** API of the curve. |

**Return value**

| Type | Description |
| --- | --- |
| [ICurve](#icurve9) | Curve. **NOTE** 1. To apply custom settings for a spring animation, you are advised to use **springMotion**. When using **responsiveSpringMotion**, you are advised to retain the default settings. 2. The duration of the responsive spring animation depends on the **responsiveSpringMotion** parameters and the previous velocity, rather than the duration parameter in [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty), [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation), or [pageTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation). In addition, the interpolation cannot be obtained using the [interpolate](#interpolate9) function of the curve. |

**Example**

```
import { curves } from '@kit.ArkUI';
curves.responsiveSpringMotion(); // Create a responsive spring animation curve with default settings.
```

#### curves.interpolatingSpring10+

interpolatingSpring(velocity: number, mass: number, stiffness: number, damping: number): ICurve

Creates an interpolating spring curve animated from 0 to 1. The actual animation value is calculated based on the curve. The animation duration is subject to the curve parameters, rather than the duration parameter in the animation parameters.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| velocity | number | Yes | Initial velocity. It is applied by external factors to the spring animation, designed to help ensure the smooth transition from the previous motion state. The velocity is the normalized velocity, and its value is equal to the actual velocity at the beginning of the animation divided by the animation attribute change value. Value range: (-∞, +∞) |
| mass | number | Yes | Mass, which influences the inertia in the spring system. The greater the mass, the greater the amplitude of the oscillation, and the slower the speed of restoring to the equilibrium position. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |
| stiffness | number | Yes | Stiffness. It is the degree to which an object deforms by resisting the force applied. In a spring system, the greater the stiffness, the stronger the ability to resist deformation, and the faster the speed of restoring to the equilibrium position. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |
| damping | number | Yes | Damping. The damping coefficient in a spring system is used to describe the oscillation and attenuation of the system after being disturbed. The larger the damping, the smaller the number of oscillations of elastic motion, and the smaller the oscillation amplitude. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |

**Return value**

| Type | Description |
| --- | --- |
| [ICurve](#icurve9) | Curve. Note: The spring animation curve is physics-based. Its duration depends on the **interpolatingSpring** parameters, rather than the **duration** parameter in [animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty), [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-explicit-animation), or [pageTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation). The time cannot be normalized. Therefore, the interpolation cannot be obtained using the [interpolate](#interpolate9) function of the curve. |

**Example**

```
import { curves } from '@kit.ArkUI';
curves.interpolatingSpring(10, 1, 228, 30); // Create an interpolating spring curve whose duration is subject to spring parameters.
```

#### curves.customCurve10+

customCurve(interpolate: (fraction: number) => number): ICurve

Constructs a custom curve object. You can determine the shape of the curve by customizing the interpolation function.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| interpolate | (fraction: number) => number | Yes | Custom interpolation callback. The **fraction** parameter is the input **x** value for interpolation calculation, indicating the normalized time position of the animation. Value range: [0, 1]. The return value is the y value of the curve. Value range: (-∞, +∞) **NOTE** If **fraction** is **0**, the return value **0** corresponds to the animation start point; any other return value means that the animation jumps at the start point. If **fraction** is **1**, the return value **1** corresponds to the animation end point; any other return value means that the end value of the animation is not the value of the state variable, which will result in an effect of transition from that end value to the value of the state variable. |

**Return value**

| Type | Description |
| --- | --- |
| [ICurve](#icurve9) | Interpolation object of the curve. You can use the **interpolate** method to obtain the interpolation at a specified normalized time point. |

**Example**

```
import { curves } from '@kit.ArkUI';
let interpolate = (fraction: number): number => {
  return Math.sqrt(fraction);
};
let curve = curves.customCurve(interpolate); // Create a custom interpolation curve.
```

#### ICurve9+

Represents a curve object. Different types of curve objects can be created using APIs in this module, including [curves.initCurve](#curvesinitcurve9), [curves.stepsCurve](#curvesstepscurve9), [curves.cubicBezierCurve](#curvescubicbeziercurve9), [curves.springCurve](#curvesspringcurve9), [curves.springMotion](#curvesspringmotion9), [curves.responsiveSpringMotion](#curvesresponsivespringmotion9), [curves.interpolatingSpring](#curvesinterpolatingspring10), and [curves.customCurve](#curvescustomcurve10). You can invoke the member method [interpolate](#interpolate9) through the curve object. The spring animation curves created by **springMotion**, **responsiveSpringMotion**, and **interpolatingSpring** are physical curves. The time cannot be normalized, and the interpolation cannot be obtained using the **interpolate** function.

#### interpolate9+

interpolate(fraction: number): number

Calculates the interpolation value along the curve at the specified normalized time point. For physical curves created by **springMotion**, **responsiveSpringMotion**, and **interpolatingSpring**, the time cannot be normalized, and no valid interpolation value can be obtained by calling the **interpolate** function.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fraction | number | Yes | Current normalized time. Value range: [0, 1]. **NOTE** A value less than 0 is treated as **0**. A value greater than 1 is treated as **1**. For spring animation curves created by **springMotion**, **responsiveSpringMotion**, and **interpolatingSpring**, the time cannot be normalized. In this case, this parameter is meaningless, and no valid interpolation can be obtained using the **interpolate** function. |

**Return value**

| Type | Description |
| --- | --- |
| number | Curve interpolation corresponding to the normalized time point. |

**Example**

```
import { curves } from '@kit.ArkUI'
let curveValue = curves.initCurve(Curve.EaseIn); // Create an ease-in curve.
let interpolatedValue: number = curveValue.interpolate(0.5); // Calculate the interpolation for half of the time.
```

#### curves.init(deprecated)

init(curve?: Curve): string

Implements initialization for the interpolation curve, which is used to create an interpolation curve based on the input parameter.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [curves.initCurve](#curvesinitcurve9) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| curve | [Curve](#curve) | No | Curve type. Default value: **Curve.Linear** |

**Return value**

| Type | Description |
| --- | --- |
| string | Interpolation curve object. |

#### curves.steps(deprecated)

steps(count: number, end: boolean): string

Constructs a step curve object, which divides the animation time into a specified number of intervals. The attribute value remains unchanged within each interval and changes at the interval boundaries.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [curves.stepsCurve](#curvesstepscurve9) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| count | number | Yes | Number of steps. The value must be a positive integer. Value range: [1, +∞) **NOTE** A value less than 1 evaluates to the value **1**. |
| end | boolean | Yes | Whether the step change occurs at the start or end of each interval. - **true**: The step change occurs at the end of each interval. - **false**: The step change occurs at the start of each interval. |

**Return value**

| Type | Description |
| --- | --- |
| string | Step curve object. |

#### curves.cubicBezier(deprecated)

cubicBezier(x1: number, y1: number, x2: number, y2: number): string

Creates a cubic Bézier curve object. The x-coordinates (x1 and x2) of the two control points of the curve must be from 0 to 1.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [curves.cubicBezierCurve](#curvescubicbeziercurve9) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x1 | number | Yes | X coordinate of the first point on the Bezier curve. Value range: [0, 1] **NOTE** A value less than 0 is treated as **0**. A value greater than 1 is treated as **1**. |
| y1 | number | Yes | Y coordinate of the first point on the Bezier curve. Value range: (-∞, +∞) |
| x2 | number | Yes | X coordinate of the second point on the Bezier curve. Value range: [0, 1] **NOTE** A value less than 0 is treated as **0**. A value greater than 1 is treated as **1**. |
| y2 | number | Yes | Y coordinate of the second point on the Bezier curve. Value range: (-∞, +∞) |

**Return value**

| Type | Description |
| --- | --- |
| string | Cubic Bézier curve object. |

#### curves.spring(deprecated)

spring(velocity: number, mass: number, stiffness: number, damping: number): string

Creates a spring curve. The curve shape is subject to the spring parameters, and the animation duration is subject to the **duration** parameter in **animation** and **animateTo**. Compared with [interpolatingSpring](#curvesinterpolatingspring10), the two APIs have the same parameter signature but different behavior: **springCurve** is applicable to spring animation scenarios where the animation duration needs to be fixed. **interpolatingSpring** is applicable to physical spring animation scenarios where the animation duration is naturally determined by the spring parameters.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [curves.springCurve](#curvesspringcurve9) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| velocity | number | Yes | Initial velocity. It is applied by external factors to the spring animation, designed to help ensure the smooth transition from the previous motion state. The velocity is the normalized velocity, and its value is equal to the actual velocity at the beginning of the animation divided by the animation attribute change value. Value range: (-∞, +∞) |
| mass | number | Yes | Mass, which influences the inertia in the spring system. The greater the mass, the greater the amplitude of the oscillation, and the slower the speed of restoring to the equilibrium position. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |
| stiffness | number | Yes | Stiffness. It is the degree to which an object deforms by resisting the force applied. In a spring system, the greater the stiffness, the stronger the ability to resist deformation, and the faster the speed of restoring to the equilibrium position. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |
| damping | number | Yes | Damping. The damping coefficient in a spring system is used to describe the oscillation and attenuation of the system after being disturbed. The larger the damping, the smaller the number of oscillations of elastic motion, and the smaller the oscillation amplitude. Value range: (0, +∞) **NOTE** If this parameter is set to a value less than or equal to 0, the value **1** is used. |

**Return value**

| Type | Description |
| --- | --- |
| string | Spring curve object. |

#### Example

```
// xxx.ets
import { curves } from '@kit.ArkUI';

@Entry
@Component
struct ImageComponent {
  @State widthSize: number = 200;
  @State heightSize: number = 200;

  build() {
    Column() {
      Text()
        .margin({ top: 100 })
        .width(this.widthSize)
        .height(this.heightSize)
        .backgroundColor(Color.Red)
        .onClick(() => {
          let curve = curves.cubicBezierCurve(0.25, 0.1, 0.25, 1.0);
          // Use the Bezier curve interpolation to calculate the width and height of the animation in the intermediate state.
          this.widthSize = curve.interpolate(0.5) * this.widthSize;
          this.heightSize = curve.interpolate(0.5) * this.heightSize;
        })
        .animation({ duration: 2000, curve: curves.stepsCurve(9, true) })
    }.width('100%').height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/ALrtBuTGQyai8CdlTbIOaQ/en-us_image_0000002800270804.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130523Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8EEA12278EB57515BBCB47C69D750957A983C4DA5D25C7A0898CBA550297256)
