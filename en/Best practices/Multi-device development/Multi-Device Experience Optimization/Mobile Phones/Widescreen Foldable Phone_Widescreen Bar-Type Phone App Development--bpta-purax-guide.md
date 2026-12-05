---
title: "Widescreen Foldable Phone/Widescreen Bar-Type Phone App Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-purax-guide
fileName: bpta-purax-guide
lang: en
section: "Best practices > Multi-device development > Multi-Device Experience Optimization > Mobile Phones"
updated: "2026-11-23 13:52:05"
---
# Widescreen Foldable Phone/Widescreen Bar-Type Phone App Development

#### Overview

Currently, there are two types of widescreen foldable phones: Pura X and Pura X Max. There is one type of widescreen bar-type phone: Pura X View.

Widescreen foldable phones have the following features:

1. Its screen size is variable, and it has user interfaces of different sizes and forms. Responsive page layouts need to be adapted for different app window sizes.
  - When folded, Pura X has a small square cover screen. The cover screen of Pura X Max is wider and shorter than that of a bar-type phone.
  - When unfolded, the Pura X main screen is similar to that of a bar-type phone, but wider and shorter. The Pura X Max main screen is similar to that of a tablet, providing a larger display area for content.
2. It has special folding status and interaction events. There are three states: folded, unfolded, and semi-folded. A consistent app experience needs to be ensured across different device states (such as seamless continuity between folded and unfolded states).
  - Unfolded: The screen is a perfectly flat surface. This state delivers a larger screen size and allows you to view more content in apps.
  - Folded: The screen is folded. This state delivers a smaller screen size.
  - Semi-folded: A phone in this state is not completely folded or unfolded, and can be placed stably.
3. The device is equipped with cameras in both folded and unfolded states. Pura X has only the front camera when folded and both the front and rear cameras when unfolded. Pura X Max has both the front and rear cameras in both states. The available cameras and their positions vary depending on the folding status. When developing camera functions, consider camera switching and preview stream resetting.

Widescreen bar-type phones have the following features:

1. The native portrait mode uses a widescreen. Compared with traditional bar-type phones, the widescreen provides a wider horizontal view and can display more information, offering a significantly better experience in scenarios such as audio and video playback, reading, and office work.
2. The rounded corners of the phone are enlarged, and the top avoidance area becomes larger. Visually, the status bar/page is moved downwards. Apps need to focus on the window immersion adaptation logic and perform differentiated adaptation to address the UI blocking issues caused by the rounded corners on the four sides.

| Product Name | Effect |
| --- | --- |
| **Pura X** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/cn0tG2_oT6ixrWYLL59ErA/en-us_image_0000002795404092.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=629A2B0C598354D2C5DD27B524DF1821EE9952B8DDA53B830D58B35D7B82718A) |
| **Pura X Max** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/271sDKa7TSqFi643zY-N4w/en-us_image_0000002795564026.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6844EE8E1C390CCFF99123141890B5FD0B54B84C1D869AA1C37B4D22BF45310D) |
| **Pura X View** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/L-GmjVRhTXaE8j8PiXv7Yg/en-us_image_0000002795564030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7432B06239726030A902D490505382F0847F061F1DFB84B289B3DDECA631713B) |

- This topic provides the development guidelines for improving user experience of widescreen foldable phone/widescreen bar-type phone apps. For general guidance on the fundamental capabilities for developing apps across multiple device types, see One-Time Development for Multi-Device Deployment.
- For details about the recommended layout for widescreen phones, see the widescreen description.

#### Product Hardware Description

#### Screen Specification Information

This section describes the screen specifications of the widescreen foldable phone/widescreen bar-type phone. The following uses the common screen forms of Pura X, Pura X Max, and Pura X View as examples:

