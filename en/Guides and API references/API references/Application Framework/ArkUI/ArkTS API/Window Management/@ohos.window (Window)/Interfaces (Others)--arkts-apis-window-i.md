---
title: "Interfaces (Others)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i
fileName: arkts-apis-window-i
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > Window Management > @ohos.window (Window)"
updated: "2026-12-02 11:59:54"
---
# Interfaces (Others)

- The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- For the system capability SystemCapability.Window.SessionManager, use [canIUse()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-syscap#caniuse) to check whether the device supports this system capability and the corresponding APIs.

#### Configuration9+

Describes the parameters for creating a child window or system window.

**Atomic service API**: This API can be used in atomic services since API version 12.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | No | No | Window name. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| windowType | [WindowType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#windowtype7) | No | No | Window type. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| ctx | [BaseContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-basecontext) | No | Yes | Current application context. If no value is passed, no context is used. In the FA model, do not pass in this parameter when creating a child window. Otherwise, an error is reported. In the stage model, you must pass in this parameter when creating a global floating window, modal window, or system window. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| displayId | number | No | Yes | Screen ID of the current window. If it is not set, the screen ID of the parent window is used by default. The value is a non-negative integer and must correspond to an existing screen. In scenarios involving extended screens or heterogeneous virtual screens, a global floating window can be displayed on a specified screen by setting the screen ID. For modal windows and system windows, this parameter takes no effect, and the parent window's screen ID is used by default. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| parentId | number | No | Yes | ID of the parent window. If this parameter is not set, the default value **-1** is used. The default parent window is the main window corresponding to the current application context. In the FA model, the parameter value must be a non-negative integer and must correspond to an existing parent window. This parameter is invalid in the stage model. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| decorEnabled12+ | boolean | No | Yes | Whether to display the window title bar. This parameter is valid only when **windowType** is set to **TYPE_DIALOG**. **true** if enabled, **false** otherwise. The default value is **false**. **System capability**: SystemCapability.Window.SessionManager |
| title12+ | string | No | Yes | Title of the window when **decorEnabled** is set to **true**. The title display area should not go past the left side of the three-button area of the system. Any part that goes beyond will show as an ellipsis. If this parameter is not set, an empty string is used. **System capability**: SystemCapability.Window.SessionManager |

#### SystemBarProperties

Describes the properties of the status bar.

**Atomic service API**: This API can be used in atomic services since API version 12.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| statusBarColor | string | No | Yes | Status bar background color. If this parameter is used as an input parameter, its value is a hexadecimal RGB or ARGB color, which is case-insensitive, for example, '#00FF00' or '#FF00FF00'. If this parameter is used as a return value, its value is always in ARGB format, for example, '#FF00FF00', and the default value is the color configured in the system. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| isStatusBarLightIcon7+ | boolean | No | Yes | Whether any icon on the status bar is highlighted. **true** if highlighted, **false** otherwise. The default value is **false**. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| statusBarContentColor8+ | string | No | Yes | Color of the text on the status bar. After this property is set, the setting of **isStatusBarLightIcon** is invalid. The default value is **'#E5FFFFFF'**. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| navigationBarColor | string | No | Yes | Background color of the three-button navigation bar. If this parameter is used as an input parameter, its value is a hexadecimal RGB or ARGB color, which is case-insensitive, for example, <idp:inline displayname="code" id="code776138103416">'#00FF00' or <idp:inline displayname="code" id="code176138143414">'#FF00FF00'. If this parameter is used as a return value, its value is always in ARGB format, for example, <idp:inline displayname="code" id="code167653817341">'#FF00FF00', and the default value is the color configured in the system. This enum is not supported by HarmonyOS devices. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| isNavigationBarLightIcon7+ | boolean | No | Yes | Whether any icon on the three-button navigation bar is highlighted. **true** if highlighted, **false** otherwise. The default value is **false**. This enum is not supported by HarmonyOS devices. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| navigationBarContentColor8+ | string | No | Yes | Color of the text on the three-button navigation bar. After this property is set, the setting of **isNavigationBarLightIcon** is invalid. The default value is **'#E5FFFFFF'**. This enum is not supported by HarmonyOS devices. **System capability**: SystemCapability.WindowManager.WindowManager.Core |
| enableStatusBarAnimation12+ | boolean | No | Yes | Whether to enable animation for a status bar property change. **true** to enable, **false** otherwise. The default value is **false**. **System capability**: SystemCapability.Window.SessionManager |
| enableNavigationBarAnimation12+ | boolean | No | Yes | Whether to enable animation for a three-button navigation bar property change. **true** to enable, **false** otherwise. The default value is **false**. This enum is not supported by HarmonyOS devices. **System capability**: SystemCapability.Window.SessionManager |

#### StatusBarProperty18+

Describes the properties of the status bar. These properties are returned when you query the status bar's configuration details.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability:** SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| contentColor | string | No | No | Status bar text color, fixed in ARGB format, for example, #E5FFFFFF. |

#### SystemBarStyle12+

Describes the properties of the status bar. These properties are valid for the page-level status bar.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| statusBarContentColor | string | No | Yes | Color of the text on the status bar. The default value is **'#E5FFFFFF'**. |

#### FrameMetrics22+

Enumerates the metrics for frame performance.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| firstDrawFrame | boolean | No | No | Whether the frame is the first frame. **true** for first frame, **false** otherwise. |
| inputHandlingDuration | number | No | No | Duration of gesture handling in a frame, in nanoseconds. |
| layoutMeasureDuration | number | No | No | Duration of layout measurement in a frame, in nanoseconds. |
| vsyncTimestamp | number | No | No | Timestamp marking the start of the current frame, in nanoseconds. |

#### Rect7+

Describes the rectangular area of the window.

Compared with [RectInVP](#rectinvp23), **Rect** uses pixels (px) as the unit and is suitable for scenarios where precise pixel control is required. **RectInVP** uses virtual pixels as the unit and can automatically adapt to different screen densities. Therefore, RectInVP is recommended for most UI scenarios.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

**Atomic service API**: This API can be used in atomic services since API version 11.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | Left boundary of the rectangle, in px. The value must be an integer. |
| top | number | No | No | Top boundary of the rectangle, in px. The value must be an integer. |
| width | number | No | No | Width of the rectangle, in px. The value must be an integer. |
| height | number | No | No | Height of the rectangle, in px. The value must be an integer. |

#### RectInVP23+

Describes the rectangular area of the window, in vp.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | Left boundary of the rectangle, in vp. The value is a floating-point number. |
| top | number | No | No | Top boundary of the rectangle, in vp. The value is a floating-point number. |
| width | number | No | No | Width of the rectangle, in vp. The value is a floating-point number. |
| height | number | No | No | Height of the rectangle, in vp. The value is a floating-point number. |

#### AvoidArea7+

Describes the area to avoid for window content.

When adapting window content for an [immersive layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/immersive-window-feature#immersive-layout), you should adjust the content based on the corresponding **AvoidArea** specified by [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7).

In the avoid area, the application window content is obscured and does not respond to user click events.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

**Atomic service API**: This API can be used in atomic services since API version 11.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| visible9+ | boolean | No | No | This parameter has no actual meaning and is not supported currently. |
| leftRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Rectangle centered to the left of the window's two diagonals. |
| topRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Rectangle centered at the top of the window's two diagonals. |
| rightRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Rectangle centered to the right of the window's two diagonals. |
| bottomRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Rectangle centered at the bottom of the window's two diagonals. |

The figure below shows the meanings of **leftRect**, **topRect**, **rightRect**, and **bottomRect**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/OiDQysFkT0WncmpFj1ncog/en-us_image_0000002828670735.png?HW-CC-KV=V1&HW-CC-Date=20261205T130523Z&HW-CC-Expire=31536000000&HW-CC-Sign=35886164978D69C73641A08740513778038F1F352E29333D823F38E377162BCD)

#### UIEnvAvoidAreaVP23+

Describes the information about the window avoidance area in units of vp, which requires careful attention during [immersive layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/immersive-window-feature#immersive-layout) adaptation.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| visible | boolean | No | No | This parameter has no actual meaning and is not supported currently. |
| leftRect | [RectInVP](#rectinvp23) | No | No | Rectangle centered to the left of the window's two diagonals, in vp. |
| topRect | [RectInVP](#rectinvp23) | No | No | Rectangle centered at the top of the window's two diagonals, in vp. |
| rightRect | [RectInVP](#rectinvp23) | No | No | Rectangle centered to the right of the window's two diagonals, in vp. |
| bottomRect | [RectInVP](#rectinvp23) | No | No | Rectangle centered at the bottom of the window's two diagonals, in vp. |

#### UIEnvWindowAvoidAreaInfoPX23+

Describes [environment variable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-env-system-property) data types for window avoidance areas of different types. All types of window avoidance areas are measured in px.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| statusBar | [AvoidArea](#avoidarea7) | No | No | Avoidance area whose [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) is **TYPE_SYSTEM** type, in px. |
| cutout | [AvoidArea](#avoidarea7) | No | No | Avoidance area whose [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) is **TYPE_CUTOUT** type, in px. |
| keyboard | [AvoidArea](#avoidarea7) | No | No | Avoidance area whose [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) is **TYPE_KEYBOARD** type, in px. |
| navigationIndicator | [AvoidArea](#avoidarea7) | No | No | Avoidance area whose [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) is **TYPE_NAVIGATION_INDICATOR** type, in px. |

#### UIEnvWindowAvoidAreaInfoVP23+

Describes [environment variable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-env-system-property) data types for window avoidance areas of different types. All types of window avoidance areas are measured in vp.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| statusBar | [UIEnvAvoidAreaVP](#uienvavoidareavp23) | No | No | Avoidance area whose [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) is **TYPE_SYSTEM** type, in vp. |
| cutout | [UIEnvAvoidAreaVP](#uienvavoidareavp23) | No | No | Avoidance area whose [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) is **TYPE_CUTOUT** type, in vp. |
| keyboard | [UIEnvAvoidAreaVP](#uienvavoidareavp23) | No | No | Avoidance area whose [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) is **TYPE_KEYBOARD** type, in vp. |
| navigationIndicator | [UIEnvAvoidAreaVP](#uienvavoidareavp23) | No | No | Avoidance area whose [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) is **TYPE_NAVIGATION_INDICATOR** type, in vp. |

#### Size7+

Describes the window size, in px.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

**Atomic service API**: This API can be used in atomic services since API version 11.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | number | No | No | Window width, in px. The value must be an integer. |
| height | number | No | No | Window height, in px. The value must be an integer. |

#### SizeInVP23+

Describes the window size, in vp.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | number | No | No | Window width, in vp. The value is a floating-point number. |
| height | number | No | No | Window height, in vp. The value is a floating-point number. |

#### Position20+

Describes the position of the window or component.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X coordinate, in px. The value must be an integer. |
| y | number | No | No | Y coordinate, in px. The value must be an integer. |

#### RectChangeOptions12+

Describes the value and reason returned upon a window rectangle (position and size) change.

**System capability**: SystemCapability.Window.SessionManager

**Atomic service API**: This API can be used in atomic services since API version 12.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| rect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | New value of the window rectangle. |
| reason | [RectChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#rectchangereason12) | No | No | Reason for the window rectangle change. |

#### AvoidAreaOptions12+

Returns the new avoid area and its type after the system avoid area changes.

**System capability**: SystemCapability.WindowManager.WindowManager.Core

**Atomic service API**: This API can be used in atomic services since API version 12.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [AvoidAreaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#avoidareatype7) | No | No | Type of the new avoid area returned after the system avoid area changes. |
| area | [AvoidArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#avoidarea7) | No | No | New avoid area returned after the system avoid area changes. |

#### WindowProperties

Describes the window properties.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| windowRect7+ | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Window size, which can be obtained via [onPageShow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#onpageshow) or [onForeground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onforeground). Note that the left and top boundaries of the window are calculated relative to the top-left corner of the screen where the window is located. **Atomic service API:** This API can be used in atomic services since API version 11. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| drawableRect11+ | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Size of the rectangle that can be drawn in the window. The upper boundary and left boundary are calculated relative to the top-left vertex of the window. In the stage model, this property should be obtained after [loadContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#loadcontent9) or [setUIContent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setuicontent9) is called to load the page content. **Atomic service API:** This API can be used in atomic services since API version 12. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| type(deprecated) | [WindowType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#windowtype7) | No | No | Window type. Currently, the type returned by the [getWindowProperties()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowproperties9) API for the main window is inaccurate. This parameter has been deprecated since API version 26.0.0. You can use the [windowType](#windowproperties) parameter instead. **Since:** 7 **Deprecated since:** 26.0.0 **Substitutes:** [windowType](#windowproperties) **Atomic service API:** This API can be used in atomic services since API version 12. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| windowType | [WindowType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#windowtype7) | No | Yes | Window type. The default value is [TYPE_MAIN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#windowtype7). **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| isFullScreen | boolean | No | No | Whether the window is in [immersive layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/immersive-window-feature#immersive-layout) and the status bar is hidden. **Atomic service API:** Since API version 12, this interface is supported in atomic services. **System capability:** SystemCapability.WindowManager.WindowManager.Core **Device behavior differences:** - On PC/2-in-1 devices or in desktop mode of other devices: Before HarmonyOS 6.1.1, if the main window or a subwindow is in immersive layout (that is, isLayoutFullScreen is true) and has entered full screen, true is returned; in other cases, the return value is false. Since HarmonyOS 6.1.1, if the main window calls an interface (such as [setSpecificSystemBarEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setspecificsystembarenabled11) or [setWindowSystemBarEnable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowsystembarenable9)) to hide the status bar and is in immersive layout (that is, isLayoutFullScreen is true), the return value is true; in other cases, the return value is false. - On other devices or in other modes: If the main window calls an interface (such as [setSpecificSystemBarEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setspecificsystembarenabled11) or [setWindowSystemBarEnable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowsystembarenable9)) to hide the status bar and is in immersive layout (that is, isLayoutFullScreen is true), the return value is true; in other cases, the return value is false. |
| isLayoutFullScreen7+ | boolean | No | No | Whether the window is in [immersive layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/immersive-window-feature#immersive-layout). For a subwindow, if immersive layout is set, the return value is true. For the main window, if immersive layout is set and the window is in full-screen mode, the return value is true. In other cases, false is returned. **Atomic service API:** Since API version 12, this interface is supported in atomic services. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| focusable7+ | boolean | No | No | Whether the window is focusable. **true** if focusable, **false** otherwise. **Atomic service API:** This API can be used in atomic services since API version 12. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| touchable7+ | boolean | No | No | Whether the window is touchable. **true** if touchable, **false** otherwise. **Atomic service API:** This API can be used in atomic services since API version 12. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| brightness | number | No | No | Screen brightness of the window. The brightness can be set by calling [setWindowBrightness()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbrightness9). The value is a floating-point number. Valid values are in the range [0.0, 1.0] (where **1.0** means the brightest) or the special value **-1.0** (which means that the brightness follows the system). If no value is passed, the brightness follows the system. In this case, the obtained brightness value is **-1.0**. **Atomic service API:** This API can be used in atomic services since API version 11. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| dimBehindValue(deprecated) | number | No | No | Dimness of the window that is not on top. The value is a floating-point number in the range [0.0, 1.0], and the value **1.0** means the dimmest. Note: This property is supported since API version 7 and deprecated since API version 9. Currently, no substitute is available. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| isKeepScreenOn | boolean | No | No | Whether the screen is always on. **true** if always on, **false** otherwise. **Atomic service API:** This API can be used in atomic services since API version 11. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| isPrivacyMode7+ | boolean | No | No | Whether the window is in privacy mode. **true** if the window is in privacy mode, **false** otherwise. You can call [setWindowPrivacyMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowprivacymode9) to set the privacy mode of the window. **Atomic service API:** This API can be used in atomic services since API version 12. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| isRoundCorner(deprecated) | boolean | No | No | Whether the window has rounded corners. **true** if the window has rounded corners; **false** otherwise. Note: This property is supported since API version 7 and deprecated since API version 9. Currently, no substitute is available. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| isTransparent7+ | boolean | No | No | Whether the window background is transparent. **true** if transparent, **false** otherwise. **Atomic service API:** This API can be used in atomic services since API version 12. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| id9+ | number | No | No | Window ID. The value is an integer. **Atomic service API:** This API can be used in atomic services since API version 12. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| displayId12+ | number | No | Yes | ID of the screen where the window is located. By default, the ID of the main screen is returned. The value is an integer. **Atomic service API:** This API can be used in atomic services since API version 12. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| name18+ | string | No | Yes | Window name. The default value is an empty string. **Atomic service API:** This API can be used in atomic services since API version 18. **System capability:** SystemCapability.WindowManager.WindowManager.Core |
| globalDisplayRect20+ | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | Yes | Window size in the global coordinate system. In extended screen scenarios, the top-left corner of the primary screen is used as the coordinate origin. In virtual screen scenarios, the top-left corner of the virtual screen is used as the coordinate origin. The default value is [0, 0, 0, 0]. **System capability:** SystemCapability.Window.SessionManager |

#### DecorButtonStyle14+

Button style of the system title bar.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| colorMode | [ConfigurationConstant.ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configurationconstant#colormode) | No | Yes | Color mode. Buttons automatically adapt to light colors in dark mode and to dark colors in light mode. If this parameter is not set, they will automatically match the system color mode. **Atomic service API**: This API can be used in atomic services since API version 14. |
| buttonBackgroundSize | number | No | Yes | Size of the button when it is highlighted, in vp. The value range is [20, 40], and the default value is **28**. **Atomic service API**: This API can be used in atomic services since API version 14. |
| spacingBetweenButtons | number | No | Yes | Button spacing, in vp. The value range is [8, 24], and the default value is **12**. **Atomic service API**: This API can be used in atomic services since API version 14. |
| closeButtonRightMargin | number | No | Yes | Margin between the close button and the right edge of the window, in vp. The value range is [6, 22], and the default value is **20**. **Atomic service API**: This API can be used in atomic services since API version 14. |
| buttonIconSize20+ | number | No | Yes | Button icon size, in vp. The value range is [16, 24], and the default value is **20**. **Atomic service API**: This API can be used in atomic services since API version 20. |
| buttonBackgroundCornerRadius20+ | number | No | Yes | Button backplate corner radius, in vp. The value range is [4, 8], and the default value is **4**. **Atomic service API**: This API can be used in atomic services since API version 20. |

#### WindowLimits11+

Describes the parameters for window size limits. Applications can obtain the current window size limits (in px) via [getWindowLimits](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowlimits11). Starting from API version 22, they can also be obtained via [getWindowLimitsVP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowlimitsvp22) (in vp).

The actual window size limits applied are determined by the intersection of the default system limits, application configurations, and runtime settings, with the priority (from highest to lowest) as follows:

1. Window size limits configured by the application via setWindowLimits.
2. Window size limits specified by the application via StartOptions when the application starts the window through startAbility. (This approach is supported since API version 17.)
3. Window size limits specified by the application in abilities in the module.json5 file.
4. Default system limits (which vary depending on the product and window type).

**System capability**: SystemCapability.Window.SessionManager

For the **maxWidth**, **maxHeight**, **minWidth**, and **minHeight** properties:

- The default unit is px. Starting from API version 22, the unit can be px or vp, depending on the setting of pixelUnit.
- The value is an integer. Floating-point values will be rounded down.
- The default value is 0, indicating that the property does not change.
- The lower bound of the effective range is the minimum height/width limited by the system.
- The upper bound of the effective range is the maximum height/width limited by the system.
- When the window is larger than the system maximum or smaller than the system minimum, it is automatically adjusted to the system-specified maximum or minimum value.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| maxWidth | number | No | Yes | Maximum window width. The default unit is px. **Atomic service API:** This API can be used in atomic services since API version 12. Before HarmonyOS 6.1, this parameter is mandatory. Since HarmonyOS 6.1, this parameter is optional, and the default value is **0**. |
| maxHeight | number | No | Yes | Maximum window height. The default unit is px. **Atomic service API:** This API can be used in atomic services since API version 12. Before HarmonyOS 6.1, this parameter is mandatory. Since HarmonyOS 6.1, this parameter is optional, and the default value is **0**. |
| minWidth | number | No | Yes | Minimum window width. The default unit is px. **Atomic service API:** This API can be used in atomic services since API version 12. Before HarmonyOS 6.1, this parameter is mandatory. Since HarmonyOS 6.1, this parameter is optional, and the default value is **0**. |
| minHeight | number | No | Yes | Minimum window height. The default unit is px. **Atomic service API:** This API can be used in atomic services since API version 12. Before HarmonyOS 6.1, this parameter is mandatory. Since HarmonyOS 6.1, this parameter is optional, and the default value is **0**. |
| pixelUnit22+ | [PixelUnit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#pixelunit22) | No | Yes | Unit of the window size limits. The default value is **px**. The value can be **px** or **vp**. |

#### TitleButtonRect11+

Describes the rectangle used to hold the minimize, maximize, and close buttons on the title bar. This rectangle is located in the top-right corner of the window.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| right | number | No | No | Right boundary of the rectangle, in vp. The value must be an integer. |
| top | number | No | No | Top boundary of the rectangle, in vp. The value must be an integer. |
| width | number | No | No | Width of the rectangle, in vp. The value must be an integer. |
| height | number | No | No | Height of the rectangle, in vp. The value must be an integer. |

#### MoveConfiguration15+

Describes the window movement configuration.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| displayId | number | No | Yes | Target display ID. The value must be an integer. If a non-integer is passed in, the value is rounded down. The default value is **undefined**. If this parameter is passed in, the window is positioned relative to the top-left corner of the target display. This parameter takes effect only for the main screen and extended screen. If this parameter is left empty or set to **undefined**, or the target display ID does not exist, the window is positioned relative to the top-left corner of the current display. |

#### WindowDensityInfo15+

Describes the information about the display density of the screen where the window is located and the window's custom display density. It is a scale factor independent of pixel units, that is, a factor for scaling display size.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| systemDensity | number | No | No | System's display size scale factor for the screen where the window is located. The value ranges from 0.5 to 4.0 and varies according to user settings. |
| defaultDensity | number | No | No | Default display size scale factor for the screen where the window is located. The value ranges from 0.5 to 4.0 and varies with the screen. |
| customDensity | number | No | No | Custom display size scale factor of the window. The value ranges from 0.5 to 4.0. If this parameter is left unspecified, the system's display size scale factor is used. This parameter takes effect only for main windows. For child windows, modal windows, global floating windows, or system windows, it is equivalent to the system's display size scale factor (**systemDensity**). |

#### WindowFocusState

Describes the information about the change of the window focus state.

**Since**: 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isFocused | boolean | No | No | Whether the window is focused. **true** if focused, **false** otherwise. |
| focusChangeReason | [FocusChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#focuschangereason) | No | No | Reason for the focus state change. |
| nextFocusedWindowId | number | No | Yes | ID of the next focused window. This parameter is valid only when the current window is not focused and the next focused window is in the same process as the current window. The default value is **undefined**. |
| prevFocusedWindowId | number | No | Yes | ID of the previous focused window. This parameter is valid only when the current window is focused and the previous focused window is in the same process as the current window. The default value is **undefined**. |

#### WindowInfoOptions

Describes the window layout information filtering options.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| excludeSystemWindows | boolean | No | Yes | Whether to exclude system windows. The value **true** indicates yes and the value **false** indicates no. The default value is **false**. |
| foregroundAboveWindow | number | No | Yes | ID of a window. Windows whose level is not higher than that of this window will be filtered out. Only information about windows whose level is higher than that of this window will be returned. The default value is **0**, indicating that this option is ignored. If the passed value is less than 0, error code 1300016 will be returned. A non-existent window ID is treated as **0**. |
| foregroundBelowWindow | number | No | Yes | ID of a window. Windows whose level is not lower than that of this window will be filtered out. Only information about windows whose level is lower than that of this window will be returned. The default value is **0**, indicating that this option is ignored. If the passed value is less than 0, error code 1300016 will be returned. A non-existent window ID is treated as **0**. If both **foregroundBelowWindow** and **foregroundAboveWindow** are set to a valid value but the level of the window specified by **foregroundBelowWindow** is not higher than that of the window specified by **foregroundAboveWindow**, an empty array will be returned. |

#### WindowLayoutInfo15+

Describes the information about the window layout.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| windowRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Window rectangle, that is, the position and size of the window on the display. **Atomic service API**: This API can be used in atomic services since API version 15. |
| windowAlpha | number | No | Yes | Window opacity. The value range is [0.0, 1.0], where **0.0** indicates completely transparent, and **1.0** indicates completely opaque. The default value is **-1.0**, indicating that the window opacity is not obtained or the query fails. Note: This opacity does not refer to the window background color opacity (which can be set via [setWindowBackgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowbackgroundcolor9)). **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |

#### WindowPositionParams

Describes the position parameters used when adjusting the z-index of the main window.

**Since**: 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| windowId | number | No | No | ID of the main window whose z-index is to be adjusted. The window must be the main window in the current application process. The value must be an integer greater than 0. It is recommended to use the [getWindowProperties()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowproperties9) API to obtain the window ID. |
| insertAfter | number | No | No | Position to which the window is adjusted. When the value is greater than 0, it indicates the ID of another main window, and the main window whose z-index is to be adjusted will be placed below that main window. For the z-index adjustment operations corresponding to other values, see [WindowPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#windowposition). |

#### KeyboardInfo18+

Describes the information about the soft keyboard window.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| beginRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Position and size of the soft keyboard before the animation starts. **Atomic service API**: This API can be used in atomic services since API version 18. |
| endRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Position and size of the soft keyboard after the animation ends. **Atomic service API**: This API can be used in atomic services since API version 18. |
| animated20+ | boolean | No | Yes | Whether there is a show/hide animation. **true** if there is a show/hide animation, **false** otherwise. **Atomic service API**: This API can be used in atomic services since API version 20. |
| config20+ | [WindowAnimationConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#windowanimationconfig20) | No | Yes | Animation configuration. **Atomic service API**: This API can be used in atomic services since API version 20. |

#### ShowWindowOptions20+

Describes the parameters for displaying a child window or system window.

**System capability**: SystemCapability.Window.SessionManager

**Atomic service API**: This API can be used in atomic services since API version 20.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| focusOnShow | boolean | No | Yes | Whether the window automatically gains focus when [showWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#showwindow20) is called. The default value is **true**. This parameter does not take effect for the main window, modal window, and dialog boxes. |

#### WindowAnimationConfig20+

Describes the configuration for window animation.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| curve | [WindowAnimationCurve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#windowanimationcurve20) | No | No | Type of animation curve. |
| duration | number | No | Yes | Duration for playing the animation, in milliseconds (ms). The value range is [0, 3000]. If the value exceeds the range, error code 1300016 is returned. The default value is **0**, indicating that the animation is not played. Whether it is required depends on the animation curve type. |
| param | [WindowAnimationCurveParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-t#windowanimationcurveparam20) | No | Yes | Parameters for the animation curve. Whether it is required depends on the animation curve type. If not set, the default value is empty. |

#### WindowSnapshotAnimationConfig

Window screenshot animation configuration. This parameter can be configured only when the [maximizeWithOptions()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#maximizewithoptions) or [recover()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#recover) API is called.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| duration | number | No | Yes | Duration of the screenshot fade-out animation, in milliseconds. The value must be a non-negative integer. If a floating-point value is passed, it will be rounded down. If this parameter is not specified, the default value is used. The default value is **400** for the scenario where the full-screen mode and floating window mode are switched, and **250** for other scenarios. The value range is [0, 400]. If the value is out of the range, an error will be reported. |
| delay | number | No | Yes | Screenshot fade-out animation delay duration, in milliseconds. The value must be a non-negative integer. If a floating-point value is passed, it will be rounded down. If this parameter is not specified, the default value is used. The default value is **350** for the scenario where the full-screen mode and floating window mode are switched, and **50** for other scenarios. The value range is [0, 350]. If the value is out of the range, an error will be reported. |

#### MaximizeOptions

Maximum configuration options.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| maximizePresentation | [MaximizePresentation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#maximizepresentation12) | No | Yes | Layout mode when the window is maximized. The default value is [MaximizePresentation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#maximizepresentation12).ENTER_IMMERSIVE. |
| acrossDisplayPresentation | [AcrossDisplayPresentation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#acrossdisplaypresentation) | No | Yes | Cross-screen policy for foldable devices. The default value is [AcrossDisplayPresentation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#acrossdisplaypresentation).FOLLOW_ACROSS_DISPLAY_SETTING. This parameter can be set only for the main window. Using it for non-main windows results in error code 1300004. **Device behavior differences**: This API is supported on 2-in-1 devices with folding capabilities. On other device types, this API does not take effect. |
| snapshotAnimationConfig | [WindowSnapshotAnimationConfig](#windowsnapshotanimationconfig) | No | Yes | Screenshot animation configuration. When a window is maximized or restored to a [freeform window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#freeform-window), the system uses a screenshot animation to mask the transition of application layout changes. You can use this property to specify the delay and duration of the screenshot fade-out animation. This setting can only be applied to the main window. If not specified for the main window, the system default animation is used. Child windows have no screenshot animation by default, meaning both duration and delay are **0**. Passing other animation parameters to child windows will return error code 1300004. When duration is set to **0**, the screenshot animation is disabled. |

#### WindowInfo18+

Describes the window information.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| rect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Window size. |
| bundleName | string | No | No | Bundle name of the application. |
| abilityName | string | No | No | Ability name. |
| windowId | number | No | No | Window ID. |
| windowStatusType | [WindowStatusType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#windowstatustype11) | No | No | Window mode. |
| isFocused | boolean | No | Yes | Whether the window gains focus. **true** if the window gains focus, **false** otherwise. The default value is **false**. The return value is the same as that of the [isFocused()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#isfocused12) API. |
| globalDisplayRect20+ | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | Yes | Window size in the global coordinate system. The width and height are the original values that are not scaled. In extended screen scenarios, the top-left corner of the primary screen is used as the coordinate origin. In virtual screen scenarios, the top-left corner of the virtual screen is used as the coordinate origin. The default value is [0, 0, 0, 0]. |
| displayId | number | No | Yes | ID of the screen where the window is located. By default, the ID of the main screen is returned. The value is an integer. **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |
| globalRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | Yes | Actual display area of the window on the physical screen, with the upper left corner of the screen as the coordinate origin. If the window has been resized, the actual on-screen location and size of the window after resizing are returned. The default value is [0, 0, 0, 0]. **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |

#### TransitionAnimation20+

Describes the window transition animation.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| config | [WindowAnimationConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#windowanimationconfig20) | No | No | Transition animation configuration. |
| opacity | number | No | Yes | Opacity of the window during the transition animation. If this parameter is set to **0**, the window is completely transparent. The default value is **1.0**. When the animation type is **WindowTransitionType.DESTROY**, this represents the opacity at the end of the animation. The value range is [0, 1.0]. If the value is out of range, error code 1300016 is returned. The value is reset to **1.0** when the animation ends. This parameter is stored with float32 precision. The value obtained through [getWindowTransitionAnimation()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowtransitionanimation20) may differ slightly from the input value due to precision truncation caused by double-to-float conversion in the system. |

#### StartAnimationParams20+

Describes the parameters for the startup animation.

The configuration is valid only for transitions between different abilities within the same application.

The configuration is valid only full-screen applications.

**Device behavior differences**: The API is supported on phones that are not working in [free windows](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#free-windows) mode and tablets that are working in neither free windows nor desktop mode. On phones and tablets in free windows or desktop mode and other devices, this API neither takes effect nor returns an error.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [AnimationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#animationtype20) | No | No | Window animation type, which specifies the animation effect used when the window is started, such as fade-in and fade-out. |

#### WindowCreateParams20+

Describes the window parameters during application startup.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| animationParams | [StartAnimationParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#startanimationparams20) | No | Yes | Parameters for the startup animation. The default value is **undefined**. If this parameter is not set, the default animation of the system is used. |
| needAnimation23+ | boolean | No | Yes | Whether to enable the window creation animation. If this parameter is set to **true**, the system's default animation will be used. If this parameter is set to **false**, the window creation animation is disabled. This value takes effect for [freeform windows](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#freeform-window) only. If this parameter is not set, it defaults to **undefined** and the system's default animation will be used. **Model restriction**: This API can be used only in the stage model. |
| minimizeOnStart | boolean | No | Yes | Whether the window starts in the minimized state. **true** indicates that the current window starts in the minimized state, and **false** indicates that the window starts in the foreground. The default value is **false**. This parameter takes effect only when it is passed between the processes within the same application. If the main window to be started is already in the foreground, passing **true** or **false** does not take effect and no error is reported. If the main window to be started is already in the background, passing **true** does not take effect and no error is reported, while passing **false** takes effect. If the main window is started for the first time, both **true** and **false** take effect. **Device behavior differences:** This parameter can be used properly on PC/2-in-1 devices and on other devices in desktop mode. When used as an input parameter on other devices and in other modes, it does not take effect and no error is reported. **Since:** 26.0.1 **Model restriction:** This API can be used only in the stage model. |
| excludeFromDock | boolean | No | Yes | Whether to hide the dock bar icon and preview window. **true** indicates that the current window hides the dock bar icon and preview window, and **false** indicates that the window displays the dock bar icon and preview window normally. The default value is **undefined**, which does not change the display of the dock bar icon and preview window. This parameter takes effect only when it is passed between the processes within the same application. The party to be started needs to add the application icon to the status bar. The setting is invalid when the main window to be started is in the foreground. **Device behavior differences:** This parameter can be used properly on PCs/2-in-1 devices and on other devices in desktop mode. When used as an input parameter on other devices and in other modes, it does not take effect and no error is reported. **Since:** 26.0.1 **Model restriction:** This API can be used only in the stage model. |
| excludeFromRecent | boolean | No | Yes | Whether to hide the preview window in the recent tasks view. **true** indicates that the current window hides the preview window in the recent tasks view, and **false** indicates that the window displays the preview window in the recent tasks view normally. The default value is **undefined**, which does not change the display of the preview window in the recent tasks view. This parameter takes effect only when it is passed between the processes within the same application. The party to be started needs to add the application icon to the status bar. The setting is invalid when the main window to be started is in the foreground. **Device behavior differences:** This parameter can be used properly on PCs/2-in-1 devices and other devices in desktop mode. When used as an input parameter on other devices and in other modes, it does not take effect and no error is reported. **Since:** 26.0.1 **Model restriction:** This API can be used only in the stage model. |

#### Callback15+

Callback<T, V = void> {

(data: T): V;

}

Describes a generic callback function.

You can set **data** to customize the parameter type of the information returned by the callback.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.Window.SessionManager

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| data | T | Yes | Parameter of type T that needs to be passed when the callback function is called. |

**Return value**

| Type | Description |
| --- | --- |
| V | Value of type V. |

#### RotationChangeInfo19+

Describes the window information obtained during window rotation changes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [RotationChangeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#rotationchangetype19) | No | No | Window rotation event type, such as window about to rotate and window rotation finished. |
| orientation | number | No | No | Display orientation of the window. - **0**: portrait. - **1**: reverse landscape. - **2**: reverse portrait. - **3**: landscape. Note that the orientation here is different from the orientation property of the display object. |
| displayId | number | No | No | ID of the screen where the window is located. The value must be an integer. |
| displayRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Size of the rectangle after the screen where the window is located is rotated. |

#### RotationChangeResult19+

Describes the information returned by the application during window rotation changes. The system uses the information to adjust the size of the current window rectangle. If the returned information is about the rotation change of the main window, the system does not change the size of the main window.

There are limitations on the size of application windows and system windows. For details about specific restrictions and rules, see [resize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#resize9).

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| rectType | [RectType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#recttype19) | No | No | Coordinate system type for the window rectangle, used to specify the coordinate system for the window rectangle, such as screen coordinate system or parent window coordinate system. |
| windowRect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | No | Information about the window's rectangle relative to the screen or parent window coordinate system. |

#### OrientationResult

Enumerates the result of setting the window display orientation.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| executionResult | [OrientationExecutionResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#orientationexecutionresult) | No | No | Enumeration indicating the execution result of the window orientation setting, such as effective, ineffective, and suspended. |

#### SubWindowOptions11+

Describes the parameters used for creating a child window.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title11+ | string | No | No | Title of the child window. The rightmost end of the title display area should not go past the leftmost end of the three-button area of the system. Any part that goes beyond will show as an ellipsis. **Atomic service API:** This API can be used in atomic services since API version 12. |
| decorEnabled11+ | boolean | No | No | Whether to show the title bar of the child window. The value **true** indicates yes, and the value **false** indicates no. **Atomic service API:** This API can be used in atomic services since API version 12. |
| isModal12+ | boolean | No | Yes | Whether the modal property is enabled for the child window. It takes effect only when the independent child window property is not enabled for the child window, that is, when **zLevelAboveParentLoosened** is not set. **true** if enabled, **false** otherwise. The default value is **false**. **Atomic service API:** This API can be used in atomic services since API version 12. |
| modalityType14+ | [ModalityType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-e#modalitytype14) | No | Yes | Modality type of the child window. It can be set and takes effect only when the modality property is enabled for the child window (that is, [isModal](#subwindowoptions11) is set to **true**). Otherwise, setting this parameter throws an exception (error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed)). If not set, the default value is **WINDOW_MODALITY**. **Atomic service API:** This API can be used in atomic services since API version 14. |
| windowRect18+ | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7) | No | Yes | Rectangle of the child window. The size of the child window is limited. For details, see [resize()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#resize9). If this parameter is not set and [showWindow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#showwindow9) is not called, the default value {left: 0, top: 0, width: 0, height: 0} is used. For details, see [Subwindow Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/subwindow-guide). **Atomic service API:** This API can be used in atomic services since API version 18. |
| zLevel18+ | number | No | Yes | Z-level of the child window. This parameter is valid only when the modal property is not enabled for the child window, that is, **isModal** is not set. The value is an integer in the range [-10000, 10000]. Floating-point numbers will be rounded down. The default value is **0**. **Atomic service API:** This API can be used in atomic services since API version 18. |
| maximizeSupported19+ | boolean | No | Yes | Whether the child window supports maximization. **true** if supported, **false** otherwise. The default value is **false**. **Atomic service API:** This API can be used in atomic services since API version 19. **Device behavior differences:** This parameter can be used properly on devices that support the [freeform window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-terminology#freeform-window) mode and are currently in that mode. On devices that do not support the freeform window mode, the API call will neither take effect nor report an error when this parameter is used as an input. On devices that support the freeform window mode but are not currently in that mode, the API call will neither take effect nor report an error when this parameter is used as an input, and the setting will take effect after the devices switch to that mode. |
| outlineEnabled20+ | boolean | No | Yes | Whether the child window displays an outline. **true** if displayed, **false** otherwise. The default value is **false**. **Atomic service API:** This API can be used in atomic services since API version 20. **Device behavior differences:** This parameter can be used properly on PCs/2-in-1 devices and other devices in desktop mode. When it is used as an input parameter on other devices and in other modes, the corresponding API does not take effect and no error is reported. |
| zLevelAboveParentLoosened | boolean | No | Yes | Whether the child window is an [independent child window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-type-overview#auxiliary-window). The value **true** indicates that the child window is an independent child window, and **false** indicates that the child window is not an independent child window. If not set, it defaults to false. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |

#### KeyFramePolicy20+

Describes the configuration for keyframe policies.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| enable | boolean | No | No | Whether to enable keyframes. The value **true** indicates that the keyframe policy is enabled. When a window is dragged, the layout changes based on the keyframe policy. The value **false** indicates that the keyframe policy is disabled, and the window layout changes smoothly when dragged. |
| interval | number | No | Yes | Time interval for triggering keyframe layout changes via dragging, in ms. The default value is **1000**. If the dragging duration reaches this value, the layout change is triggered. A larger value indicates a longer dragging duration required for the change. The value is a positive integer. Floating-point values are rounded down. It works with **distance** using an OR condition. If either of them is met, the layout change starts. |
| distance | number | No | Yes | Distance interval for triggering keyframe layout changes via dragging, in px. The default value is **1000**. If the dragging distance reaches this value, the layout change is triggered. A larger value indicates a longer dragging distance required for the change. The value is **0** or a positive integer. Floating-point values are rounded down. If the value is **0**, the drag distance is ignored, and the layout change is determined solely by the value of **interval**. It works with **interval** using an OR condition. If either of them is met, the layout change starts. |
| animationDuration | number | No | Yes | Duration of the animation for keyframe layout changes, in ms. The default value is **100**. The value is **0** or a positive integer. Floating-point values are rounded down. |
| animationDelay | number | No | Yes | Delay before the animation for keyframe layout changes starts, in ms. The default value is **100**. The value is **0** or a positive integer. Floating-point values are rounded down. |

#### MainWindowInfo21+

Describes the main window information.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| displayId | number | No | No | ID of the screen where the main window is located. The value must be a positive integer. |
| windowId | number | No | No | ID of the main window. The value must be a positive integer. |
| showing | boolean | No | No | Foreground/Background status of the main window. **true** if the main window is in the foreground, **false** otherwise. |
| label | string | No | No | Task name of the main window. |

#### WindowSnapshotConfiguration21+

Describes the configuration of the main window screenshot.

**System capability**: SystemCapability.Window.SessionManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| useCache | boolean | No | Yes | Whether the existing screenshot of the main window should be used. The default value is **true**. When it is set to **true**, the system uses the existing screenshot of the main window, or captures the latest screenshot if no existing screenshot is saved. When it is set to **false**, the system captures the latest screenshot of the main window. |
