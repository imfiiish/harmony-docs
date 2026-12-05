---
title: "Tablet App Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-pad-guide
fileName: bpta-pad-guide
lang: en
section: "Best practices > Multi-device development > Multi-Device Experience Optimization > Tablets"
updated: "2026-11-23 13:51:52"
---
# Tablet App Development

#### Overview

As common mobile devices, tablets play an important role in daily life and are also indispensable to the all-scenario experience of HarmonyOS 1+8 devices.

Compared with a bar-type phone, a tablet has the following features:

- Tablets feature high-resolution large screens that can display more content, enhancing learning, entertainment, and work experiences.
- Tablets can be held in either portrait or landscape mode.
- Tablets support full-screen, split-screen, freeform window, and floating window modes.
- Tablets can connect to keyboard and mouse via wireless methods (such as Bluetooth).

Currently, the tablet products mainly include the MatePad Edge series, MatePad Pro series, MatePad Mini series, MatePad Air series, MatePad series, and MatePad SE series.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/PZhU-WnIRYKFXCDf8yvkQQ/en-us_image_0000002795405386.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E444FD38AE6F0848D872FD8794EBB7E370582991FE49FDEBC5D17EC3838337B)

This document provides the development guidelines for improving user experience of tablet apps. For general guidance on the fundamental capabilities for developing apps across multiple device types, see [One-Time Development for Multi-Device Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

#### Product Hardware Description

This section describes the screen orientation, screen size, and camera hardware parameters of tablets.

#### Screen Specification Information

The following uses MatePad Pro 13.2-inch as an example to describe the effect, resolution, and horizontal and vertical breakpoints. For details, see the following table.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen Rotation Angle | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| **Final effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/OnYpunDuTwGvstVpoOw1yw/en-us_image_0000002824005357.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6501DC36F50C5CD9B4DCE3BEE9164EA8CDDAE6B23AE873EF2C7C44F6D0416133) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/evupKS6_Qqek2rVsDWztuA/en-us_image_0000002824005377.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7C881A95E337442D5C6E2265259432E4FAA677DBB4F732E854B449428EE701A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/X2kpNPF1SuizVPXdEpG-AA/en-us_image_0000002795405398.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=76E6A3B2D9FD8F369B7EC1425A69E8FF5FB9CBA1B7961CBD1B57DE55236EBE2E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/cuqyPpqNRBaNwtDF1Un8MA/en-us_image_0000002824005365.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=01B56D1EA69DE28DC4CBAAA42DAA6B383AAFC18E0DCBA26ABDBBDDBAF22DBBF0) |
| **[Screen Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10)** | Landscape (**LANDSCAPE**) | Portrait (**PORTRAIT**) | Inverted landscape (**LANDSCAPE_INVERTED**) | Inverted portrait (**PORTRAIT_INVERTED**) |
| Display ID | 0 | 0 | 0 | 0 |

MatePad Pro 13.2-inch 2025, MatePad Pro 12.2-inch 2025, MatePad Air 12-inch 2025, and MatePad 11.5 S 2025 comply with the screen rotation angle and screen orientation in the preceding table. MatePad Mini is different from the four tablets. For details, see the following table.

The following uses MatePad Mini as an example to describe the effect, resolution, and horizontal and vertical breakpoints. For details, see the following table.

| Screen Rotation Angle | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| --- | --- | --- | --- | --- |
| **Final effect** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/eBNyWKlvTSmw7Rln9_bQSA/en-us_image_0000002823965375.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDC2F7B3DE74D82A3B861B8819FE918BF9BCF72DBFECB7B3DD04DE15BE543359) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/yKQotS6DSpaOspt2wAMSXQ/en-us_image_0000002795405388.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1916B25ADEE62A8DA489B68B544357ABB03DCEE9FA9F1CEE0E8E21E8C8073C49) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/TbwqiHeJTb6EczqH2bGiEg/en-us_image_0000002795565346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=74142CC39FB3BF47BFE22C8828222B1DC027BA30B8AE2CC064FEF8F7FDEB10B8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/JkVWnvH6Q9Svy1_oMwGP8A/en-us_image_0000002795565334.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA7A3461217F97DD2E24F29DA1EFB79731F142C35FB1DAA24E26D01626FB9FD4) |
| **[Screen Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10)** | Portrait (**PORTRAIT**) | Inverted landscape (**LANDSCAPE_INVERTED**) | Inverted portrait (**PORTRAIT_INVERTED**) | Landscape (**LANDSCAPE**) |
| Display ID | 0 | 0 | 0 | 0 |