| Product Name | Device State | Aspect Ratio (Height/Width) | Screen Specifications (Width × Height) | Effect |
| --- | --- | --- | --- | --- |
| **Pura X** | Folded (landscape) | 1:1 | Resolution (vp, rounded down): 326 × 326 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/Ifgk4O1xRUmvBc4cAir1jg/en-us_image_0000002823964079.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=771C29FCE1C5E70DD11B5F215117EFDE09FD0CA3340F0D53C375368A68EFE0B9) |
| Resolution (px): 980 × 980 |  |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): sm × md |  |  |  |  |
| Unfolded (portrait) | 16:10 | Resolution (vp, rounded down): 440 × 707 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/hmRACmxsRr-WVezgZrgL2w/en-us_image_0000002823964083.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=A118E801FE6C39B58C2AADBFD673ED25CED5F507D0872775649AD8A3F619FE20) |  |
| Resolution (px): 1320 × 2120 |  |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): sm × lg |  |  |  |  |
| **Pura X Max** | Folded (portrait) | 14:10 | Resolution (vp, rounded down): 459 × 672 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/MNVbKoGiSe-FZ610eIcU8A/en-us_image_0000002823964069.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=58BB9C6086A778C046D534C2606DAECF47E965C391AC94F371006F34333500AC) |
| Resolution (px): 1264 × 1848 |  |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): sm × lg |  |  |  |  |
| Unfolded (landscape) | 10:14 | Resolution (vp, rounded down): 939 × 664 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/YOt5e8q8QkOwFXYTqo69hQ/en-us_image_0000002795564038.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=99CCCDF8C775C58E73C2A15811FD2FBE4C219FA874EF0CCBCB32DB713C61B04D) |  |
| Resolution (px): 2584 × 1828 |  |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): lg × sm |  |  |  |  |
| **Pura X View** | / | 16:9.5 | Resolution (vp, rounded down): 440 × 744 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/zoQGl0GrQASWRYcQ46CV3A/en-us_image_0000002795564032.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=60AF21C4FE82D1294D2832690C73085885EC1BDEC6D045FF864D69A8C209FC83) |
| Resolution (px): 1320 × 2232 |  |  |  |  |
| Horizontal and vertical breakpoints (horizontal × vertical): sm × lg |  |  |  |  |

#### Camera Hardware Information

This section describes the camera hardware information of widescreen foldable phones. The cameras of the Pura X and Pura X Max are used as examples. The Pura X is equipped with one front camera in folded mode and one front camera and one rear camera in unfolded mode. Pura X Max is equipped with one front camera and one rear camera in both folded and unfolded modes.

| Product Name | Device State | Camera Hardware Information | Effect |  |
| --- | --- | --- | --- | --- |
| **Pura X** | Folded (landscape) | Front camera lens installation angle | 270° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/3PO6Cr_ATqmKEQrLoU8BQQ/en-us_image_0000002824004059.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F18EC0C59EAED9522C1213C9D9069AACC8CC1D9CE6A659D7F6B3A88C96CA459C) |
| Rotation angle of the preview stream from the front camera | 180° |  |  |  |
| Unfolded (portrait) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/9Ut9xSeeQniUkhoK57beKA/en-us_image_0000002824004073.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=700B17AF783F66787659C9C0BE2133ECC8C02659378FA95171165E7666A243BF) |  |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| **Pura X Max** | Folded (portrait) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/Ul5jXYSxQ-Gflzp6fPxnSA/en-us_image_0000002795564040.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=66F53F45033328C335387E5AAB310B525BCE386931BF56CA35CC514594D9845B) |
| Rotation angle of the preview stream from the rear camera | 90° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 270° |  |  |  |
| Unfolded (landscape) | Rear camera lens installation angle | 90° | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/ThMMnlAWRLGSgPBKva7Buw/en-us_image_0000002795404086.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA9E57178E95923D698B10005EAD83F9262FA0755E4132B0DAA589D6EF64E163) |  |
| Rotation angle of the preview stream from the rear camera | 0° |  |  |  |
| Front camera lens installation angle | 270° |  |  |  |
| Rotation angle of the preview stream from the front camera | 180° |  |  |  |

- Rotation angle of the camera preview stream = (Lens installation angle + Screen rotation angle) % 360. After the device status changes (for example, the device rotates in landscape or portrait mode), the camera preview stream needs to be reset. For details about camera hardware differences and development, see Cross-Device Camera Interface Adaptation.
- The camera hardware information of the widescreen bar-type phone is the same as that of the common bar-type phone/Pura X Max in folded state.

#### Device Folding Capabilities

Widescreen foldable phones have a unique folding feature and display different features in different fold states.

