---
title: "Foldable PC App Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-mate-book-fold
fileName: bpta-mate-book-fold
lang: en
section: "Best practices > Multi-device development > Multi-Device Experience Optimization > PC"
updated: "2026-11-23 13:51:57"
---
# Foldable PC App Development

#### Overview

With its unique folding design, full-screen touch control, and [virtual keyboard](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/foldable-pc-0000002322600098), the foldable PC integrates the all-in-one PC, laptop, and tablet, and has improved its form innovation and interaction experience.

In addition to the basic functions of traditional computers, this device has the following core features:

1. Device states: half-folded (with full-size keyboard opened), half-folded (with full-size keyboard closed), landscape unfolded, portrait unfolded, and external display.
2. Interaction design: In the half-folded state, the upper and lower screens can be operated independently. Users can click the keyboard icon in the lower right corner of the desktop or use eight or more fingers to tap the screen to display the full-size virtual keyboard, achieving the operation experience of a traditional computer.
3. Screen direction: In the half-folded state, only the fixed display direction is supported, and screen rotation is not supported. In the unfolded state, three screen display directions (display.Orientation) are supported: landscape (1: LANDSCAPE), reverse landscape (3: LANDSCAPE_INVERTED), and portrait (0: PORTRAIT). Screen rotation is enabled by default and cannot be disabled.

When the magnetic keyboard is attached to the lower screen, the device enters the half-folded state (with full-size keyboard opened). In this case, the lower screen cannot be used.

Currently, the foldable PCs include the MateBook Fold series.

| Product Name | Effect |
| --- | --- |
| **MateBook Fold series** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/UIgxsBOISGaRKL1wbxZBHQ/en-us_image_0000002795404104.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0CB3EEF948346BDAB04E17E336EE4F395625932A0E41606D730F8471B5A8CE5) |

