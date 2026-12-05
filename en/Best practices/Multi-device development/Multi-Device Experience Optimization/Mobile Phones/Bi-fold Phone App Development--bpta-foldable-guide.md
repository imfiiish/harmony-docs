---
title: "Bi-fold Phone App Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-foldable-guide
fileName: bpta-foldable-guide
lang: en
section: "Best practices > Multi-device development > Multi-Device Experience Optimization > Mobile Phones"
updated: "2026-11-23 13:51:47"
---
# Bi-fold Phone App Development

Compared with a bar phone, a bi-fold phone has the following features:

- Its screen size is variable, and it has user interfaces of different sizes and forms.
- It has special folding status and interaction events. There are three states: folded, unfolded, and semi-folded.
  - Unfolded: The screen is a perfectly flat surface. This state delivers a larger screen size and allows you to view more content in apps.
  - Folded: The screen is folded. This state delivers a smaller screen size.
  - Semi-folded: A phone in this state is not completely folded or unfolded, and can be placed stably.
- The available camera and its position vary depending on the folding status.

Currently, the main product with a bi-fold design is the Mate X series, as shown in the following figure.

| Product Name | Effect |
| --- | --- |
| Mate X series | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/-a-OsY3AS-isQ4tCvNX-YA/en-us_image_0000002795405718.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A0D7228EB718531ACDEB138DF88E209C3398B366AA07B1F4E23D202A5AEF2A9) |

This topic provides the development guidelines for improving user experience of bi-fold phone apps. For details about the basic common capabilities of multi-device development, see [One-Time Development for Multi-Device Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

#### Product Hardware Description

This section uses the Mate X5 as an example to describe the screen orientation, screen size, and camera hardware parameters of bi-fold phones.

#### Screen Specification Information

**Screen specifications in folded state**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen Rotation Angle | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Diagram of the Phone in Folded State | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/cEmFfE_hT9mGQP9rlPZy-g/en-us_image_0000002824005695.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C06B7D4AAEDBD3ADA47691EE2EF80DCBD206D1D6CEF219828DF3605D83D86270) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/YEEgOxDiQkKMdBnVFFhPIg/en-us_image_0000002795405720.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4EBAF8946E4038C0C9366EB3096EAF943FB2C6FE3CD0DEE47FA883CC1F87E7F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/muBaFKyeR_S5IOuffpp0uQ/en-us_image_0000002795565662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE383E756789F6D280F607EA15FDD06EC1DDDE8304013DE905C6A8D6A53D8C7C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/hIiQbNluSeCbweGv8Xc1Ww/en-us_image_0000002795405712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD11E34D5A5EA5A12EEE74FD455FBBD528DD9E6263DED92F72FCDC543BE00603) |
| [Screen Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10) | Portrait (**PORTRAIT**) | Landscape (**LANDSCAPE**) | Inverted portrait (**PORTRAIT_INVERTED**) | Inverted landscape (**LANDSCAPE_INVERTED**) |
| Display ID | 0 | 0 | 0 | 0 |
| Resolution (vp, Rounded Down) | 345 × 801 | 801 × 345 | 345 × 801 | 801 × 345 |
| Resolution (px) (Width × Height) | 1080 × 2504 | 2504 × 1080 | 1080 × 2504 | 2504 × 1080 |
| Horizontal and Vertical Breakpoints | sm for horizontal breakpoints and lg for vertical breakpoints | md for horizontal breakpoints and sm for vertical breakpoints | sm for horizontal breakpoints and lg for vertical breakpoints | md for horizontal breakpoints and sm for vertical breakpoints |