The [display.isFoldable()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displayisfoldable10) API can be used to determine whether the device supports folding. If so, **true** is returned. Otherwise, **false** is returned. The [display.getFoldStatus()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#displaygetfoldstatus10) API can be used to obtain the current folding state of a device. For details about the returned result, see [FoldStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#foldstatus10). The following table uses the Pura X Max as an example to describe the folded state and attributes of a widescreen foldable phone.

|  | Folded | Semi-Folded | Unfolded |
| --- | --- | --- | --- |
| **Effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/9BA-YLSaTsCdO6S7-mkIVw/en-us_image_0000002795404088.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=526251BEBF16957F5D41E4C5A9E971D4A46EA0A2E236D5272899AC76B5574773) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/8k49yUKcST6Nid5f5KGzdw/en-us_image_0000002795404090.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C631727569C803F713228646CA4EB667D5B335C4422BA2545959C267AAD99AD) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/1DLGdrOlTV-toB_b1JIxsQ/en-us_image_0000002795404080.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CD05197210C5BD8F78BA2964BF7849787AC5FB810B2B0D56E20E4C12CA8D14E) |
| **isFoldable** | true |  |  |
| **FoldStatus** | FOLD_STATUS_FOLDED | FOLD_STATUS_HALF_FOLDED | FOLD_STATUS_EXPANDED |

#### Innovation and Experience Improvement

#### Sliding to Hide

Take the Pura X Max as an example. The height of its cover screen is smaller than that of a bar-type phone. When a user swipes to browse content, the bottom navigation bar and top title bar are automatically hidden to maximize the visible area and increase the display area of effective information.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/87fvKhorSRCqaRbtbxiS9A/en-us_image_0000002795404094.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=88A841560F82351BB36792D18AFB23B94B7AA8BF11F35B76FCB9A7558D0D85D8)

Define the height and transparency of the navigation bar and title bar as variables. By listening for scroll events and dynamically adjusting these values based on user interactions, the expected effect can be achieved. For details, see the immersive browsing section in [Layout Design and Implementation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section13926555601) for small square screens.

#### Finger-Following Interaction

Take Pura X Max as an example. In its unfolded landscape mode, the horizontal breakpoint is lg, and the vertical breakpoint is sm, providing a wider display view and stronger information-carrying capability. In terms of layout design and implementation, you are advised to fully utilize the advantages of its horizontal space.

- Content presentation: Use split-screen layouts (such as two-column or three-column layouts) or repeated layouts (such as waterfall layouts or multi-column grids) to clearly present hierarchical relationships and improve information density.
- Text and image layout: For scenarios involving mixed text and image content, the vertical arrangement used in portrait mode can be adjusted to a horizontal layout, resulting in a more visually appealing page and more efficient content presentation.

