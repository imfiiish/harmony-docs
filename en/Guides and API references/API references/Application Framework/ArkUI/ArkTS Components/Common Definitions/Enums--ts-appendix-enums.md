---
title: "Enums"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums
fileName: ts-appendix-enums
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Common Definitions"
updated: "2026-12-02 11:56:52"
---
# Enums

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### AccessibilityHoverType12+

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| HOVER_ENTER | 0 | A finger is pressed. |
| HOVER_MOVE | 1 | The touch moves. |
| HOVER_EXIT | 2 | A finger is lifted. |
| HOVER_CANCEL | 3 | The current event is canceled. |

#### Alignment

Defines the alignment mode for child elements in the container drawing area.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| TopStart | 0 | Top start. |
| Top | 1 | Horizontally centered on the top. |
| TopEnd | 2 | Top end. |
| Start | 3 | Vertically centered start. |
| Center | 4 | Horizontally and vertically centered. |
| End | 5 | Vertically centered end. |
| BottomStart | 6 | Bottom start. |
| Bottom | 7 | Horizontally centered on the bottom. |
| BottomEnd | 8 | Bottom end. |

#### AnimationPropertyType20+

Enumerates animatable property types for component animations.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| ROTATION | 0 | Rotation angles for the x, y, and z axes. Parameters: 3. Unit: degrees (°). |
| TRANSLATION | 1 | Translation offsets for the x and y axes. Parameters: 2. Unit: px. |
| SCALE | 2 | Scale factors for the x and y axes. Parameters: 2. Value range: (-∞, +∞). |
| OPACITY | 3 | Opacity value. Parameters: 1. Value range: [0, 1]. |

#### AnimationStatus

Sets the animation playback status.

**Widget capability**: This API can be used in ArkTS widgets since API version 10.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Initial | 0 | The animation is in the initial state. |
| Running | 1 | The animation is being played. |
| Paused | 2 | The animation is paused. |
| Stopped | 3 | The animation is stopped. |

#### AppRotation12+

Defines the rotation angle of the application's orientation.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| ROTATION_0 | 0 | 0 degrees. |
| ROTATION_90 | 1 | 90 degrees. |
| ROTATION_180 | 2 | 180 degrees. |
| ROTATION_270 | 3 | 270 degrees. |

#### ArrowPointPosition11+

Sets the position of the bubble arrow.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| START | 'Start' | On the leftmost side of the parent component in the horizontal layout; on the top of the parent component in the vertical layout. |
| CENTER | 'Center' | In the center of the parent component. |
| END | 'End' | On the rightmost side of the parent component in the horizontal layout; at the bottom of the parent component in the vertical layout. |

#### Axis

Defines the axis direction.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Vertical | 0 | Vertical direction. |
| Horizontal | 1 | Horizontal direction. |

#### AxisAction17+

Enumerates the types of axis actions for axis events.

**Atomic service API**: This API can be used in atomic services since API version 17.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No axis event. |
| BEGIN | 1 | The axis event begins. |
| UPDATE | 2 | The axis event is in progress. |
| END | 3 | The axis event ends. |
| CANCEL | 4 | The axis event is canceled. |

#### AxisModel15+

Enumerates the axis types for focus axis events.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| ABS_X | 0 | Game controller x-axis. **Atomic service API**: This API can be used in atomic services since API version 15. |
| ABS_Y | 1 | Game controller y-axis. **Atomic service API**: This API can be used in atomic services since API version 15. |
| ABS_Z | 2 | Game controller z-axis. **Atomic service API**: This API can be used in atomic services since API version 15. |
| ABS_RZ | 3 | Game controller rz-axis. **Atomic service API**: This API can be used in atomic services since API version 15. |
| ABS_GAS | 4 | Game controller GAS-axis. **Atomic service API**: This API can be used in atomic services since API version 15. |
| ABS_BRAKE | 5 | Game controller BRAKE-axis. **Atomic service API**: This API can be used in atomic services since API version 15. |
| ABS_HAT0X | 6 | Game controller HAT0X-axis. **Atomic service API**: This API can be used in atomic services since API version 15. |
| ABS_HAT0Y | 7 | Game controller HAT0Y-axis. **Atomic service API**: This API can be used in atomic services since API version 15. |
| ABS_RX23+ | 8 | Game controller RX-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_RY23+ | 9 | Game controller RY-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_THROTTLE23+ | 10 | Game controller THROTTLE-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_RUDDER23+ | 11 | Game controller RUDDER-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_WHEEL23+ | 12 | Game controller WHEEL-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_HAT1X23+ | 13 | Game controller HAT1X-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_HAT1Y23+ | 14 | Game controller HAT1Y-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_HAT2X23+ | 15 | Game controller HAT2X-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_HAT2Y23+ | 16 | Game controller HAT2Y-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_HAT3X23+ | 17 | Game controller HAT3X-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |
| ABS_HAT3Y23+ | 18 | Game controller HAT3Y-axis. **Atomic service API**: This API can be used in atomic services since API version 23. |

#### AxisType22+

Enumerates the axis types for axis events.

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| VERTICAL_AXIS | 0 | Vertical scroll axis. |
| HORIZONTAL_AXIS | 1 | Horizontal scroll axis. |
| PINCH_AXIS | 2 | Pinch axis. |

#### RawInputEventType

Enumerates the raw input event types.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| TOUCH | 0 | Touch event. |
| MOUSE | 1 | Mouse event. |

#### BarState

Sets the scroll bar status.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Off | 0 | Not displayed. |
| Auto | 1 | Displayed when the screen is touched and hidden after 2s. |
| On | 2 | Always displayed. |

#### BorderStyle

Sets the border style of an element.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Dotted | 0 | Dotted border. The radius of a dot is half of **borderWidth**. |
| Dashed | 1 | Dashed border. |
| Solid | 2 | Solid border. |

#### ClickEffectLevel10+

Sets the click effect level and animation parameters.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description | Animation Settings | Default Zoom Ratio |
| --- | --- | --- | --- |
| LIGHT | Small area (light) | Spring effect, with stiffness of 410, damping of 38, and initial velocity of 1. | 90% |
| MIDDLE | Medium area (stable) | Spring effect, with stiffness of 350, damping of 35, and initial velocity of 0.5. | 95% |
| HEAVY | Large area (heavy) | Spring effect, with stiffness of 240, damping of 28, and initial velocity of 0. | 95% |

#### Color

Sets the color type.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Black | 0x000000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/xO_UAgk0SSunEkCgy6ySNw/en-us_image_0000002800271540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=2502876FD6F1FE0C2317B3797149D042FAA8040EAAFCABB5ED1D1C4A4A9EE622) |
| Blue | 0x0000ff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/-4-c6jm4RtyPYgIVUfVN8A/en-us_image_0000002800111606.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAD8EB71757F072526E54D964F2B6EF9C4F4C9B866E72F1F0FDD33BFBB9BA850) |
| Brown | 0xa52a2a | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/RPh9yt-tSw-SlWYLnnm3yg/en-us_image_0000002828551497.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=86F7DD54DE3BF69F2229FE462F3F6B685EB4C3AB9C593B3C54AA23D80D0A80AC) |
| Gray | 0x808080 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/9KJRrD73TQC-TKAzBh3vEA/en-us_image_0000002828671431.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EC53AD59CE279044EC7EAE1EACF7BCE8498751A409097453A6C6719DD93A30F) |
| Grey | 0x808080 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/1UvtjXjwQCi1JrFpkYyfNg/en-us_image_0000002828671431.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC51BFEA912626EA2729C244A60B236AD627191CB8F372AF8DF0ED01CEE5EAAE) |
| Green | 0x008000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/HbICoLT4S8SJlHpqu34afg/en-us_image_0000002800271542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=A374146B427D2CB03A3FD678F93278736D364994371BEBC24B2038DEFFA4595A) |
| Orange | 0xffa500 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/2WTlrgRTSueFH1ZpD4rvnw/en-us_image_0000002800111608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=58F6344344426639FEAFD4E2C66BCC6EB4D9EA20249B2AE7A0ED8985853A979C) |
| Pink | 0xffc0cb | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/aEH8w4XhRWGnPipS_8sHTQ/en-us_image_0000002828551499.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=827D95B0EC17FA3AD87B31877B12EA9C078F897147E5520D090F92F0065C7ABE) |
| Red | 0xff0000 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/MkpBksUXRoqEDmW7mHAbHA/en-us_image_0000002828671433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=E24842D4C4B66D6786D1EF2817AF228A763DD37C2AFC1E738C29FF70C953DAC0) |
| White | 0xffffff | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/q_JNE1tRR_uZUuAqX44MOQ/en-us_image_0000002800271544.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E78F62820064A6A5702FF89AC1B96D709BCDB4F234EB917B92B1492D98EE54F) |
| Yellow | 0xffff00 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/ZIVoakfQQE-cv09kYAU4dA/en-us_image_0000002800111610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=814261B37061BE40C17390474538DD3E91BE143E5C539A3412CAAA7A3E21DC37) |
| Transparent9+ | rgba(0,0,0,0) | Transparent |