This topic provides the development guidelines for improving user experience of foldable PC apps. For details about the basic common capabilities of multi-device development, see [One-Time Development for Multi-Device Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

#### Hardware Specifications

This section uses MateBook Fold as an example to describe the hardware specifications of foldable PCs, such as the screen size, camera, and folding capability.

#### Screen Specification Information

Foldable PCs have different properties such as resolution and screen width in different folding states. The details are as follows:

- In the half-folded state (with the full-size keyboard closed), the device has two screens: displayId is 0 for the upper screen and 999 for the lower screen. In the half-folded state (with the full-size keyboard displayed) and unfolded state, only the screen with displayId set to 0 is displayed.
- The height of the toolbar at the bottom of foldable PCs is fixed at 118 px. However, in different foldable PC statuses, the available width and height (availableWidth/availableHeight) of the screen vary according to the width and position of the toolbar.
- When a foldable PC is connected to an external display, it automatically enters the landscape unfolded state, and the screen orientation is reverse landscape. In this case, the foldable PC is used as the primary display (displayId: 0) by default, and the external display is used as the secondary display (displayId depends on the connected port). You can use the getWindowProperties() API to obtain the attribute WindowProperties of the current window and determine which screen the window is located on based on the displayId field.

**Screen Specifications in Half-Folded State**

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| [Screen Rotation Angle (rotation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |  |  |
| Device State | Half-folded (with full-size keyboard opened) | Half-folded (with full-size keyboard closed) | N/A | N/A | N/A |  |
| Effect in Half-Folded State | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/j0C3iwZZRd-WHKxLi0boZA/en-us_image_0000002795564050.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=62D5DE4802D3F6515431B3FA8302F9913A7324BEA975C6D846F12361EE8160DE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/sufxQJMgS-GxgvhA-6sTsQ/en-us_image_0000002824004091.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BDF08D42EB4EEAE5ED65C2AEE973074D523C289D9940C29CB7D3301FFD17D65) | N/A | N/A | N/A |  |
| [Screen Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10) | Portrait (**PORTRAIT**) | N/A | N/A | N/A |  |  |
| Display ID | displayId: 0 | displayId: 0 | displayId: 999 | N/A | N/A | N/A |
| Resolution (px) | 2472 × 1608 | 2472 × 1608 | 2472 × 1606 | N/A | N/A | N/A |
| Resolution (vp) (Rounded Down) | 1373 × 893 | 1373 × 893 | 1373 × 892 | N/A | N/A | N/A |
| Available Screen Width and Height (px) | 2472 × 1490 (the height of the bottom toolbar is 118 px) | 2472 × 1608 | 2472 × 1488 (the height of the bottom toolbar is 118 px) | N/A | N/A | N/A |
| Available Screen Width and Height (vp) (Rounded Down) | 1373 × 827 | 1373 × 893 | 1373 × 826 | N/A | N/A | N/A |
| [Horizontal and Vertical Breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301) | lg for horizontal breakpoints and sm for vertical breakpoints | lg for horizontal breakpoints and sm for vertical breakpoints | lg for horizontal breakpoints and sm for vertical breakpoints | N/A | N/A | N/A |

**Screen specifications in unfolded state**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| [Screen Rotation Angle (rotation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |  |
| Device State | Portrait unfolded state | Landscape unfolded state | N/A | Landscape unfolded state | External display |
| Effect in Unfolded State | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/g4YFi6GoSxOp-PZMq03NRA/en-us_image_0000002795404120.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=20E244580325EDF3BEC5E7B450E57F945B96EDF80860CCDCADADE5405B3FF5A5) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/Um-g98WLSrysZKJuxHsrTQ/en-us_image_0000002795564044.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AB0AF8E8B26E53F30DCFA85927B0D4B4D8B7D71A55FA0EBB0528395850C3343) | N/A | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/KqAbs0QLQBeQr2seesx43g/en-us_image_0000002823964099.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4BC144F161CC7194FE663DC492986BB2A4D691307F207222FD230E7236FD517) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/-Pd2PFpoQtS6buJCE3jc-A/en-us_image_0000002824004129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2669E22B7856835EAC3BAD7C7D4F0B03D4753038EB6CC1181ED7DF531948631) |
| [Screen Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10) | Portrait (**PORTRAIT**) | Landscape (**LANDSCAPE**) | N/A | Inverted landscape (**LANDSCAPE_INVERTED**) |  |
| Display ID | displayId: 0 | displayId: 0 | N/A | displayId: 0 | Primary display: displayId is 0. External display: displayId is related to the connected port. |
| Resolution (px) | 2472 × 3296 | 3296 × 2472 | N/A | 3296 × 2472 | 3296 × 2472 |
| Resolution (vp) (Rounded Down) | 1373 × 1831 | 1831 × 1373 | N/A | 1831 × 1373 | 1831 × 1373 |
| Available Screen Width and Height (px) | 2472 × 3178 (the height of the bottom toolbar is 118 px) | 3296 × 2354 (the height of the bottom toolbar is 118 px) | N/A | 3296 × 2354 (the height of the bottom toolbar is 118 px) | 3296 × 2354 (the height of the bottom toolbar is 118 px) |
| Available Screen Width and Height (vp) (Rounded Down) | 1373 × 1765 | 1831 × 1307 | N/A | 1831 × 1307 | 1831 × 1307 |
| [Horizontal and Vertical Breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301) | lg for horizontal breakpoints and lg for vertical breakpoints | xl for horizontal breakpoints and sm for vertical breakpoints | N/A | xl for horizontal breakpoints and sm for vertical breakpoints | xl for horizontal breakpoints and sm for vertical breakpoints |

**Common APIs**