The following table lists the common resolutions (px), resolutions (vp), and breakpoints of tablets.

| Tablet Model | Resolution (px) | Resolution (vp, Rounded Down) | Horizontal Breakpoints + Vertical Breakpoints |
| --- | --- | --- | --- |
| **MatePad Pro 13.2-inch 2025** | 2880*1920 | 1440*960 | Landscape/inverted landscape: xl/sm; portrait/inverted portrait: lg/lg. |
| **MatePad Pro 12.2-inch 2025** | 2800*1840 | 1317*865 | Landscape/inverted landscape: lg/sm; portrait/inverted portrait: lg/lg. |
| **MatePad Air 12-inch 2025** | 2800*1840 | 1244*817 | Landscape/inverted landscape: lg/sm; portrait/inverted portrait: md/lg. |
| **MatePad 11.5 S 2025** | 2800*1840 | 1120*736 | Landscape/inverted landscape: lg/sm; portrait/inverted portrait: md/lg. |
| **MatePad Mini** | 2560 *1600 | 1077*673 | Landscape/inverted landscape: lg/sm; portrait/inverted portrait: md/lg. |

#### Camera Hardware Information

The tablet camera has a default [camera lens installation angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#camera-lens-installation-angle). When using the camera, you need to consider the lens angle and device rotation angle. For details, see [Preview Rotation Angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#preview-rotation-angle). The following table lists the angles of the front and rear tablet cameras and the rotation angles of the preview stream to be set.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen Rotation Angle | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Diagram | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/99XCPCJYT_e-Z9WtG48oKg/en-us_image_0000002795405384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A0778FE79A5D24E006EDB49D896F3D5DA8A356CDEB7C3E5F47DEFD8922AC45B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/0wkkhKsfT3q1SsNqvBXIyg/en-us_image_0000002823965391.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE26416078367F8B11E316BDCE64640F6F5C7F3BF7A1F584E35CF6766F1455DB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/80BNWlpNQOqW4PFRDnTPQg/en-us_image_0000002795565344.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=019F958D975583CE8316012ECAB4D46CACC4007426B3609B89327FC9DEAFFE82) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/jIeK6mOmRKmfyUz0Si6onw/en-us_image_0000002795565330.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=D337A87E5229F553D86B75AAACC073F0A5B54301E49BA392CAB2A1CD84EB80DF) |
| Rear Camera Lens Angle | 90° | 90° | 90° | 90° |
| Rotation Angle of the Preview Stream of the Rear Camera | 90° | 180° | 270° | 0° |
| Front Camera Lens Angle | 270° | 270° | 270° | 270° |
| Rotation Angle of the Preview Stream of the Front Camera | 270° | 0° | 90° | 180° |

#### Innovation and Experience Improvement

#### Finger-Following Interaction

Compared with a bar-type phone, a tablet has a wider display view, carries more information, and provide a wider operation range. To further improve user experience of the tablet large screen, it is recommended that the system adapt to the new interaction capabilities. By integrating new features such as smart reachability, popup sheet, and follow-up sheet, users can perform operations more quickly and efficiently.

1. Popup sheet: To minimize lengthy user operation paths, position a follow-up pop-up box closer to the hand for quicker user interaction on tablets.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/9jlUpwq9TCix0yL6EZ5dbg/en-us_image_0000002824005359.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCE208A85FF9F6F322962D4093B0E8285130C4C1B6A2F3A19CECA96078DCEB2C)
  Subscribe to the [motion.on('holdingHandChanged')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-awareness-motion#motiononholdinghandchanged-20) event to obtain the hand holding information and change the display position of the component.
2. Follow-up sheet: On a tablet, you can choose display in a follow-up sheet window or a central sheet window, and select a specific display mode based on service requirements.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/IIO4-9PDTD6o8wKKyP6QGw/en-us_image_0000002824005381.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=7991ECB7339D2ABA80A9CD08F4C8C9BF23973A02D63CF0FF0A43B17067A33483)
  When using [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet) to bind the sheet transition, set the sheet attribute **preferType** to [SheetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheettype11).POPUP. After this attribute is set, the bottom pop-up window is displayed by default for devices whose window width is less than 600 vp, and the popup sheet is automatically displayed for other devices.

#### Floating Components