**Screen specifications in unfolded state**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen Rotation Angle | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Diagram of the Phone in Unfolded State | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/zHyBih__S_y1bzxFaNhCqQ/en-us_image_0000002824005703.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=594D2D06BE61C3BDCB1F83D8596C79E65E522EC851D8572D588D0837A4E4EE92) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/dOlgfpYVRySEwRflNTSUWA/en-us_image_0000002823965701.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=37E2B537E5706F6C0DA24AEB6A293EC7F7B0CA92A8AD16D48E0426414EE695C1) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/z9b6v_XtQNCWthU_uLxFZA/en-us_image_0000002795565656.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=582AF2C2E1746F163C49D93160A13F3124E01E506994DE0BB95E2CFE61CEBA9A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/cnslfrLpSc2wUIIxl0Hdgg/en-us_image_0000002823965715.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF59E93B9CF1CC0C0BE52AC08F11FE08F92CE17DEE2AB87A1A4306D29B78C65B) |
| [Screen Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10) | Portrait (**PORTRAIT**) | Landscape (**LANDSCAPE**) | Inverted portrait (**PORTRAIT_INVERTED**) | Inverted landscape (**LANDSCAPE_INVERTED**) |
| Display ID | 0 | 0 | 0 | 0 |
| Resolution (vp, Rounded Down) | 711 × 798 | 798 × 711 | 711 × 798 | 798 × 711 |
| Resolution (px) (Width × Height) | 2224 × 2496 | 2496 × 2224 | 2224 × 2496 | 2496 × 2224 |
| Horizontal and Vertical Breakpoints | md for horizontal breakpoints and md for vertical breakpoints | md for horizontal breakpoints and md for vertical breakpoints | md for horizontal breakpoints and md for vertical breakpoints | md for horizontal breakpoints and md for vertical breakpoints |

- Mate X5 is used as an example to describe the screen properties of the bi-fold phone. For other bi-fold phones, you can obtain the device screen resolution (px) by calling the getDefaultDisplaySync() method of display and convert the resolution to the vp value by calling the px2vp() method.
- The hardware parameters of the semi-folded state at different rotation angles are the same as those of the unfolded state. For details about how to adapt to the semi-folded state, see Semi-Folded State of Foldable Screens.
- For details about the device screen and window orientation, see Window Orientation.

#### Camera Hardware Information

The bi-fold phone has a default [camera lens installation angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#camera-lens-installation-angle). When using the camera, you need to consider the lens angle and device rotation angle. For details, see [Preview Rotation Angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#preview-rotation-angle). The following table lists the angles of the front and rear cameras of the bi-fold phone and the rotation angles of the preview stream to be set. The camera parameters in the folded state are the same as those in the unfolded state.

**Camera hardware information in the folded state**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen Rotation Angle | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Diagram of the Phone in Folded State | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/opqRPSmhRWiqqI1Koa4qwQ/en-us_image_0000002823965703.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=17CC500A3796BFED0C8A483EE02C262A8FCA6F7316E741A459275128D69CB75E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/_lQdNS8KTuqZaMw31vmp5g/en-us_image_0000002795405722.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FB1EB639F1BC79C4395BA5E979F5F467960BC2A204961134137F15030C48719) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/FqtBX0o0TuC6DcHOk1pL-w/en-us_image_0000002824005689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D844F837AB707D85AA7D38BB174B1CBC41D186A5F152B615B9E234902D7647B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/2AQ_VbLKRN-5zF7DXjZamw/en-us_image_0000002823965705.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=398A4867D7D880551AA8474CDE5237BC94BCD93866EFC3596624D7EA5C0EA29F) |
| Rear Camera Lens Angle | 90° | 90° | 90° | 90° |
| Rotation Angle of the Preview Stream of the Rear Camera | 90° | 180° | 270° | 0° |
| Front Camera Lens Angle | 270° | 270° | 270° | 270° |
| Rotation Angle of the Preview Stream from the Front Camera | 270° | 0° | 90° | 180° |