- APIs for obtaining screen objects
  [Display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#display) objects include the width and height of the screen and the width and height of the available area on the screen. The following figure shows the corresponding display area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/yZBK5C3aQpOHyZotP-H55w/en-us_image_0000002795404144.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0F2D2837AB146C0335B2AC1461CB8F2B3039A6550CD7530CA4AA83315CF4B21)
  | API | Description |
  | --- | --- |
  | [display.getAllDisplays()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetalldisplays9) | Obtains all **Display** objects. The preceding figure shows the display areas of different device forms. |
  | [display.getDisplayByIdSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdisplaybyidsync12) | Obtains the **Display** object based on **displayId**. For details about **displayId**, see the screen ID row in the table in [Screen Specification Information](#section9491153322214). In the half-folded state (with full-size keyboard disabled), there are two screens. The **displayId** of the upper screen is **0**, and the **displayId** of the lower screen is **999**. In other states, the **displayId** of the foldable PC screen is **0**. |
  | [display.getDefaultDisplaySync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdefaultdisplaysync9) | Obtains the default **Display** object. In the half-folded state (with full-size keyboard disabled), the **Display** object obtained is the upper screen whose **displayId** is **0**. In other states, the **Display** object obtained is shown in the preceding figure. |
  | [display.getPrimaryDisplaySync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetprimarydisplaysync14) | Obtains the information about the primary display. For a foldable PC, when an external display is connected, the **Display** object of the current primary screen is obtained. When no external display is connected, the **Display** object whose **displayId** is **0** on the screen of the device is obtained. |
  | [display.on('add'\|'remove'\|'change')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonaddremovechange) | Enables the listening for new, removed, and changed screens. |
  display.on('add'|'remove'|'change')
  is triggered in the following scenarios:
  - display.on('add'): half-folded state (full-size keyboard opened) - > half-folded state (full-size keyboard closed), unfolded state - > half-folded state, and external display connected
  - display.on('change'): display changes, including changes to the fold status, screen orientation, and available area
  - display.on('remove'): half-folded state (full-size keyboard closed) -> half-folded state (full-size keyboard opened), half-folded state -> unfolded state, and external display disconnected

#### Camera Hardware Information

The camera has a default [lens installation angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#camera-lens-installation-angle). When using the camera, you need to consider both the lens angle and the device rotation angle. For details, see [Preview Rotation Angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#preview-rotation-angle). When the screen orientation is the same matches the preview orientation, the angle of the front camera and the rotation angle of the preview stream to be set are as follows. The camera parameters in different device states are the same.

|  |  |  |  |
| --- | --- | --- | --- |
| Screen Rotation Angle (rotation) | 0 (0°) | 1 (90°) | 3 (270°) |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/wLexZTqSThG0H8vpjM5Oyw/en-us_image_0000002823964093.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CD0194EBAA63072EAB5B670E2D5B830D32CDA879EF4CE36567FD250812EB980) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/BrYUeXEHQUy-QBFgQPog4A/en-us_image_0000002795404114.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=910BED42E06F029FBD385BA75BB05C12D8869CEDF09BA2C14C59B198589A7DC9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/bjeR7ygHT6GouVJ3mxI2Lg/en-us_image_0000002824004105.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2361151508309F914E2D2C1B8DEE49FCD9799CF4447E5B6A4C6D4C1B1860D90D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/4Vr8-pvlQ1WcegdCZ-zeVQ/en-us_image_0000002795564092.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCAAEC1C47BE83B4537403A9D6CE9D6EEDC5B902D94E253C178DB738216D43C6) |
| Front Camera Lens Angle | 270° | 270° | 270° |
| Preview Rotation Angle | 270°+0°=270° | 270°+90° = 0° | 270°+270° = 180° |
| Rear Camera Lens Angle | No rear camera |  |  |

#### Device Folding Capabilities

Foldable PCs have a unique folding feature and display different features in different fold states.

The [display.isFoldable()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayisfoldable10) API can be used to determine whether the device supports folding. If so, **true** is returned. Otherwise, **false** is returned. The [display.getFoldStatus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10) API can be used to obtain the current folding state of a device. For details about the returned result, see [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldstatus10). The following table uses Matebook Fold as an example to describe the folded state and attributes of a foldable PC.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Device State | Half-folded (with full-size keyboard opened) | Half-folded (with full-size keyboard closed) | Landscape unfolded state | Portrait unfolded state |
| Effect | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/hedxm6rMS_WCtKiNQrsb4A/en-us_image_0000002824004077.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CDBAFB16A71E22EBA0A6265CC3D1989C37DA332D313F63AECD871000CAADCCD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/84mgDLOMRda-jrdOHkduDg/en-us_image_0000002823964113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D26B73A7DD2033D0BCC700AA5B73CAF01A1D97FF96C07ECF7DBA3D5B3649398) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/KLC2_Y2JS0Sv6FYPZiEZeQ/en-us_image_0000002823964131.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A922F3A87E3F679BC1036C45BE555F1BD96F0C1E4679A264C3F15AA0A9A5278) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/BH-Xq9gjTF2g18bh5Yx60w/en-us_image_0000002795564080.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1139F2E9EAE84AEBC53AFB7D9C58423E20FF2A0BF2CD888A32A8FDF0602DB0B) |
| isFoldable | true |  |  |  |
| [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldstatus10) | FOLD_STATUS_HALF_FOLDED | FOLD_STATUS_EXPANDED |  |  |
| [FoldCreaseRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldcreaseregion10) | {"left":0,"top":1608,"width":2472,"height":82} |  |  |  |