For details about the layout design and implementation, see the specifications related to [Large Screen in Landscape Mode](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-layout#section6493354468).

To further improve user experience in landscape mode, it is recommended that the system adapt to the new interaction capabilities. By integrating new features such as smart reachability, popover dialog, and finger-following sheet, users can perform operations more quickly and efficiently.

**1. Smart reachability**: The system provides the capability to detect the user's current holding hand information. Apps can use the detected hand information to adaptively adjust the display position of core interaction components, effectively improving the convenience of one-handed operation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/dEtA0bZYQFmTZTdcTsN4YQ/en-us_image_0000002824004067.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BB9403092658A58E094D7BF9D0AE84ABD6043BEAACD7694F69CA51285542C7E)

Subscribe to the [motion.on('holdingHandChanged')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-awareness-motion#motiononholdinghandchanged-20) event to obtain the hand holding information and change the display position of the component.

**2. Popover dialog**: When a device is unfolded, dialogs located in the middle of the screen are difficult for users to reach with their fingers. Adopt a hand-following popup design, allowing the dialog to be displayed near the touch position. This reduces the difficulty of operations and improves interaction efficiency.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/-m8BvAtaS-e8tifwkM-8VA/en-us_image_0000002824004065.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8266DAD7CC3381B110427D5285EB6F946BD5DAEA345F6ABBF8F788BC2F029EB)

When building the UI layout, you can use a conditional expression to determine the display behavior. If the horizontal breakpoint is sm, use a regular centered dialog box. Otherwise, use a popover dialog [PopoverDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog#popoverdialog14) to improve the operation efficiency on large-screen devices.

**3. Finger-following sheet**: For landscape devices, you can flexibly choose between a finger-following sheet and a centered sheet based on your service needs.

When using [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) to bind the sheet transition, set the sheet attribute **preferType** to [SheetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheettype11)**.POPUP** (for details, see [SheetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheettype11)). After this attribute is set, the bottom dialog is displayed by default for devices whose window width is less than 600 vp, and the popup sheet is automatically displayed for other devices.

#### Semi-Folded State Adaptation

Take Pura X Max as an example. A device in this state can rest steadily on a desktop, enabling a hands-free experience. It is commonly used in scenarios that do not require frequent interaction, such as video calls, video playback, photography, and music listening. The upper and lower screens need to be properly arranged in such a way that the displayed content avoids the crease in the semi-folded state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/bwQkRG-jRYmYm1s7eQ2Npw/en-us_image_0000002795404096.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E78D6315B53B726D6DB2830942E0475F841A0C548BB4CDA1FB0A5872A6B1978B)

#### Open/Close Adaptation

Opening-closing continuity means that an app maintains the continuity of page content, job progress, and running status when switching between screen forms and window states. Users can quickly resume their previous operations, ensuring a smooth transition. For example, when a widescreen foldable device switches between the folded and unfolded states, the app page content remains unchanged and the status is seamlessly continued, ensuring that user experience is not affected. For details about the implementation, see [Opening-Closing Continuity](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section16541144511135).

#### Floating Components

Take Pura X Max as an example. The height of the cover screen is smaller than that of a bar-type phone. Therefore, when implementing the UI layout, you need to focus on improving the display efficiency.

The [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute of the [HdsTabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component can be used to implement the floating navigation bar, and the [SystemMaterialParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#systemmaterialparams) parameter can be used to set the effect of transparent frosted-glass texture, effectively expanding the visible area. In addition, to enhance the flexibility and functional extensibility of the UI, the [HdsTabsMiniBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#hdstabsminibar) component can be integrated to add an expandable mini tab bar in the navigation area. This component can provide additional navigation dimensions or shortcut function entries without occupying excessive screen space. It enriches user interaction paths and further improves interface flexibility and engagement.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/VNet7WuiQk-UgW-aj0I2Ng/en-us_image_0000002823964081.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E26E651C24E32FCB7FCC5AB4E12BD568DA0B29CE2904DA3FC3B9D4E1CBFDE6E3)

#### Adaptive Immersion

Take Pura X Max as an example. The height of its cover screen is smaller than that of a bar-type phone. To prevent issues such as abnormal stretching or excessive cropping of the video playback image, the adaptive immersive full-screen playback solution can be used to simplify UI elements and reduce visual interference, allowing users to focus on the video image and effectively improving the viewing experience. For details about the implementation, see [Adapting Videos to Different Screen Sizes](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section1452572513130).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/ne4uVPheQKypLKlfHNWKIw/en-us_image_0000002823964075.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC2E3957A3943B447D28C904C54A72C6E82D3DBCA0FD71C40774F50AC67C6880)

#### Multitask View

The [multitask view](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-intro#multitask-views) feature is designed to help users efficiently handle multiple tasks. With this feature, users can run multiple apps on the same screen concurrently and quickly switch between them, breaking through the physical limitations of the screen and improving operation efficiency. Take Pura X Max as an example. In its unfolded landscape mode, the device provides a larger display view and stronger information display and content bearing capabilities. The multitask view capability can fully carry out the space advantages of the device's large screen. A maximum of three windows can run concurrently on the same screen, enabling users to browse information, edit content, and communicate for work at the same time. Multiple tasks can be processed synchronously without conflicting with each other, implementing one-stop collaboration of office, entertainment, and daily operations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/cbqJsz0JTfurJtugT645Pg/en-us_image_0000002824004063.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D25D60C7149B111B0B1467D620530EC7481E83CEBEF0B5AA22E5F5509109F896)

#### Stylus Adaptation

Widescreen foldable devices use a touchscreen for interactions. Common operations include tap, double-tap, long press, drag, and slide. You can perform functionality adaptation based on these operations. For details, see [Interactions Across Devices](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction).

In addition to touchscreen interactions, some widescreen foldable phones (such as Pura X Max) are equipped with styluses, which support seamless connection and low-latency transmission. The styluses are ready to use upon opening the box and can be used for global annotation, quick note-taking, and remote control, providing a smooth and natural writing and interaction experience. Using the [Pen Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-introduction) capability provided by the system, you can flexibly integrate APIs such as handwriting suite, Color picker, and Instant Shape, improving the extensibility and creation efficiency of writing interaction.

#### Rounded Corner Blocking Adaptation

Take Pura X View as an example. When a game app uses the landscape layout, the rounded corners on the four sides need to be followed to avoid blocking the view or buttons, as shown in the following figure. You are advised to use the display.[getRoundedCorner](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#getroundedcorner23)() method to obtain the rounded corner information of the screen. The app needs to adjust the margin between the view/button control and the screen edge based on the partial blocking of the UI layout to avoid layout truncation caused by the enlarged rounded corners.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/dpxlc3TeRym-gxQyidPxsg/en-us_image_0000002823964071.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1E087A458688BD610EE4C1F3D2C685E9552E5526CB2D3EB36EC111F60541B8D)

#### Common Device Adaptation Issues

#### Truncation/Blank Leaving/Overlapping

**Incomplete or abnormal app starting window**

Problem description: When an app is launched on a widescreen foldable phone in unfolded state or a widescreen bar-type phone, the starting window of the app is not fully displayed on the screen, resulting in blank areas or a truncated page layout.

Solution: You need to [configure an enhanced starting window](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/launch-page-config#configuring-an-enhanced-starting-window) for the app. After the configuration, resources such as the background, images, and icons on the starting window can be automatically adapted to the window size to ensure proper display on devices of different states. For details about the tags, see [startWindow](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#startwindow).

**Truncated/Blank Areas in App Dialogs**

Problem description: The app dialogs are properly displayed on a common bar-type phone, but are truncated or have blank areas on a widescreen foldable phone/widescreen bar-type phone.

Solution: The vertical height of the cover screen on a widescreen foldable phone or of the widescreen bar-type phone is smaller than that on a bar-type phone. You are advised to use the following methods to implement dialogs:

1. Use the adaptive layout to implement the dialog layout. When the size of the container component changes, the width and height can be automatically adjusted.
2. Use constraintSize to restrict the maximum height of the dialog box to 90% of the parent component, preventing the dialog box content from being truncated.

**Truncated/Blank Areas on App Pages**

Problem description: The app pages are properly displayed on a common bar-type phone, but are truncated or have blank areas on a widescreen foldable phone/widescreen bar-type phone.

Solution: The different forms of the widescreen bar-type and widescreen foldable phones correspond to different window sizes. It is recommended that you use a responsive layout to adapt to different window sizes and dynamically adjust the page layout based on the window size. For details, see [Adapting Pages to Different Screen Sizes](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section103508214132).

**App Page Layout Overlapping with the Status Bar**

Problem description: The rounded corners of Pura X View are enlarged, causing the status bar height to increase. If an app avoids the top status bar by hardcoding with a fixed height, the page layout may overlap with the status bar.

Solution: Implement immersive windows using component-level or window-level immersive solutions, and obtain the height of the avoidance area through system APIs. For details, see [Implementing the Immersive Effect](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section180431120426) and [Avoidance Processing](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-immersive#section1014820221441).

#### Abnormal Rotation

**Abnormal display of app startup during device state switching**

Problem description: Take Pura X Max as an example. The page is first displayed in portrait mode and then automatically switched to landscape mode when an app is cold started in folded state and then exits to the background, the device is unfolded, and the app is then hot started.

Possible cause: The app sets the rotation policy of the folded window to **portrait** and that of the unfolded window to **auto_rotation_restricted**. When the app runs in the background in folded state, the page remains in portrait mode. After the device is unfolded, the app retains the original portrait style and then responds to the device state change. The rotation policy is switched to landscape mode.

Solution: Change the **orientation** attribute in the **module.json5** configuration file to **FOLLOW_DESKTOP** according to the rule of [Following the Home Screen Rotation Policies](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-window-direction#section3434202623320).

#### Camera Development

**Camera on the cover screen is not working properly**

Problem description: The following issues may arise during the development of camera pages for the Pura X cover screen:

1. The camera page layout is abnormal.
2. The preview image is stretched or compressed after the device state is switched.
3. A black screen appears during preview.
4. The display angle of a captured photo is abnormal.

Solutions:

1. Adapt multiple camera page layouts based on the horizontal breakpoints for different screen sizes. For details, please refer to Implementing Multiple Page Layouts Through Breakpoints.
2. Adjust the aspect ratio of the XComponent's surface to match that of the camera preview stream after rotation. For details, please refer to Configuring Camera Preview Aspect Ratios Across Multiple Devices.
3. Monitor window size changes caused by device state switching. When a change is detected, reselect an available camera and generate a preview stream. For details, please refer to Selecting Camera Devices.
4. Set a correct rotation angle for photo shooting. For details, please refer to Setting Photo Capture Rotation Angles.