**Camera hardware information in the unfolded state**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen Rotation Angle | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Diagram of the Phone in Unfolded State | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/7J0BFHsDQ_qsR1Lezj-k7g/en-us_image_0000002823965713.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=616C06B84D4453477656DA1F30C7FAEAE03256446331DC1C2A9F9136E7557F5C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/vHUm6g0tSDiNFbvVf1Oy8Q/en-us_image_0000002824005699.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=13140BB7EA47CB58D6D723915AF74E12B611D965054A8062BBAD3AA29AF2A79C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/IhIe2vgDSAKDScpoHnRFRA/en-us_image_0000002824005697.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD9D764E343ED83DA515BFFA2FDF3805B05B27E8122B37071A969DFA43738092) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/ORXDwnUbR6W8DGa_Granfw/en-us_image_0000002795565660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=436A8D04724950B4E105324A689442BECAAD3C67F66210B2AA47DDD97DABAFA4) |
| Rear Camera Lens Angle | 90° | 90° | 90° | 90° |
| Rotation Angle of the Preview Stream of the Rear Camera | 90° | 180° | 270° | 0° |
| Front Camera Lens Angle | 270° | 270° | 270° | 270° |
| Rotation Angle of the Preview Stream from the Front Camera | 270° | 0° | 90° | 180° |

- The installation angle of the rear camera is 90°, and that of the front camera is 270°, regardless of the folding state. You can obtain the camera installation angle specified by cameraOrientation through the CameraDevice API.
- For more information about camera hardware differences and development details, see the Cross-Device Camera Interface Adaptation.

#### Device Folding Capabilities

Bi-fold phones have a unique folding feature and display different features in different fold states.

The [display.isFoldable()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayisfoldable10) API can be used to determine whether the device supports folding. If so, **true** is returned. Otherwise, **false** is returned. The [display.getFoldStatus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10) API can be used to obtain the current folding state of a device. For details about the returned result, see [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldstatus10). The following table uses the Mate X5 as an example to describe the folded state and attributes of a bi-fold phone.

|  | Folded | Semi-Folded | Unfolded |
| --- | --- | --- | --- |
| **Effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/pF8IS97hQYOAjLrbQ1efpA/en-us_image_0000002795565670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1CAED508C2D6C96A3C72AE3929F52D2B0A5380E2D54CD3314632EA7D4429DB6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/pybCi0MVQCmBzp1hKa71QQ/en-us_image_0000002824005691.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B249FD433C0D9519D3F25A9920E1A8FD0ED11C97945D3AF218617890C67B59B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/NIdjOKWeS22EMq4ybNPeww/en-us_image_0000002795405714.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=804E4A8A87770947072CCB72D5115D763C89740538E41CFE35EF5B80210A1CA5) |
| **isFoldable** | true |  |  |
| **FoldStatus** | FOLD_STATUS_FOLDED | FOLD_STATUS_HALF_FOLDED | FOLD_STATUS_EXPANDED |

#### Small-Screen Foldable Hardware Description

**Overview**

Compared with a bar phone, a small-screen foldable phone has the following features:

- It has special folding status and interaction events. There are three states: folded, unfolded, and semi-folded.
  - Unfolded: The screen is a perfectly flat surface. It is like a bar phone.
  - Folded: The screen is folded. After folding, the screen size is reduced while maintaining limited interaction capabilities.
  - Semi-folded: A phone in this state is not completely folded or unfolded, and can be placed stably.

Currently, there are two types of small-screen foldable phones: the Pocket series and the Nova Flip series, as shown in the following figure.

| Product Name | Effect |
| --- | --- |
| Pocket series | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/W9PbnofvQYqnt533_AnncA/en-us_image_0000002795405724.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=71F0EDD6954B51D3DCE62B7B19C1B2CDEF174D45B6868DCADA1A91AD9E9D8A2D) |
| Nova Flip series | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/nZIFtBNRQEq-PLMzasDlGQ/en-us_image_0000002824005701.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=58A923EFA455CDD1D851F03487406661413A51E8D0C69A557AD19C9C1E60FC77) |

**Device folding capabilities**

The [display.isFoldable()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayisfoldable10) API can be used to determine whether the device supports folding. If so, **true** is returned. Otherwise, **false** is returned. The [display.getFoldStatus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10) API can be used to obtain the current folding state of a device. For details about the returned result, see [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldstatus10). The following table uses the Pocket as an example to describe the folded state and attributes of a small-screen foldable phone.