#### ColorSpace20+

Enumerates color space types for specifying color rendering modes.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| SRGB | 0 | Standard RGB color space, suitable for most display devices. |
| DISPLAY_P3 | 1 | Display P3 color space with wider gamut, designed for high-end display devices. |

#### ColoringStrategy10+

Enumerates the coloring strategies.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| INVERT | invert | The foreground colors are the inverse of the component background colors. This strategy is only applicable when set within the [foregroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-color#foregroundcolor) attribute. **Atomic service API**: This API can be used in atomic services since API version 11. |
| AVERAGE11+ | average | The shadow colors of the component are the average color obtained from the component background shadow area. This strategy is only applicable when set within the [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) attribute whose input parameter type is ShadowOptions. **Atomic service API**: This API can be used in atomic services since API version 12. |
| PRIMARY11+ | primary | The shadow colors of the component are the primary color obtained from the component background shadow area. This strategy is only applicable when set within the [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) attribute whose input parameter type is ShadowOptions. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### CopyOptions9+

Sets the copy options.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| None | 0 | Copy disabled. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| InApp | 1 | Copy and paste within the current application only. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| LocalDevice | 2 | Copy and paste across all applications on the device. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| CROSS_DEVICE(deprecated) | 3 | Cross-device copy. **Widget capability**: This API can be used in ArkTS widgets since API version 11. Note: This API is supported since API version 11 and deprecated since API version 12. **Model restriction**: This API can be used only in the stage model. |

#### CheckBoxShape11+

Sets the shape of check boxes.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| CIRCLE | 0 | Circle. |
| ROUNDED_SQUARE | 1 | Rounded square. |

#### CrownAction18+

Enumerates the crown actions.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| BEGIN(deprecated) | 0 | The crown starts to rotate. Note: This API is supported since API version 18 and deprecated since API version 24. |
| UPDATE | 1 | The crown is rotating. |
| END | 2 | The crown stops rotating. |

#### CrownSensitivity18+

Enumerates the sensitivity levels for crown rotation.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| LOW | 0 | Low sensitivity. |
| MEDIUM | 1 | Medium sensitivity. |
| HIGH | 2 | High sensitivity. |

#### Curve

Enumerates the interpolation curves. For details about the animation, see [Bezier Curve](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/animation-attributes-0000001797117229#section18901156102713).

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Linear | 0 | The animation maintains a constant speed throughout the process. |
| Ease | 1 | The animation starts slowly, accelerates, and then decelerates before ending. The curve is CubicBezier(0.25, 0.1, 0.25, 1.0). |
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
| Friction | 12 | The animation uses the friction cubic-bezier curve (0.2, 0.0, 0.2, 1.0). |

#### DialogButtonStyle10+

Sets the button style for dialog boxes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | Blue text on white background (black background under the dark theme). |
| HIGHLIGHT | 1 | White text on blue background. |

#### DialogDisplayMode

Enumerates the display modes of the dialog box in the subwindow.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| SCREEN_BASED | 0 | The dialog box is displayed in the center of the screen. |
| WINDOW_BASED | 1 | The dialog box is displayed in the center of the application window. |

#### Direction

Defines the horizontal layout direction of elements.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Ltr | 0 | Components are arranged from left to right. |
| Rtl | 1 | Components are arranged from right to left. |
| Auto | 2 | The default layout direction is used. |

#### DividerMode19+

Enumerates divider modes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| FLOATING_ABOVE_MENU | 0 | The divider floats above the menu without affecting the layout height. This is the default mode. |
| EMBEDDED_IN_MENU | 1 | The divider is embedded in the menu and affects the layout height. |

#### Edge

Controls the alignment position of the scrollable component in the layout.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Top | 0 | Top edge in the vertical direction. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Center(deprecated) | 1 | Center position in the vertical direction. This API is deprecated since API version 9. |
| Bottom | 2 | Bottom edge in the vertical direction. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Baseline(deprecated) | 3 | Text baseline position in the cross axis direction. This API is deprecated since API version 9. |
| Start | 4 | Start position in the horizontal direction. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Middle(deprecated) | 5 | Center position in the horizontal direction. This API is deprecated since API version 9. |
| End | 6 | End position in the horizontal direction. **Atomic service API**: This API can be used in atomic services since API version 11. |

#### EdgeEffect

Defines the sliding effect of the scrollable container.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Spring | 0 | Spring effect. When at one of the edges, the component can move beyond the bounds through touches, and produces a bounce effect when the user releases their finger. In API version 22 and earlier versions, the spring effect of the scrollable component does not take effect when the scrollbar is dragged. In API version 23 and later versions, the spring effect of the scrollable component takes effect when the scrollbar is dragged by fingers, but does not take effect when the scrollbar is dragged by a mouse. |
| Fade | 1 | Fade effect. When at one of the edges, the component produces a fade effect. |
| None | 2 | No effect when the component is at one of the edges. |

#### EllipsisMode11+

Sets the position of ellipsis.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| START | 0 | An ellipsis is used at the start of the line of text. This applies to single-line text scenarios. **Atomic service API**: This API can be used in atomic services since API version 12. |
| CENTER | 1 | An ellipsis is used at the center of the line of text. This applies to single-line text scenarios. **Atomic service API**: This API can be used in atomic services since API version 12. |
| END | 2 | An ellipsis is used at the end of the line of text. This applies to single-line and multi-line text scenarios. **Atomic service API**: This API can be used in atomic services since API version 12. |
| MULTILINE_START24+ | 3 | An ellipsis is used at the start of the line of text. This applies to single-line and multi-line text scenarios. **Atomic service API**: This API can be used in atomic services since API version 24. |
| MULTILINE_CENTER24+ | 4 | An ellipsis is used at the center of the line of text. This applies to single-line and multi-line text scenarios. **Atomic service API**: This API can be used in atomic services since API version 24. |

#### EmbeddedType12+

Enumerates the types of the providers that can be started by the **EmbeddedComponent**.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| EMBEDDED_UI_EXTENSION | 0 | EmbeddedUIExtensionAbility. |

#### EventQueryType19+

Enumerates interaction event types that can be queried.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| ON_CLICK | 0 | Click event. |

#### FunctionKey10+

Enumerates the input method function keys.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| ESC | 0 | Esc key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F1 | 1 | F1 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F2 | 2 | F2 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F3 | 3 | F3 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F4 | 4 | F4 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F5 | 5 | F5 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F6 | 6 | F6 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F7 | 7 | F7 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F8 | 8 | F8 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F9 | 9 | F9 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F10 | 10 | F10 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F11 | 11 | F11 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| F12 | 12 | F12 key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 11. |
| TAB12+ | 13 | Tab key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DPAD_UP12+ | 14 | Up arrow key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DPAD_DOWN12+ | 15 | Down arrow key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DPAD_LEFT12+ | 16 | Left arrow key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 12. |
| DPAD_RIGHT12+ | 17 | Right arrow key on the keyboard. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### FillMode

Sets the status before and after execution of the animation in the current playback direction. The status after execution of the animation is jointly determined by the **fillMode** and **reverse** attributes. For example, if **fillMode** is set to **Forwards**, the target will retain the state defined by the last keyframe encountered during execution. In this case, if **reverse** is set to **false**, the target will retain the state defined by the last keyframe encountered in the forward direction, that is, the last image; if **reverse** is set to **true**, the target will retain the state defined by the last keyframe encountered in the backward direction, that is, the first image.

**Widget capability**: This API can be used in ArkTS widgets since API version 10.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| None | 0 | If the animation is not executed, no style is applied to the target. After the animation is played, the initial default state is restored. |
| Forwards | 1 | The target component retains the state set by the last keyframe encountered during execution of the animation. |
| Backwards | 2 | The animation applies the values defined in the first relevant keyframe once it is applied to the target component, and retains the values during the period set by **delay**. The first relevant keyframe depends on the value of **playMode**. If **playMode** is **Normal** or **Alternate**, the first relevant keyframe is in the **from** state. If **playMode** is **Reverse** or **AlternateReverse**, the first relevant keyframe is in the **to** state. |
| Both | 3 | The animation follows the rules for both **Forwards** and **Backwards**, extending the animation attributes in both directions. |

#### FlexAlign

Sets the alignment mode of an element on the main axis of the container.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Start | 0 | The child components are aligned with the start edge of the main axis. The first component is aligned with the main-start, and subsequent components are aligned with the previous one. |
| Center | 1 | The child components are aligned in the center of the main axis. The space between the first component and the main-start is the same as that between the last component and the main-end. |
| End | 2 | The child components are aligned with the end edge of the main axis. The last component is aligned with the main-end, and other components are aligned with the next one. |
| SpaceBetween | 3 | The child components are evenly distributed along the main axis. The space between any two adjacent components is the same. The first component is aligned with the main-start, the last component is aligned with the main-end, and the remaining components are distributed so that the space between any two adjacent components is the same. |
| SpaceAround | 4 | The child components are evenly distributed along the main axis. The space between any two adjacent components is the same. The space between the first component and main-start, and that between the last component and main-end are both half the size of the space between two adjacent components. |
| SpaceEvenly | 5 | The child components are evenly distributed along the main axis. The space between the first component and main-start, the space between the last component and main-end, and the space between any two adjacent components are the same. |

#### FlexDirection

Sets the direction in which child components are arranged in the **Flex** component, that is, the direction of the main axis.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Row | 0 | The child components are arranged in the same direction as the main axis runs along the rows. |
| RowReverse | 1 | The child components are arranged opposite to the **Row** direction. |
| Column | 2 | The child components are arranged in the same direction as the main axis runs down the columns. |
| ColumnReverse | 3 | The child components are arranged opposite to the **Column** direction. |

#### FlexWrap

Sets whether elements are arranged in a single row/column or multiple rows/columns in the **Flex** container.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| NoWrap | 0 | The child components in the flex container are arranged in a single line. If any of them have minimum size constraints applied, the flex container does not forcibly shrink them when overflow occurs. |
| Wrap | 1 | The child components in the flex container are arranged in multiple lines, and they may overflow. |
| WrapReverse | 2 | The child components in the flex container are reversely arranged in multiple lines, and they may overflow. |

#### FontStyle

Sets the font style.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Normal | 0 | Standard font style. |
| Italic | 1 | Italic font style. |

#### FontWeight

Sets the font weight.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Lighter | - | 100 font weight (thin). |
| Normal | - | 400 font weight (normal). |
| Regular | - | 400 font weight (normal), which is the same as the Normal effect. |
| Medium | - | 500 font weight (medium). |
| Bold | - | 700 font weight (bold). |
| Bolder | - | 900 font weight (extra bold). |

**FontWeight** is one of the types of the input parameter **value** of the [fontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontweight) attribute. When **value** is of the **FontWeight**, **number**, or [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) type, the mapping is as follows:

| FontWeight | number | ResourceStr |
| --- | --- | --- |
| Lighter | 100 | 'lighter' |
| Normal | 400 | 'normal' |
| Regular | 400 | 'regular' |
| Medium | 500 | 'medium' |
| Bold | 700 | 'bold' |
| Bolder | 900 | 'bolder' |

#### FoldStatus11+

Sets the folding status of the device.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| FOLD_STATUS_UNKNOWN | 0 | The folding status of the device is unknown. |
| FOLD_STATUS_EXPANDED | 1 | The device is fully open. |
| FOLD_STATUS_FOLDED | 2 | The device is folded (completely closed). |
| FOLD_STATUS_HALF_FOLDED | 3 | The device is half-folded, somewhere between fully open and completely folded. |

#### FocusDrawLevel19+

Enumerates the drawing levels of the focus box for a node.

**Widget capability**: This API can be used in ArkTS widgets since API version 19.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| SELF | 0 | The focus box is drawn on the node's own layer. |
| TOP | 1 | The focus box is drawn on the topmost layer of the current instance's z-order. |

#### FocusWrapMode20+

Enumerates focus wrapping modes for cross-axis directional navigation.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | Cross-axis directional navigation does not wrap focus. |
| WRAP_WITH_ARROW | 1 | Cross-axis directional navigation wraps focus. In irregular grid layouts, when moving focus along the cross axis, the system prioritizes focusable items within the same row. |

#### GradientDirection

Sets the direction of the linear gradient.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| Left | From right to left. |
| Top | From bottom to top. |
| Right | From left to right. |
| Bottom | From top to bottom. |
| LeftTop | From upper left to lower right. |
| LeftBottom | From lower left to upper right. |
| RightTop | From upper right to lower left. |
| RightBottom | From lower right to upper left. |
| None | None. |

#### GestureCollectIntervention

Defines the intervention types for gesture and event collection.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| CONTINUE | 0 | Continues the normal gesture and event collection flow. No intervention is performed. |
| DISCARD_LOWER | 1 | Discards all low-priority gestures and events to be collected. The gestures of the left sibling node and ancestor nodes (parent nodes and above) are discarded. Only the gestures already collected on the current node and higher-priority nodes are retained. |
| DISCARD_HIGHER | 2 | Discards all collected high-priority gestures and events. The gestures of the right sibling node and the current node are discarded. Continues processing the collection flow for lower-priority gestures (left sibling and ancestor nodes). |
| DISCARD_SELF | 3 | Discards the gestures and events of the current node. The gestures and events of the current node are excluded from the gesture tree. The gestures of the sibling nodes (left and right) and the ancestor nodes are still collected. |
| DISCARD_LOWER_PRIORITY_SIBLINGS | 4 | Discards the gestures and events to be collected from the left sibling node. The gestures and events of the current node and the collected gestures and events of the right sibling node are retained. Continues processing the collection flow for the parent and ancestor nodes. |

#### GestureShortcut

Enumerates the smart gesture response priorities of the component.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| PRIMARY | 0 | Smart gesture response priority. This is the only value supported by the current smart gesture response configuration. |

#### SmartGestureAction

Enumerates smart gesture action types.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No action. |
| PAGE_FORWARD | 1 | Page forward, including downward and rightward swipes. |
| SCROLL_FORWARD | 2 | Scroll forward, including downward and rightward swipes. |
| SELECT | 3 | Select the component. |
| CLICK | 4 | Click the component. |
| BACK_PRESS | 5 | Go back. |

#### OperateIntention

Enumerates the original operation intentions of smart gestures.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| TAP | 0 | Tap gesture. |
| SLIDE_FORWARD | 1 | Slide gesture. |
| BACK_PRESS | 2 | Wrist flip gesture. |

#### HorizontalAlign

Sets the horizontal alignment mode of child components.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Start | 0 | Aligned with the start edge in the same direction as the language in use. |
| Center | 1 | Aligned with the center. This is the default alignment mode. |
| End | 2 | Aligned with the end edge in the same direction as the language in use. |

#### HoverEffect8+

Sets the hover effect of the component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| None | 0 | No effect. |
| Scale | 2 | Zoom-in and zoom-out effect. |
| Highlight | 3 | Background fade-in and fade-out effect. |
| Auto | 4 | Default hover effect. |

#### HitTestMode9+

Sets the response logic and node blocking rules for the hit test.

When multiple nodes in a **Stack** component have overlapping touch areas, if the touch point hits a child component of the topmost node, only the topmost node will undergo hit testing by default. In this case, touch testing for lower-layer nodes can only be triggered by setting the [hitTestBehavior](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior#hittestbehavior) of the topmost node to **HitTestMode.Transparent**.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Default | 0 | Default hit test mode. The node itself and its child nodes respond to the hit test, but block the hit test of sibling nodes. It does not affect the hit test of ancestor nodes. **Widget capability**: This API can be used in ArkTS widgets since API version 26.0.0. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Block | 1 | The node itself responds to the hit test and blocks the hit test of child nodes, sibling nodes, and ancestor nodes. **Widget capability**: This API can be used in ArkTS widgets since API version 26.0.0. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Transparent | 2 | Both the node itself and its child nodes respond to the hit test and do not block the hit test of sibling nodes and ancestor nodes. **Widget capability**: This API can be used in ArkTS widgets since API version 26.0.0. **Atomic service API**: This API can be used in atomic services since API version 11. |
| None | 3 | The node itself does not respond to the hit test and does not block the hit test of child nodes, sibling nodes, and ancestor nodes. **Widget capability**: This API can be used in ArkTS widgets since API version 26.0.0. **Atomic service API**: This API can be used in atomic services since API version 11. |
| BLOCK_HIERARCHY20+ | 4 | The node itself and its child nodes respond to the hit test, preventing all sibling nodes and parent nodes with lower priority from participating in the hit test. **Widget capability**: This API can be used in ArkTS widgets since API version 26.0.0. **Atomic service API**: This API can be used in atomic services since API version 20. **Model restriction**: This API can be used only in the stage model. |
| BLOCK_DESCENDANTS20+ | 5 | The node itself does not respond to the hit test, and all its descendants (children, grandchildren, and more) also do not respond to the hit test. It does not affect the hit test of ancestor nodes. **Widget capability**: This API can be used in ArkTS widgets since API version 26.0.0. **Atomic service API**: This API can be used in atomic services since API version 20. **Model restriction**: This API can be used only in the stage model. |

#### HeightBreakpoint13+

Enumerates the height breakpoint values corresponding to different window aspect ratio thresholds. The values are returned through [getWindowHeightBreakpoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getwindowheightbreakpoint13).

**Atomic service API**: This API can be used in atomic services since API version 13.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

The following table lists default aspect ratio breakpoint thresholds for typical devices, serving as a reference for responsive layout design based on window aspect ratios. Device manufacturers may customize these thresholds through product-specific configurations when needed.

| Name | Value | Description |
| --- | --- | --- |
| HEIGHT_SM | 0 | The window aspect ratio is less than 0.8. |
| HEIGHT_MD | 1 | The window aspect ratio is greater than or equal to 0.8 and less than 1.2. |
| HEIGHT_LG | 2 | The window aspect ratio is greater than or equal to 1.2. |

#### ImageFit

Sets the image filling effect.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Fill | 0 | The image or video is scaled without maintaining the aspect ratio to fill the display boundaries, with horizontal center alignment. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/PFMV3CH6QdaPC0qYXprd_A/en-us_image_0000002828551501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=E788D7EA5C065985D9563B50E9B7D53894D525EAD0E99BCDFA317AFCE6A48CC9) |
| Contain | 1 | The image or video is scaled with its aspect ratio retained to fit entirely within the display boundaries, with horizontal center alignment. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/y8DK9JP_RYSQ-tnjuXg1bg/en-us_image_0000002828671435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=E73904EB7A56DC6CD9B1FC494B133CD0D582D1443E5CBA576E383A5D6CF0A091) |
| Cover | 2 | The image or video is scaled while maintaining the aspect ratio so that both sides are greater than or equal to the display boundaries, aligned horizontally in the center. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/nLeXbNd_SOyqZ9igkXkLmA/en-us_image_0000002800271546.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F21A8EA6116DCF8B9822DFE5A6BE1AA7985595B7E72A8BE7A69134AB96172F3) |
| Auto | 3 | The image or video is scaled appropriately based on its own dimensions and the component's size to fill the view while maintaining the aspect ratio, aligned horizontally in the center. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/UqCBrVpiSdCqzt9hmykE7Q/en-us_image_0000002800111612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAC6C864CC4F465B335F689E058D51CC376000C2EDED73528CF3DD81DAFEECA1) |
| None | 5 | The image is displayed at its original size, aligned horizontally in the center. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/ulokz0FZQb-62xeSU5BUqw/en-us_image_0000002828551503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=82C7919B6E6296DF4E0D25C4D1DA342B54341FFE9A54007E3BC95E352EDDA0E6) |
| ScaleDown | 6 | The image or video is displayed while maintaining the aspect ratio, only scaling down or keeping the original size, aligned horizontally in the center. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/jKWrfvjsRW-lqm9Q7kGpuA/en-us_image_0000002828671437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F767EC16B2301FE935240112B2CC0F254A2BF1314CC70B9BD35D6D27556405E) |
| TOP_START12+ | 7 | The image or video is displayed at the top start position of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/sjvHvi1cQ6GO2QgLO-mTRg/en-us_image_0000002800271548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=1937B0C38B8CEB7BA98D35484E9D09EDA784C15E8863B445E77723FDD7566585) |
| TOP12+ | 8 | The image or video is displayed at the top center position of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/t-MQVggmQP-yfrKU9Z0RqQ/en-us_image_0000002800111614.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA0CA3DA9638AC07A08D0E7DA45D82B2EA5F82545D53EB042494A47C6735D56F) |
| TOP_END12+ | 9 | The image or video is displayed at the top end position of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/I6W1elVUSS2YSPVW-ePpKw/en-us_image_0000002828551505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E74B534685C9FA4A253FFFC67700559E0B47D17CA1FBAD048DFABFCA4878F2B) |
| START12+ | 10 | The image or video is displayed at the start position (vertically centered) of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/nSaTcC8VT5OrY7umUCdZPg/en-us_image_0000002828671439.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=23DF5F8093C98FBF0210A8AEDCAE38608CA858E1A98623C4446F6E66FFA51F0D) |
| CENTER12+ | 11 | The image or video is displayed at the center position of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/dL2c9GMmTv26_qe5s8MLFg/en-us_image_0000002800271550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BC38ACD22340B86867C9E121F64B871A5F4F97E49CCA404BF98BD05D988AF3D) |
| END12+ | 12 | The image or video is displayed at the end position (vertically centered) of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/1v8sYrN4RAiHOYtUFqS9KQ/en-us_image_0000002800111616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=747E364B3DC7A1945CC9C45E99F643EB885E6A24F96214A7A07D82DBD9D85D19) |
| BOTTOM_START12+ | 13 | The image or video is displayed at the bottom start position of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/_MbKxJYKTUWBflbINfWUNQ/en-us_image_0000002828551507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=69F7CE9C6C18043B0A52A7007889FCA0C5288CEBD990E3DAC1683F40CB2EE33F) |
| BOTTOM12+ | 14 | The image or video is displayed at the bottom center position of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/g5AzZzbWRFS2dBHhNG2w-g/en-us_image_0000002828671441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=68E896E5A1EF71517443A46648A3858B3F572E0389AFFFA103A0FD2E509856C2) |
| BOTTOM_END12+ | 15 | The image or video is displayed at the bottom end position of the component in the original size. **Widget capability**: This API can be used in ArkTS widgets since API version 12. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/dmnS_s1NSbivkA4lLjoPhw/en-us_image_0000002800271552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FA6BBFF0155739AD7DCC0940D1869696FAA68CB1493472F8151F93195C94DCD) |
| MATRIX15+ | 16 | The image, with the use of [imageMatrix](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#imagematrix15), is displayed in the specified position of the **Image component**, keeping its original size. SVG images are not supported. **Atomic service API**: This API can be used in atomic services since API version 15. **Model restriction**: This API can be used only in the stage model. |

#### ItemAlign

Sets the alignment mode of an element on the cross axis of the container.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Auto | 0 | The default configuration of the flex container is used. |
| Start | 1 | The items in the flex container are aligned with the cross-start edge. |
| Center | 2 | The items in the flex container are centered along the cross axis. |
| End | 3 | The items in the flex container are aligned with the cross-end edge. |
| Stretch | 4 | The items in the flex container are stretched and padded along the cross axis. If the flex container has the **Wrap** attribute set to **FlexWrap.Wrap** or **FlexWrap.WrapReverse**, the items are stretched to the cross size of the widest element on the current row or column. In other cases, the items are stretched to the container size regardless of whether their size is set. |
| Baseline | 5 | The items in the flex container are aligned in such a manner that their text baselines are aligned along the cross axis. |

#### ImageRepeat

Sets the image repeat pattern.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| NoRepeat | 0 | The image is not repeatedly drawn. |
| X | 1 | The image is repeatedly drawn only along the horizontal axis. |
| Y | 2 | Images are repeatedly drawn only on the vertical axis. |
| XY | 3 | The image is repeatedly drawn along both axes. |

#### ImageSize

Sets the width and height effect of an image.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Cover | 1 | The image is scaled with its aspect ratio retained for both sides to be greater than or equal to the display boundaries. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Contain | 2 | The image is scaled with its aspect ratio retained for the content to be completely displayed within the display boundaries. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Auto | 0 | The original image aspect ratio is retained. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| FILL12+ | 3 | The image is scaled to fill the display area, and its aspect ratio is not retained. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. |

#### ImageSpanAlignment10+

Sets the alignment mode of the image relative to the line height.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| TOP | 1 | The image is top aligned with the line. **Atomic service API**: This API can be used in atomic services since API version 11. |
| CENTER | 2 | The image is centered aligned with the line. **Atomic service API**: This API can be used in atomic services since API version 11. |
| BOTTOM | 3 | The image is bottom aligned with the line. **Atomic service API**: This API can be used in atomic services since API version 11. |
| BASELINE | 4 | The image is bottom aligned with the text baseline. **Atomic service API**: This API can be used in atomic services since API version 11. |
| FOLLOW_PARAGRAPH20+ | 5 | The alignment mode follows the parent component of the **Text** component. **Atomic service API**: This API can be used in atomic services since API version 20. |

#### InteractionHand15+

Enumerates how an input event is triggered.

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | Unspecified. |
| LEFT | 1 | Left-hand interaction. |
| RIGHT | 2 | Right-hand interaction. |

#### KeySource

Sets the device type that triggers the button event.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Unknown | 0 | Unknown input device. |
| Keyboard | 4 | The input device is a keyboard. |
| JOYSTICK15+ | 5 | The input device is a joystick. **Atomic service API**: This API can be used in atomic services since API version 15. **Model restriction**: This API can be used only in the stage model. |

#### KeyType

Sets the status type of a button operation.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Down | 0 | The key is pressed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Up | 1 | The key is released. **Atomic service API**: This API can be used in atomic services since API version 11. |
| CANCEL | 3 | The key event is canceled. In the [global monitoring of basic input events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-inputeventmonitor), blocking the **Up** event propagation automatically dispatches a **CANCEL** event. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |

#### LineJoinStyle

Sets the line connection style.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Miter | 0 | Miter is used to connect paths. |
| Round | 1 | Round is used to connect paths. |
| Bevel | 2 | Bevel is used to connect paths. |

#### LocalizedAlignment20+

Enumerated type that supports the align and [layoutGravity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#layoutgravity20) attributes.

**Widget capability**: This API can be used in ArkTS widgets since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| TOP_START | 'top_start' | Top start. |
| TOP | 'top' | Horizontally centered on the top. |
| TOP_END | 'top_end' | Top end. |
| START | 'start' | Vertically centered start. |
| CENTER | 'center' | Horizontally and vertically centered. |
| END | 'end' | Vertically centered end. |
| BOTTOM_START | 'bottom_start' | Bottom start. |
| BOTTOM | 'bottom' | Horizontally centered on the bottom. |
| BOTTOM_END | 'bottom_end' | Bottom end. |

#### LineCapStyle

Sets the line endpoint style.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Butt | 0 | The ends of the line are squared off, and the line does not extend beyond its two endpoints. |
| Round | 1 | The line is extended at the endpoints by a half circle whose diameter is equal to the line width. |
| Square | 2 | The line is extended at the endpoints by a rectangle whose width is equal to half the line width and height equal to the line width. |

#### LineBreakStrategy12+

Sets the line break rule.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| GREEDY | 0 | Places as many words on a line as possible and moves to the next line only if no more words can fit into the same line. |
| HIGH_QUALITY | 1 | Fills in lines as much as possible on the basis of **BALANCED**, which may results in a large blank area on the last line. |
| BALANCED | 2 | Without splitting words, the width of each line in a paragraph is the same as much as possible. |

#### MouseButton8+

Enumerates the mouse button types.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Left | 1 | Left button on the mouse. |
| Right | 2 | Right button on the mouse. |
| Middle | 4 | Middle button on the mouse. |
| Back | 8 | Back button on the left of the mouse. |
| Forward | 16 | Forward button on the left of the mouse. |
| None | 0 | No button. |

#### MouseAction8+

Sets the action type of a mouse operation.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Press | 1 | The mouse button is pressed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Release | 2 | The mouse button is released. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Move | 3 | The mouse cursor moves. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Hover | 4 | The mouse pointer is hovered on an element. Note: This value has no effect. **Atomic service API**: This API can be used in atomic services since API version 11. |
| ENTER_WINDOW23+ | 4 | The mouse pointer moves into the window. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 23. |
| LEAVE_WINDOW23+ | 5 | The mouse pointer moves out of the window. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 23. |
| CANCEL18+ | 13 | The mouse button action is canceled. It is triggered in the following scenarios: 1. Component focus loss: This action is triggered when a currently focused component loses focus due to a system event (such as pop-up interruption or app switching). 2. Event interruption: During a mouse operation, if a higher-priority event occurs (such as a system-level gesture or forced event stream recycling), causing the current mouse operation to be forcibly terminated. 3. Abnormal state exit: In scenarios such as component destruction or abnormal rendering environment, unfinished mouse events are marked as canceled. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 18. |

#### ModifierKey10+

Enumerates the input method modifier keys.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| CTRL | 0 | Ctrl key on the keyboard. |
| SHIFT | 1 | Shift key on the keyboard. |
| ALT | 2 | Alt key on the keyboard. |

#### MarqueeUpdateStrategy12+

Sets the scrolling strategy for the marquee after its attributes are updated.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | After the marquee attributes are updated, the marquee scrolls from the start position. |
| PRESERVE_POSITION | 1 | After the marquee attributes are updated, the marquee scrolls from the current position. |

#### NestedScrollMode10+

Sets the nested mode of a nested scrollable component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| SELF_ONLY | 0 | The scrolling is contained within the component, and no scroll chaining occurs, that is, the parent component does not scroll when the component scrolling reaches the boundary. |
| SELF_FIRST | 1 | The component scrolls first, and when it hits the boundary, the parent component scrolls. When the parent component hits the boundary, its edge effect is displayed. If no edge effect is specified for the parent component, the edge effect of the child component is displayed instead. |
| PARENT_FIRST | 2 | The parent component scrolls first, and when it hits the boundary, the component scrolls. When the component hits the boundary, its edge effect is displayed. If no edge effect is specified for the component, the edge effect of the parent component is displayed instead. |
| PARALLEL | 3 | The component and its parent component scroll at the same time. When both the component and its parent component hit the boundary, the edge effect of the component is displayed. If no edge effect is specified for the component, the edge effect of the parent component is displayed instead. |

#### Nullable<T>11+

type Nullable<T> = T | undefined

This type allows for an object of a custom type or **undefined**.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| T | The object can be of any custom type. |
| undefined | The object can be **undefined**. |

#### ObscuredReasons10+

Sets how the component content is obscured.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| PLACEHOLDER | 0 | The content is replaced by a placeholder. |

#### OptionWidthMode11+

Sets the width mode of the drop-down menu.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| FIT_CONTENT | 'fit_content' | If this value is set, the width of the drop-down menu is 2 columns by default. |
| FIT_TRIGGER | 'fit_trigger' | Inherits the width of the drop-down list button. |

#### PlayMode

Sets the animation playback mode.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Normal | 0 | The animation is played forwards. |
| Reverse | 1 | The animation is played backwards. |
| Alternate | 2 | The animation is played forwards for an odd number of times (1, 3, 5...) and backwards for an even number of times (2, 4, 6...). |
| AlternateReverse | 3 | The animation is played backwards for an odd number of times (1, 3, 5...) and forwards for an even number of times (2, 4, 6...). |

#### Placement8+

Sets the position of the bubble.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| Left | The popup is on the left of the component, vertically aligned with the component on the left. |
| Right | The popup is on the right of the component, vertically aligned with the component on the right. |
| Top | The popup is at the top of the component, horizontally aligned with the component at the top. |
| Bottom | The popup is at the bottom of the component, horizontally aligned with the component at the bottom. |
| TopLeft | The popup is at the top of the component and, since API version 9, aligned with the left of the component. |
| TopRight | The popup is at the top of the component and, since API version 9, aligned with the right of the component. |
| BottomLeft | The popup is at the bottom of the component and, since API version 9, aligned with the left of the component. |
| BottomRight | The popup is at the bottom of the component and, since API version 9, aligned with the right of the component. |
| LeftTop9+ | The popup is on the left of the component and aligned with the top of the component. |
| LeftBottom9+ | The popup is on the left of the component and aligned with the bottom of the component. |
| RightTop9+ | The popup is on the right of the component and aligned with the top of the component. |
| RightBottom9+ | The popup is on the right of the component and aligned with the bottom of the component. |

#### PixelRoundCalcPolicy11+

Enumerates the pixel rounding policies for component boundaries.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| NO_FORCE_ROUND | 0 | The value is not rounded off. |
| FORCE_CEIL | 1 | Rounded-up calculation. |
| FORCE_FLOOR | 2 | Rounded-down calculation. |

#### PageFlipMode15+

Enumerates the modes for flipping pages using the mouse wheel.

**Widget capability**: This API can be used in ArkTS widgets since API version 15.

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| CONTINUOUS | 0 | Continuous page flipping mode where multiple pages are turned continuously when the user scrolls the mouse wheel without interruption. |
| SINGLE | 1 | Single-page flipping mode where the mouse wheel event is ignored until the current page flipping animation is complete. |

#### PixelRoundMode18+

Enumerates pixel rounding modes.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| PIXEL_ROUND_ON_LAYOUT_FINISH | 0 | Performs pixel rounding after the component finishes measuring its size and position. Default value. |
| PIXEL_ROUND_AFTER_MEASURE | 1 | Performs pixel rounding after the component finishes measuring its size. |

#### PresetFillType22+

Enumerates column count policies for different [breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-grid-layout#breakpoints).

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| BREAKPOINT_DEFAULT | 0 | **List** or **Swiper** component: 1 column (SM or smaller), 2 columns (MD), 3 columns (LG or larger). **Grid** or **WaterFlow** component: 2 columns (SM or smaller), 3 columns (MD), 5 columns (LG or larger). |
| BREAKPOINT_SM1MD2LG3 | 1 | 1 column (SM or smaller), 2 columns (MD), 3 columns (LG or larger). |
| BREAKPOINT_SM2MD3LG5 | 2 | 2 columns (SM or smaller), 3 columns (MD), 5 columns (LG or larger). |

#### RelateType

Sets the padding mode of a child component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| FILL | 0 | The current child component is scaled to fill the parent component. |
| FIT | 1 | The current child component is scaled to adapt to the parent component. |

#### ResponseRegionSupportedTool22+

Sets the type of the input tool applicable to the touch target.

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| ALL | 0 | All input tool types. |
| FINGER | 1 | Finger. |
| PEN | 2 | Stylus. |
| MOUSE | 3 | Mouse. |

#### ResponseType8+

Sets how menu display is triggered.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| LongPress | The menu is displayed when the component is long-pressed. |
| RightClick | The menu is displayed when the component is right-clicked. |

#### RenderFit10+

Enumerates the modes in which the final state of the component's content is rendered during its width and height animation process.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| CENTER | 0 | The component's content stays at the final size and always aligned with the center of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/kc6HQ899QuaUYiGaoJC4bQ/en-us_image_0000002800111618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=A096C4991D44C62995A61EE12EAAFAD816CDA4C86756CD58FEE0226C2A16CAD1) |
| TOP | 1 | The component's content stays at the final size and always aligned with the top center of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/v7FvE3G7RmybJoUVoyZVRg/en-us_image_0000002828551509.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D46C29689BCD5D7358A96434EB43304581D92056B3D8649E25EE781C71BA515) |
| BOTTOM | 2 | The component's content stays at the final size and always aligned with the bottom center of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/ePRADuXnQq6zlqDDGzcVbg/en-us_image_0000002828671443.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=8222EB1603AB4D92CCBF6FC7E0A4BA9C2DA37DD2445E22C6599CAD5FBA9EB43D) |
| LEFT | 3 | The component's content stays at the final size and always aligned with the left of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/R_8TX4h1Qi6Ix7v_c6oWkA/en-us_image_0000002800271554.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=EADD8411C398241F7DCA2F52CEF62A80A6915A03F5FB97E0380CB1DA74A7F796) |
| RIGHT | 4 | The component's content stays at the final size and always aligned with the right of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/lvlRaO2eQgCwKMuDDFXJnA/en-us_image_0000002800111620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=805DCB036759E21BD2AD33B757E7B790ACF50B44D42CB1F4A4533B7E1E625695) |
| TOP_LEFT | 5 | The component's content stays at the final size and always aligned with the upper left corner of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/rx3FHOQ8SR2U2Xb1mpFQyw/en-us_image_0000002828551513.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABB99A400B7C44DEE72FEBA5A9CC8DF21462497B9F11F14E6074721F95BD3782) |
| TOP_RIGHT | 6 | The component's content stays at the final size and always aligned with the upper right corner of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/pk6QFUgCT82GGwDVVQ43zg/en-us_image_0000002828671445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1562C88AA6A022894FBFB07B9F214CE9B057DFF11FB8B2786801EF33DACF3E1) |
| BOTTOM_LEFT | 7 | The component's content stays at the final size and always aligned with the lower left corner of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/TGlKVpGNSOyYX4qFtJ0TkQ/en-us_image_0000002800271556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=802D698934ADAF8E2AF2419297764EE8FE4B5D9ABA799020FDC16FC429988FDE) |
| BOTTOM_RIGHT | 8 | The component's content stays at the final size and always aligned with the lower right corner of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/S2wP3WeBT7aRfl1rFaYxeQ/en-us_image_0000002800111622.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=17B8FA059A06E0A79CD9861E99BED1D559BF84DC15F06870222D341023C9E6DD) |
| RESIZE_FILL | 9 | The component's content is always resized to fill the component's content box, without considering its aspect ratio in the final state. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/BRzU4WA9QAKBvIq7_qcuXQ/en-us_image_0000002828551515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9CB2DB5AF037E107AAFA07D0F9DD61007107A810CEF00CC99A8D8B3693B4ADF) |
| RESIZE_CONTAIN | 10 | While maintaining its aspect ratio in the final state, the component's content is scaled to fit within the component's content box. It is always aligned with the center of the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/XMMa3_1uRDqY4U0pkOLJtw/en-us_image_0000002828671447.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=D52A573EB1F06F5814F017736B0D14C87A8B12A84BD81E3F0312887291268B6F) |
| RESIZE_CONTAIN_TOP_LEFT | 11 | While maintaining its aspect ratio in the final state, the component's content is scaled to fit within the component's content box. When there is remaining space in the width direction of the component, the content is left-aligned with the component. When there is remaining space in the height direction of the component, the content is top-aligned with the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/FS-h1JgaS8WFaYuzGO-sGg/en-us_image_0000002800271558.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=07F88951210BB40964925D6B4FC21F08E35CC0099FA82ED0BE4DC0132D3CF401) |
| RESIZE_CONTAIN_BOTTOM_RIGHT | 12 | While maintaining its aspect ratio in the final state, the component's content is scaled to fit within the component's content box. When there is remaining space in the width direction of the component, the content is right-aligned with the component. When there is remaining space in the height direction of the component, the content is bottom-aligned with the component. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/p0nHPhwjTT-QxPosnIZ-iQ/en-us_image_0000002800111624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF56E2A80A44027DB9A8353F5FA90D3F967C31B40CF01C8B93EE6130161B0F02) |
| RESIZE_COVER | 13 | While maintaining its aspect ratio in the final state, the component's content is scaled to cover the component's entire content box. It is always aligned with the center of the component, so that its middle part is displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/PuZSIUw6Q52P0jlKdbUyrA/en-us_image_0000002828551517.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CF18CA63FE78D07457819DE15DF74AF78A796BD8BEC0ED5E648B28F69B1E5BA) |
| RESIZE_COVER_TOP_LEFT | 14 | While maintaining its aspect ratio in the final state, the component's content is scaled to cover the component's entire content box. When there is remaining space in the width direction, the content is left-aligned with the component, so that its left part is displayed. When there is remaining space in the height direction, the content is top-aligned with the component, so that its top part is displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/OTISgxUnSm2HKiL-Zr9Kjg/en-us_image_0000002828671449.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF04A183ABB69AB9442E3C75A398AED1C8EF40C7DAD364D24B9C350692B273AE) |
| RESIZE_COVER_BOTTOM_RIGHT | 15 | While maintaining its aspect ratio in the final state, the component's content is scaled to cover the component's entire content box. When there is remaining space in the width direction, the content is right-aligned with the component, so that its right part is displayed. When there is remaining space in the height direction, the content is bottom-aligned with the component, so that its bottom part is displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/r5_nkgRYT9aizI0so2BWfw/en-us_image_0000002800271560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C9E23CD591552DDDCF9BB922212C712B684B893F73F9B86629212C0A845C60E) |