The following table lists the common APIs for device folding capabilities.

- APIs for obtaining the folding status of a device
  | API | Description |
  | --- | --- |
  | [display.getFoldStatus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10) | Actively obtains the current folding status of the foldable device. For details about the fold status, see the **FoldStatus** row in the preceding table. |
  | [display.on('foldStatusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayonfoldstatuschange10) | Enables the listener on the fold status changes. When the physical fold status (**FoldStatus**) of the current device changes, the callback is triggered to return the current fold status of the device. |
- APIs for obtaining the available area
  | API | Description |
  | --- | --- |
  | display.[getAvailableArea()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#getavailablearea12) | Obtains the available area on the current device screen. This API uses a promise to return the result. Only computers are supported. |
  | display.[on('availableAreaChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#onavailableareachange12) | Subscribes to change events of the available area on the current device screen. This API uses an asynchronous callback to return the result. Only computers are supported. |
  | [display.getDisplayByIdSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetdisplaybyidsync12) | Returns the **Display** object corresponding to **displayId**. including a width (**availableWidth**) and a height (**availableHeight**) of the available area on the computer screen. For details about the available area of the display, see the common APIs in [Screen Specification Information](#section05491630111312). |
- APIs for obtaining the crease area
  | API | Description |
  | --- | --- |
  | [display.getCurrentFoldCreaseRegion()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetcurrentfoldcreaseregion10) | Obtains the crease area of the foldable device in the current display mode. That is, the [FoldCreaseRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldcreaseregion10) object will be returned. For details about the returned data, see the **FoldCreaseRegion** row in the table in [Device Folding Capabilities](#section627813399360). |

#### Innovation and Experience Improvement

#### Semi-Folded State Adaptation

In this state, the device can rest steadily on a desktop, enabling a hands-free experience. It is commonly used in scenarios that do not require frequent interaction, such as video calls, video playback, photography, and music listening. The upper and lower screens need to be properly arranged in such a way that the displayed content avoids the crease in the semi-folded state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/DkjHNBs-RiyXgWNp0Wz9Ww/en-us_image_0000002824004083.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C01FC548E7B104854B17A2423242C17551897809FC266F65B2912D9164D36EDC)

#### Open/Close Adaptation

Opening-closing continuity means that an app maintains the continuity of page content, job progress, and running status when switching between screen forms and window states. Users can quickly resume their previous operations, ensuring a smooth transition. For example, when a foldable PC switches between the half-folded and unfolded states, the app page content remains unchanged and the status is seamlessly continued, ensuring that user experience is not affected. For details about the implementation, see [Opening-Closing Continuity](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section16541144511135).

#### Focus Navigation

Foldable PCs can open a full-size keyboard and connect to magnetic keyboard. Your app must support focus navigation through the keyboard and configure visual effects for focus to clearly indicate the current focus position, ensuring a smooth interaction experience. For details about the development solution, see [Focus Events](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction#section168661941154220).

#### Audio Focus Adaptation

Foreground and background apps on foldable PCs need to handle audio focus in the following four aspects: [Process of Preempting Audio Focus](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management#section1747213761316), [Correctly Configuring the Audio Stream Type](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management#section2888185819153), [Customizing the Focus Strategy](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management#section048671914296), and [Correctly Handling Focus Interrupt Events](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management#section1664171514332).

The management mechanism on foldable PCs is similar to that on other devices, with the main difference being the default system strategies. You can refer to [Customizing the Focus Strategy](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management#section048671914296) to learn the differences between PCs and other devices.

#### Common Device Adaptation Issues

#### Device Type Differentiation

**How to distinguish between MateBook Pro and MateBook Fold?**

- Page layout issues: The page layout is determined by the window form, window width and height, and aspect ratio, regardless of the product model or device type. For example, the layout of MateBook Fold in the horizontal unfolded state must be the same as that of MateBook Pro. Other states of the MateBook Fold correspond to the lg horizontal breakpoints. The layout must be the same as that of the tablet. Therefore, layout adaptation only needs to determine breakpoints and implement responsive layout. For details, see the usage of breakpoints.
- Non-page layout or function issues: The deviceType of both MateBook Pro and MateBook Fold is 2-in-1 device. Therefore, you need to use display.isFoldable() to determine whether the device is foldable. For MateBook Fold, true is returned; for MateBook Pro, false is returned.

#### Page Exception

**What should I do when fold status changes cause screen exceptions?**

Problem description: When the fold status of a foldable PC changes, the app page layout becomes abnormal.

Possible cause: When the fold status of the device changes, the window size changes accordingly. If the app does not adapt its page layout to different window sizes, layout exceptions may occur.

Solution: The recommended approaches for adapting page layouts to different window sizes on foldable PCs are as follows:

1. Use the adaptive layout or percentage-based size to implement the page layout. When the window size changes, the layout can automatically adjust its width and height accordingly.
2. Based on the service scenario, use constraintSize to set the minimum width and height of the component to prevent content from being truncated.
3. Set the minimum width and height of the freeform windows to prevent UI exceptions caused by small window sizes.

#### Window Adaptation

**How can I move a window across screens?**

Problem description: In the half-folded state (full-size keyboard closed), the upper and lower screens of a foldable PC can be operated independently. How can I move an app from the lower screen to the upper one?

Solution: Use the [moveWindowToGlobal()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#movewindowtoglobal15) API to move the window from the lower screen to the upper one.

**What should I do if the app cannot detect the available area change in a timely manner when the window changes?**

Problem description: The app cannot detect the available area change in a timely manner or there is a delay in detecting the change. As a result, the app directly calls **moveTo()** or **resize()** to adjust the window size or position, causing abnormal window size or position.

Solution: Use any of the following methods to solve the problem:

- Use display.getDisplayByIdSync() to obtain the display object of the corresponding available area based on displayId.
- Use display.getAvailableArea() to obtain the available area of the current device screen.
- Register the on('availableAreaChange') listener to listen for changes in the available area of the device screen in real time.

#### Camera Development

**What should I do if the camera preview screen is rotated incorrectly?**

Problem description: After the screen of a foldable PC rotates, the camera preview may be displayed incorrectly.

Possible causes: After the screen of the foldable PC rotates, the camera preview stream is not adapted to the updated preview rotation angle. As a result, the preview image is not updated.

Solution: On foldable PCs, the screen state varies across different device statuses. Therefore, the original image output from the camera preview needs to be rotated by the corresponding angle to ensure the correct image orientation. (Preview rotation angle = Camera lens installation angle + screen display compensation angle (consistent with the screen rotation angle); to obtain the camera lens installation angle, see [getSupportedCameras()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedcameras).)

- The camera preview rotation angle is related to the screen display rotation angle (Display.rotation). Follow the steps below to adapt the camera preview rotation:
  1. Call session.commitConfig() to complete stream configuration.
  2. Obtain the Display object by calling display.getDefaultDisplaySync() and read the rotation attribute to obtain the screen rotation angle of the display device.
  3. Calculate the preview rotation angle based on the sum of the camera lens installation angle and screen rotation angle. To view required values, see Camera Hardware Information.
  4. Call the setPreviewRotation() API to set the preview rotation angle of images.
  For details, see [Adjusting Camera Rotation Angles – Preview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-angle-adaptation#preview).
- If a third-party app performs secondary processing on the preview stream and therefore cannot directly use the existing system capabilities, the camera installation angle needs to be included in the preview rotation angle. The issue can be resolved using either of the following approaches:
  - If the app does not require non-mirrored imaging, it is recommended that after secondary processing of the preview stream, the app directly applies the system's existing angle calculation method and compensates for the camera installation angle for adaptation.
  - If the app requires non-mirroring imaging, it is recommended that the app implement its own angle calculation logic for adaptation after secondary processing on the preview stream. (In non-mirrored imaging scenarios, self-adaptation significantly outperforms the method of compensating for the camera installation angle.)