|  | Folded | Semi-Folded | Unfolded |
| --- | --- | --- | --- |
| **Effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/EAzmAVmXQGKyIwYb21NSmg/en-us_image_0000002823965709.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E21AA588BCECB54EB010CCD03334EE8F78810B2919F5F248E3D219C3DF312F35) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/MPEGqiH_QCOGSu1NINVmWQ/en-us_image_0000002795565668.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC61A3DBABD35D822B4F016E13E83D184E83A2C9AE545707EBC431149D4935D4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/aOGylUVFQ1KcTY8usWBB0w/en-us_image_0000002795405716.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E17E5265C0DCB7BEE5602834EEE7305280B617F3E65E68B0321B65C068B8E54) |
| **isFoldable** | false |  |  |
| **FoldStatus** | FOLD_STATUS_FOLDED | FOLD_STATUS_HALF_FOLDED | FOLD_STATUS_EXPANDED |

The cover screen of a small-screen foldable device is small. The development of the cover screen is the same as that of the ArtTS widget. For details, see [ArkTS Widget Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui). Note that the **supportShapes** field in the **form_config.json** configuration file must be set to **circle**. For details about the card design standards, see [Service Widget](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-service-widget-0000002087671904).

#### Innovation and Experience Improvement

#### Finger-Following Interaction

The unfolded state of a bi-fold phone provides a wider display view, carries more information, and offers a larger interactive area for users. To further improve user experience of a bi-fold phone, it is recommended that the system adapt to the new interaction capabilities. By integrating new features such as smart reachability, popover dialog, and finger-following sheet, users can perform operations more quickly and efficiently.

1. Smart reachability: The system provides the capability to detect the user's current holding hand information. Apps can use the detected hand information to adaptively adjust the display position of core interaction components, effectively improving the convenience of one-handed operation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/q0rBFAIGSXWWInPhCvONFg/en-us_image_0000002824005693.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=965FB399C3F6F4852EF54F016A874E77C18364BC8715AEB1B8BA9718790A0782)
  Subscribe to the [motion.on('holdingHandChanged')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-awareness-motion#motiononholdinghandchanged-20) event to obtain the hand holding information and change the display position of the component.
2. Popover dialog: To minimize lengthy user operation paths, position a popover dialog closer to the hand for quicker user interaction on phones in folded or unfolded state.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/fT2YRjEMTdyuwUfGJlboyA/en-us_image_0000002823965707.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DBFAA26EC5751888BB99CEBE69323DF36AD2D4BFF7AC0C4E38BBB7FD1FA8012)
  When building the UI layout, you can use a conditional expression to determine the display behavior. If the horizontal breakpoint is sm, use a regular centered dialog box. Otherwise, use a popover dialog [PopoverDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#popoverdialog14) to improve the operation efficiency on large-screen devices.
3. Finger-following sheet: In the folded state, the sheet window usually pops up from the bottom of the screen. In the unfolded state, you can choose a finger-following sheet window or a centered sheet window based on service requirements.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/uegybt07Rl-1A4yv3z6HXw/en-us_image_0000002823965711.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=32DBEB692A9C134EABB22D8ADC4B761EF9F729B2557D4DCC9FDCB798D6F2C5DC)
  When using [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) to bind the sheet transition, set the sheet attribute **preferType** to [SheetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheettype11)**.POPUP**. After this attribute is set, the bottom dialog is displayed by default for devices whose window width is less than 600 vp, and the popup sheet is automatically displayed for other devices.

#### Semi-Folded State Adaptation

A bi-fold phone in unfolded state can switch to the semi-folded state. In this state, the device can rest steadily on a desktop, enabling a hands-free experience. It is commonly used in scenarios that do not require frequent interaction, such as video calls, video playback, photography, and music listening. The upper and lower screens need to be properly arranged in such a way that the displayed content avoids the crease in the semi-folded state. For details, see [Semi-Folded State of Foldable Screens](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-folded-hover).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/uk4wfuwPRVedazAe8n6tkQ/en-us_image_0000002795405726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=820B3A3CFFFBC3274A14B11B074C54F56207483641AEED460D36503A8825C979)