- In the illustrative diagrams, the blue area indicates the content, and the orange area indicates the component content box.
- Different render fit modes create different effects during the width and height animation process. Choose the one that best fits your need.

#### RenderStrategy22+

Enumerates rendering strategies for drawing rounded corners.

**Atomic service API**: This API can be used in atomic services since API version 22.

**Widget capability**: This API can be used in ArkTS widgets since API version 22.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| FAST | 0 | Online rendering mode. The content to be rendered is clipped with rounded corners and directly rendered to the main canvas. Note: Online rendering may cause display anomalies in certain scenarios. For example, when blur effects are applied within rounded corner components, background colors may interact and create gradient overlay effects. For detailed behavior, see [Example 3: Configuring Offscreen Rounded Corners](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#example-3-configuring-offscreen-rounded-corners). |
| OFFSCREEN | 1 | Offscreen rendering mode. The content to be rendered is first rendered to the offscreen canvas without rounded corners, and then clipped with rounded corners and rendered to the main canvas. **NOTE** 1. Compared with online rendering, offscreen rendering requires additional performance overhead. 2. In offscreen rendering, the content is first rendered on an additional canvas, and then rendered on the main canvas. 3. Use offscreen rendering primarily for multi-layer components requiring rounded corners. For single components, it has effect only when the [clip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#clip12) attribute, [background](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background), or [foreground color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-color) is configured. |

#### ScrollSource12+

Enumerates the sources of scroll operations.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DRAG | 0 | Drag event. |
| FLING | 1 | Inertia scrolling after the drag ends. |
| EDGE_EFFECT | 2 | Edge scrolling effect with **EdgeEffect.Spring**. |
| OTHER_USER_INPUT | 3 | Other user inputs aside from dragging, such as those from the mouse wheel and keyboard events. |
| SCROLL_BAR | 4 | Drag event from the scrollbar. |
| SCROLL_BAR_FLING | 5 | Inertia scrolling with velocity after the scrollbar is released. |
| SCROLLER | 6 | Non-animated methods of the **Scroller** object. |
| SCROLLER_ANIMATION | 7 | Animated methods of the **Scroller** object. |

#### SharedTransitionEffectType

Sets the animation type.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| Static | The target page element remains in a fixed position, with configurable opacity animation. Currently, this effect only takes effect when configured for redirection to the target page. |
| Exchange | The source page element moves to the position of the target page element and scales accordingly. |

#### TouchType

Sets the trigger status type of a touch operation.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Down | 0 | A finger is pressed. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Up | 1 | A finger is lifted. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Move | 2 | A finger moves on the screen in pressed state. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Cancel | 3 | A touch event is canceled. For example: 1. A cancel event is fired when the user holds a finger on the screen and taps the home button to return to the home screen. 2. A cancel event is fired when a stylus is used during an active finger touch. **Atomic service API**: This API can be used in atomic services since API version 11. |
| HOVER_ENTER20+ | 9 | A finger is pressed in accessibility mode. **Atomic service API**: This API can be used in atomic services since API version 20. **Model restriction**: This API can be used only in the stage model. |
| HOVER_MOVE20+ | 10 | The mouse pointer moves in accessibility mode. **Atomic service API**: This API can be used in atomic services since API version 20. **Model restriction**: This API can be used only in the stage model. |
| HOVER_EXIT20+ | 11 | The mouse pointer exits the component in accessibility mode. **Atomic service API**: This API can be used in atomic services since API version 20. **Model restriction**: This API can be used only in the stage model. |
| HOVER_CANCEL20+ | 12 | The triggered event is canceled in accessibility mode. **Atomic service API**: This API can be used in atomic services since API version 20. **Model restriction**: This API can be used only in the stage model. |

#### TitleHeight9+

Sets the recommended height of the title bar.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| MainOnly | 0 | Recommended height (56 vp) of the title bar when only the main title is available. |
| MainWithSub | 1 | Recommended height (82 vp) of the title bar when both the main title and subtitle exist. |

#### TransitionType

Sets the transition type.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| All | 0 | The transition takes effect in all scenarios. |
| Insert | 1 | The transition takes effect when a component is inserted or displayed. |
| Delete | 2 | The transition takes effect when a component is deleted or hidden. |

#### CompetitionStrategy24+

Defines whether the dispatched event is a competitive gesture. In the competitive scenario, only one of the original node and target node of the gesture responds. In the non‑competitive scenario, both nodes can respond simultaneously.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | Indicates that the dispatched event is a non‑competitive gesture. |
| COMPETITION | 1 | Indicates that the dispatched event is a competitive gesture. |

#### TextAlign

Sets the horizontal alignment of the text.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Start | 0 | Aligned with the start. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Center | 1 | Horizontally centered. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| End | 2 | Aligned with the end. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| JUSTIFY10+ | 3 | Aligned with both margins. **Widget capability**: This API can be used in ArkTS widgets since API version 10. **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction**: This API can be used only in the stage model. |
| LEFT23+ | 4 | Left aligned. **Widget capability**: This API can be used in ArkTS widgets since API version 23. **Atomic service API**: This API can be used in atomic services since API version 23. **Model restriction**: This API can be used only in the stage model. |
| RIGHT23+ | 5 | Right aligned. **Widget capability**: This API can be used in ArkTS widgets since API version 23. **Atomic service API**: This API can be used in atomic services since API version 23. **Model restriction**: This API can be used only in the stage model. |

#### TextOverflow

Sets the display mode when the text is too long.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| None | 0 | Overflowing content is clipped at the limit of the maximum line width. **Widget capability**: This API can be used in ArkTS widgets since API version 9. |
| Clip | 1 | Overflowing content is clipped at the limit of the maximum line width. Same effect as **None**. **Widget capability**: This API can be used in ArkTS widgets since API version 9. |
| Ellipsis | 2 | An ellipsis (...) is used to represent text overflow. **Widget capability**: This API can be used in ArkTS widgets since API version 9. |
| MARQUEE10+ | 3 | Text continuously scrolls when text overflow occurs. **Model restriction**: This API can be used only in the stage model. |

#### TextDecorationType

Sets the text decoration type.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| None | 0 | No text decorations. |
| Underline | 1 | Line below the text. |
| Overline | 2 | Line above the text. |
| LineThrough | 3 | Line through the text. |

#### TextCase

Sets the text case.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Normal | 0 | The original case of the text is retained. |
| LowerCase | 1 | All letters in the text are in lowercase. |
| UpperCase | 2 | All letters in the text are in uppercase. |

#### TextHeightAdaptivePolicy10+

Sets the mode of adjusting the text font size to adapt to the layout.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| MAX_LINES_FIRST | 0 | Sets the text height adaptation mode to [maxLines](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#maxlines10) first. |
| MIN_FONT_SIZE_FIRST | 1 | Prioritize the **minFontSize** settings. |
| LAYOUT_CONSTRAINT_FIRST | 2 | Prioritize the layout constraint settings in terms of height. |

#### TextContentStyle10+

Sets the polymorphic style of the text box.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | - | Default style. The caret width is fixed at 1.5 vp, and the caret height is subject to the background height and font size of the selected text. |
| INLINE | - | Inline input style. The background height of the selected text is the same as the height of the text box. This style is used in scenarios where editing and non-editing states are obvious, for example, renaming in the file list view. The **showError** attribute is not supported for this style. This style does not allow for text dragging and dropping. |

#### TextSelectableMode12+

Sets whether text can be selected and focused on.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| SELECTABLE_UNFOCUSABLE | 0 | The text is selectable, but not focusable. Setting the **selection**, **bindSelectionMenu**, or **copyOption** attribute does not affect the behavior. |
| SELECTABLE_FOCUSABLE | 1 | The text is selectable and focusable. It obtains focus when touched. |
| UNSELECTABLE | 2 | The text is not selectable nor focusable. The **selection**, **bindSelectionMenu**, and **copyOption** attributes do not work in this case. |

#### TextDecorationStyle12+

Sets the style of the text decoration.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| SOLID | 0 | Single solid line (default value). |
| DOUBLE | 1 | Double solid line. |
| DOTTED | 2 | Dotted line. |
| DASHED | 3 | Dashed line. |
| WAVY | 4 | Wavy line. |

#### TipsAnchorType20+

Enumerates anchor types of the tooltip.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| TARGET | The tooltip follows the target component. |
| CURSOR | The tooltip follows the cursor position. |

#### VerticalAlign

Sets the vertical alignment mode of child components.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Top | 0 | Top aligned. |
| Center | 1 | Center aligned. This is the default alignment mode. |
| Bottom | 2 | Bottom aligned. |

#### Visibility

Defines the visibility and layout placeholder status of the component.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Visible | 0 | The component is visible. |
| Hidden | 1 | The component is hidden, and a placeholder is used for it in the layout. |
| None | 2 | The component is hidden. It is not involved in the layout, and no placeholder is used for it. |

#### Week

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| Mon | Monday. |
| Tue | Tuesday. |
| Wed | Wednesday. |
| Thur | Thursday. |
| Fri | Friday. |
| Sat | Saturday. |
| Sun | Sunday. |

#### WidthBreakpoint13+

Enumerates the width breakpoint values corresponding to different window width thresholds. The values are returned through [getWindowWidthBreakpoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getwindowwidthbreakpoint13).

**Atomic service API**: This API can be used in atomic services since API version 13.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

The following table lists default width breakpoint thresholds for typical devices, serving as a reference for responsive layout design based on window width breakpoints. Device manufacturers may customize these thresholds through product-specific configurations when needed.

| Name | Value | Description |
| --- | --- | --- |
| WIDTH_XS | 0 | The window width is less than 320 vp. |
| WIDTH_SM | 1 | The window width is greater than or equal to 320 vp and less than 600 vp. |
| WIDTH_MD | 2 | The window width is greater than or equal to 600 vp and less than 840 vp. |
| WIDTH_LG | 3 | The window width is greater than or equal to 840 vp and less than 1440 vp. |
| WIDTH_XL | 4 | The window width is greater than or equal to 1440 vp. |

#### WordBreak11+

Sets the word break rule.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| NORMAL | 0 | Word breaks can occur between any two characters for Chinese, Japanese, and Korean (CJK) text, but can occur only at a space character for non-CJK text (such as English). **Atomic service API**: This API can be used in atomic services since API version 11. |
| BREAK_ALL | 1 | Line breaks can occur between any two characters for non-CJK text. For CJK text, the effect is the same as that of **NORMAL**. **Atomic service API**: This API can be used in atomic services since API version 11. |
| BREAK_WORD | 2 | This option has the same effect as **BREAK_ALL** for non-CJK text, except that it preferentially wraps lines at appropriate characters (for example, spaces). If no breakpoints are found, it breaks between any two characters. For CJK text, the effect is the same as that of **NORMAL**. **Atomic service API**: This API can be used in atomic services since API version 11. |
| HYPHENATION18+ | 3 | Attempts are made to hyphenate words at the end of each line using a hyphen. If a hyphen cannot be added, this option behaves like **BREAK_WORD**. **Atomic service API**: This API can be used in atomic services since API version 18. |

#### XComponentType10+

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Description |
| --- | --- |
| SURFACE | **XComponent** type for EGL/OpenGLES rendering and media data input, with custom content displayed individually on the screen. When the background color is set to black, the display subsystem (DSS) is used. **Atomic service API**: This API can be used in atomic services since API version 11. |
| COMPONENT(deprecated) | [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) type serving as a container component for running non-UI logic to dynamically load and display content. **NOTE** This component is supported since API version 10 and deprecated since API version 12. You are advised to use other container components instead. **Atomic service API**: This API can be used in atomic services since API version 11. |
| TEXTURE | **XComponent** type for EGL/OpenGLES and media data rendering. Custom drawing content is composited with **XComponent**'s native content before display. Key features: 1. Maintains frame synchronization between GPU textures and ArkUI drawing commands. 2. Supports unified animation with built-in components. 3. Utilizes GPU composition, which may have higher power consumption than the SURFACE type using the display subsystem (DSS). **Atomic service API**: This API can be used in atomic services since API version 11. |
| NODE(deprecated) | **XComponent** type serving as a container for native UI nodes, enabling display of page components developed through native APIs. **NOTE** This component is supported since API version 12 and deprecated since API version 20. You are advised to use the [ContentSlot](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-contentslot) component. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### InputEventSubTypeMask

Enumerates input event subtype masks, used to identify different input event subtypes.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| LEFT_MOUSE_DOWN | 1 << 0 | Left mouse button pressed. |
| LEFT_MOUSE_UP | 1 << 1 | Left mouse button released. |
| RIGHT_MOUSE_DOWN | 1 << 2 | Right mouse button pressed. |
| RIGHT_MOUSE_UP | 1 << 3 | Right mouse button released. |
| MIDDLE_MOUSE_DOWN | 1 << 4 | Middle mouse button pressed. |
| MIDDLE_MOUSE_UP | 1 << 5 | Middle mouse button released. |
| LEFT_MOUSE_DRAGGING | 1 << 6 | Left mouse button pressed and dragged. |
| RIGHT_MOUSE_DRAGGING | 1 << 7 | Right mouse button pressed and dragged. |
| MIDDLE_MOUSE_DRAGGING | 1 << 8 | Middle mouse button pressed and dragged. |
| TOUCH_DOWN | 1 << 9 | Touch press. |
| TOUCH_UP | 1 << 10 | Touch release. |
| KEY_DOWN | 1 << 11 | Physical key pressed. |
| KEY_UP | 1 << 12 | Physical key released. |

#### InputEventInterceptAction

Enumerates input event interception actions.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| CONTINUE | 0 | The event is permitted to propagate to the UI framework. |
| BLOCK | 1 | The event is blocked from propagating to the UI framework. |