On a tablet, the [barFloatingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#barfloatingstyle) attribute of the [HdsTab](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs) component can be used to implement the floating navigation bar, further expanding the visible area of the screen. The [SystemMaterialParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#systemmaterialparams) parameter can be used to set the effect of transparent matte texture, improving the UI transparency and adapting to immersive browsing experience. The [HdsTabsMiniBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdstabs#hdstabsminibar) component can be used to extend the mini tab bar, providing multi-dimensional quick entries and adapting to partition operations on large screens. This can effectively improve operation efficiency and user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/hfcngrh9R42YzC5nPgNQPQ/en-us_image_0000002823965385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=63BBE469D0DE9C9E297EDC8FDC4D18CFC9278CB5F619AD0DD44D35F41719DED8)

#### Adaptive Immersion

The expansive view of large screens can be used to enahnce the video viewing experience on tablets. To avoid issues such as image stretching, cropping, and abnormal aspect ratio, you are advised to use an adaptive immersive full-screen playback solution. This approach simplifies UI elements, reduces visual distractions, and guides users to focus on the video content, improving the overall viewing experience. For details about the implementation, see [Adapting Videos to Different Screen Sizes](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-screen-diff#section1452572513130).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/xPxGhvqkTjuGUbBPxClfXA/en-us_image_0000002795405400.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=B23768EC390955BF93790868BCBA191EE70BC2E412541FDA402EFD7C8832BD3F)

#### Stylus Adaptation

Tablets mainly use a touchscreen for interactions. Common operations include tap, double-tap, long press, and drag. You can perform functionality adaptation based on these operations. For details, see [Interaction Event](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction).

As a perfect companion to tablets, styluses support seamless connection and low-latency transmission. The styluses are ready to use upon opening the box and can be used for global annotation, quick note-taking, and remote control, providing a smooth and natural writing and interaction experience. The [Pen Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-introduction) capability provided by the system can help developers flexibly integrate APIs such as handwriting suite, Color picker, and Instant Shape, improving the extensibility and creation efficiency of writing interaction.

#### Keyboard and Mouse Adaptation

In addition to touchscreen interactions, tablets also support interactions by connecting a keyboard or a mouse. The adaptation of keyboard and mouse interactions include:

- Mouse hover effect: It is recommended that UI components that support interaction within apps on tablets be adapted to support the mouse hover effect. For details about the development solution, see adaptation of unified interaction events.
- Keyboard shortcuts: Apps must support common shortcuts to improve user operation efficiency. For details about the development solution, see adaptation of unified interaction events.

When an external keyboard is connected to the tablet, the system provides the ESC key event by default. If the app does not listen for the ESC key event, the previous page is displayed. **onKeyEvent** bubbles up by default. In the callback of **onKeyEvent**, return **true** if this event has been processed. This action stops the event from continuing to bubble up and avoids repeated responses from upper layers, thereby preventing the key event from being triggered multiple times.

#### Focus Navigation

When users interact with an app indirectly using keyboards connected to tablets, you are advised to set interactive elements to a focusable state and configure visual effects for focus states to clearly indicate the current focus position and enhance interaction experience. For details about the development solution, see [Focus Event](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction#section168661941154220).

Generally, tablets mainly rely on touchscreens for interaction and can be adapted through [unified interactions](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-interaction#section088812013815). When external keyboards and mouse devices are connected, the mouse floating effect, keyboard shortcuts, and focus navigation can be adapted to improve the operation experience of multiple input modes.

#### Multitask Views

The [multitask views](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-intro#multitask-views) feature is designed to help users efficiently handle multiple tasks. With this feature, users can run multiple apps on the same screen concurrently and quickly switch between them, breaking through the physical limitations of the screen and improving operation efficiency. Compared with a bar-type phone, a tablet has a wider display view and has stronger information display and content bearing capabilities. In landscape mode, the multitask views capability can be used to fully carry out the space advantages of the large screen. A maximum of three windows can run concurrently on the same screen, enabling users to browse information, edit content, and communicate for work at the same time. Multiple tasks can be processed synchronously without conflicting with each other, implementing one-stop collaboration of office, entertainment, and daily operations.

#### Compatibility Mode

This section describes the running rules, adaptation key points, and configuration and optimization methods for split-view display of tablets in compatibility mode.

#### **Compatible Running**

Compatibility running allows developers to port mobile apps for tablet deployment.

When an app is running in landscape mode, it automatically enters the compatibility running mode. This mode can be triggered by rotating the device from portrait to landscape orientation or by cold-starting the app in landscape orientation. The window height can be set in either of the following ways:

1. Set the window's width-to-height ratio to 9:18.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/kKYaO9q8SJWvP3NPB_lS2A/en-us_image_0000002823965371.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=3087BEA5AE64111AA4384B30EEC97F7C28AE42D81E1599E02C3CE9EFADD8DC7E)
2. Set the window's width-to-height ratio to 1:1.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/Umw_G53yQguBOCL3_wbCsA/en-us_image_0000002823965379.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CC4B7B0EFDA73AB0D289C54624E32FFE2A25FD7078A6FEDEB506FD2675B42C4)

#### Project Configuration for Compatibility Running

**Project configuration**

To ensure that a phone-adapted app (non-game app) runs properly on a tablet, remove **tablet** from **module.json5** of the entry module.

```
"deviceTypes": [
  "phone",
  "tablet" // Remove tablet from module.json5 of the entry module.
]
```

**Window Display Logic in Compatibility Mode**

On a tablet, an app must meet either of the following orientation policies to enter the small window:

1. In module.json5, set orientation of the ability to one of the following options: {"portrait", "portrait_inverted", "auto_rotation_portrait", "auto_rotation_portrait_restricted"}. This setting is allowed only in portrait mode.
2. In module.json5, set orientation of the ability to either unspecified or locked. deviceTypes can only be set to phone. This setting is allowed only in portrait mode.

#### App Compatibility Test

To facilitate developers' adaptation to landscape mode on tablets, the system provides a setting option to clear the system compatibility policy.

After an app is installed, choose **Settings** > **Display and brightness** > **Force landscape** and adjust the ratio to the original to exit the compatibility mode for debugging.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/pj5AhPBIThuf61YxR9xEuQ/en-us_image_0000002795405404.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=5364EB78669E412F8F6A2B83792FC45A736808B869B32D6F5702CB7067DAB6EE)

#### Check or Adaptation Items

In principle, apps capable of compatibility running only require small adaption on some differences. For details about the adaptation requirements, see the following description.

- Camera display differences
  It is recommended to strictly follow the specifications to complete camera adaptation and ensure the image orientation and angle are normal, preventing image distortion. For details, see [Camera Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-kit).
- API behavior differences: The APIs related to the display size and screen orientation have different behaviors, as shown in the following table.
  | **Difference** | **Impact** | **Related Scenarios** |
  | --- | --- | --- |
  | Display size | In compatibility mode, the **Display.width**, **Display.height**, and **DPI** obtained using **display.getAllDisplays()**, **display.getDisplayByIdSync()**, and **display.getDefaultDisplaySync()** are not the actual resolution and DPI of the device: | Tablets in landscape mode with portrait display; tablets in free-from multi-window mode: free-form window and window maximization |
  | Orientation request | In compatibility mode, when an app uses **window.setPreferredOrientation()** to request landscape/portrait mode switching, the window switches between landscape full-screen and portrait center modes. However, the actual screen orientation remains unchanged. | Tablets in landscape mode with portrait display; tablets in free-from multi-window mode: free-form window and window maximization |
- PhotoPicker experience differences: Tablets allow the use of the PhotoPicker component to access images and videos. The following table lists the access scope of different Picker components.
  | Picker | Accessible Range |
  | --- | --- |
  | PhotoPicker(PhotoViewPicker) | Allows users to access images and videos in the media library and store images and videos to the media library. |
  | FilePicker(DocumentViewPicker) | Allows users to access files in the public directory and save images, videos, and files to the public directory. |
  To adapt to the experience differences of **PhotoPicker**, you are advised to use the following solutions.
  When an app needs to access in the media library or save files to the media library, it can continue to use
  PhotoPicker
  . If the app needs to access or save files outside the media library, it is recommended that
  FilePicker
  be used.
  - Viewing files: FilePicker can access files in the public directory and images and videos in the media library (gallery).
  - Saving files: If an app saves files using the save mode of FilePicker, files are saved to the user-specified public directory.
  | Scenario | Recommended Method | Implementation Mechanism |
  | --- | --- | --- |
  | The user taps the save button or option when creating a text or document within an app | Use **FilePicker** as well as user-specified save path and file name. | Create a **DocumentViewPicker** instance and call **save()** to start the **FilePicker** to save the file. If the app needs to access the file later, call the file persistence API to persist the authorized file. |
  | The user taps the open file button within the app to view or edit the file. | Use **FilePicker** to select a file to open. | Create a **DocumentViewPicker** instance and call **select()** to open the **FilePicker** for the user to select files. After the user selects a file, the system grants the read and write permissions on the file to the app. |
  | Open a file in the preset 3D directories within an app (**only for tablets and PCs**). | Use pre-authorization of the 3D directories, after the user consents, the app can access files in the corresponding folder. | Call the corresponding system APIs. The **ohos.permission.READ_WRITE_DOWNLOAD_DIRECTORY** permission is required for the download directory and the **ohos.permission.READ_WRITE_DOCUMENTS_DIRECTORY** permission is required for the document directory. |
  | Request the authorization of a single file or folder (**only for tablets and PCs**) when the app obtains a file or folder URI but lacks the access permission. | Use **FilePicker** to select an authorization mode and pass the URI. | Create a **DocumentViewPicker** instance, call **select()**, and pass the **authMode** and **defaultFilePathUri** parameters to start the **FilePicker** for file selection. This authorization is temporary, and the app needs to additionally request the permission to persist files or folders. |
  | Save a file to a specified directory. | Use **FilePicker** to select a file to open. | Create a **DocumentViewPicker** instance, call **select()**, set **DocumentSelectMode** to **FOLDER**, and start the **FilePicker** to select a folder. This authorization is temporary. The app needs to proactively request the permission to persist folders. |

#### Split-View Display in Compatibility Mode

- Entering the split-view display mode
  Choose **Settings** > **Display and brightness** > **Force landscape**, and the split-view option will be available for apps that support the split-view display. If this option is selected, the app will be displayed in split-view in landscape full-screen mode.
  For apps with split-view enabled, content will be displayed in a left-right split layout by page unit when the device is in landscape mode. When only the home page (the first page) exists in the page stack, the system will automatically add a placeholder page on the right side.
  The following figure shows the display effect of the placeholder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/uarK0LHQSfCrXyJ-DhD0NQ/en-us_image_0000002795405394.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=63054CA0CD3A30D75FC7B9A87FF3CC92D2A57EBCD9EFA8A6E54D6BD534E9D541)
  The following figure shows the split-view display effect of the page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/ZqTNWEpEQOmJ4zYbD9ni8A/en-us_image_0000002824005361.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=375A03386E9659590BBE6C7B9D8611E37F85C44F71C2746FB259F8D760421F00)
- Page redirection rules in forced split-view mode
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/KSkPlAUcTpiq0NcLOPI5sg/en-us_image_0000002824005371.png?HW-CC-KV=V1&HW-CC-Date=20261205T130727Z&HW-CC-Expire=31536000000&HW-CC-Sign=51B591F25794A4A052F6EBDB4FFF0F27FC967007D5B9181A16A2E5DBEF5B2BCE)
- Optimization suggestions for apps in split-view mode
  - Apps are recommended to adapt to the parent container size of the page. Avoid fixing the window or screen dimensions.
  - Clarify the transfer logic between split views and distinguish the hierarchical or parallel relationship between the main view and split views.
  - When the Navigation component is used, the scenario where multiple pages coexist needs to be adapted, the corresponding lifecycle processing needs to be optimized, and the service logic needs to adapt to the non-single page display mode.

#### Common Device Adaptation Issues

#### Feature Differences

During tablet app development, adaptation issues may occur due to function differences between tablets. The following table lists the function differences between common tablets.

| Feature/Tablet Model | MatePad Pro 13.2-inch 2025 | MatePad Pro 12.2-inch 2025 | MatePad Air 12-inch 2025 | MatePad 11.5 S 2025 | MatePad Mini |
| --- | --- | --- | --- | --- | --- |
| Network positioning | ✓ | ✓ | ✓ | ✓ | ✓ |
| GPS | ✓ | ✓ | / | / | ✓ |
| Hall effect sensor | ✓ | ✓ | ✓ | ✓ | ✓ |
| Gyroscope | ✓ | ✓ | ✓ | ✓ | ✓ |
| Barometer | / | / | / | / | / |
| NFC | / | / | / | / | / |
| Compass | ✓ | ✓ | / | / | ✓ |
| Status indicator | / | / | / | / | / |
| Ambient light sensor | ✓ | ✓ | ✓ | ✓ | ✓ |
| Proximity sensor | / | / | / | / | ✓ |
| Gravity sensor | ✓ | ✓ | ✓ | ✓ | ✓ |
| Infrared sensor | / | / | / | / | / |
| Temperature sensor | / | / | / | / | / |
| Distance sensor | / | / | / | / | / |
| Fingerprint sensor | ✓ | ✓ | / | / | ✓ |