#### Open/Close Adaptation

Opening-closing continuity means that an app maintains the continuity of page content, job progress, and running status when switching between screen forms and window states. Users can quickly resume their previous operations, ensuring a smooth transition. For example, when a bi-fold device switches between the folded and unfolded states, the app page content remains unchanged and the status is seamlessly continued, ensuring that user experience is not affected. For details about the implementation, see [Opening-Closing Continuity](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section16541144511135).

#### Floating Components

On a bi-fold phone, the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute of the [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component can be used to implement the floating navigation bar that adapts to various form switching scenarios, maximizing the visible screen area. The [SystemMaterialParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#systemmaterialparams) parameter can be used to set the effect of transparent frosted-glass texture, improving the UI transparency and adapting to immersive browsing experience. With [HdsTabsMiniBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#hdstabsminibar), developers can extend the mini tab bar to offer multiple quick-access entry points and support split-screen operations in the unfolded state. This maintains consistent interaction patterns across folded and unfolded states, reduces user adaptation costs when switching between states, and improves overall interaction efficiency and user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/BaQvhzEeSfa2NZtXNM7mUw/en-us_image_0000002795565658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E501333DFF707691E487099373DDD6EDCC621A06B2E372F9648D2E5B34E6CEEC)

#### Adaptive Immersion

Bi-fold phones support switching between folded and unfolded states, and window modes can be transformed into split-screen and floating window modes. To prevent issues such as video stretching, cropping, or incorrect aspect ratios during form transitions, an adaptive immersive full-screen playback solution can be adopted. By simplifying interface elements and reducing visual distractions, users can focus on the video content, fully utilize the expanded viewing area of large screens, and achieve an enhanced viewing experience. For details about the implementation, see [Adapting Videos to Different Screen Sizes](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section1452572513130).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/sqiO4RbURcumExBbtF-GOA/en-us_image_0000002795565664.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A9E1C6873CB76B836EBE1A11218344229807B987890E3A4EE2E2573A8401DFD)

#### Multitask View

The [multitask view](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-intro#multitask-views) feature is designed to help users efficiently handle multiple tasks. With this feature, users can run multiple apps on the same screen concurrently and quickly switch between them, breaking through the physical limitations of the screen and improving operation efficiency. The multitask view capability can fully carry out the space advantages of the bi-fold phone's large screen. A maximum of three windows can run concurrently on the same screen, enabling users to browse information, edit content, and communicate for work at the same time. Multiple tasks can be processed synchronously without conflicting with each other, implementing one-stop collaboration of office, entertainment, and daily operations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/0UfB1PerQTyJasyp-eb1Mg/en-us_image_0000002795565666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D812F2B25D133B57A4E5DAC1FF6F90AECECD3D48BFBD66F0E6AB23571E21988)

#### Common Device Adaptation Issues

#### Truncated/Blank Areas

**Incomplete or abnormal app starting window**

Problem description: When an app is launched on a bi-fold phone in unfolded state, the starting window of the app is not fully displayed on the screen, resulting in blank areas or a truncated page layout.

Solution: You need to [configure an enhanced starting window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/launch-page-config#configuring-an-enhanced-starting-window) for the app. After the configuration, resources such as the background, images, and icons on the starting window can be automatically adapted to the window size to ensure proper display on devices of different states. For details about the tags, see [startWindow](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#startwindow).

**How to implement page layouts in different folding states**

Problem description: The adaptation method of the app page layout in different folding states is unclear or the adaptation is abnormal.

Solution: You are advised to use breakpoints to adapt the page layout. Develop the corresponding page layout based on the UX design specifications corresponding to different breakpoints. You can use [window.on('windowSizeChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#onwindowsizechange7) to listen for breakpoint changes on the page to implement page layout adaptation in different folding states. For details about the development solution, see the [breakpoints](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout#section1532120147301) development case.
