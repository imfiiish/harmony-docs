---
title: "Vision App Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-matetv-guide
fileName: bpta-matetv-guide
lang: en
section: "Best practices > Multi-device development > Multi-Device Experience Optimization > Visions"
updated: "2026-11-23 13:52:01"
---
# Vision App Development

As a core device in home scenarios, HUAWEI Vision is designed to provide a more intelligent, immersive, and seamless entertainment experience for family users. It is an indispensable part of the all-scenario experience of HarmonyOS 1+8 devices. Key features include:

- An HD large screen with high resolution and refresh rate, offering seamless visual experiences that easily meet the needs of multiple scenarios such as learning, entertainment, and office work.
- Emphasis on operational convenience and flexibility, featuring an Ultra remote and Hover touch that provide a smooth and intuitive human-machine interaction experience, similar to operating a tablet.

Currently, the main product of HUAWEI Vision is MateTV, as shown in the following figure.

| Product Name | Diagram |
| --- | --- |
| MateTV | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/AzcW3Z8fSty6G4pvEzpC8w/en-us_image_0000002795404928.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2239F9EEEC9CBA81E971E185952005450F8BDE7442F2560A879D2686165C16D2) |

This guide focuses on development guidance for improving the user experience of Vision apps. For general guidance on the fundamental capabilities for developing apps across multiple device types, see [One-Time Development for Multi-Device Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-overview).

#### Hardware Description

This section uses MateTV as an example to describe the screen orientation, screen size, and camera hardware parameters of Vision products.

#### Screen Specifications

The MateTV screen does not support rotation. It has a fixed angle of 0° and is oriented in landscape mode. Below are the hardware specifications for the Vision.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen Rotation Angle (rotation) | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Diagram | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/wyOwo7gFSZGHdkoPnfuHxQ/en-us_image_0000002795404926.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8B72B267EBD4079E246D8404D524E7EB88F20EF8BDA0EAD6497DEF2DA824D0B) | Not supported | Not supported | Not supported |
| [Screen Orientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#orientation10) | Landscape (**LANDSCAPE**) | Not supported | Not supported | Not supported |
| Screen ID | 0 | Not supported | Not supported | Not supported |
| Resolution (vp, Rounded down) | 1280*720 | Not supported | Not supported | Not supported |
| Resolution (px) (Width × Height) | 3840*2160 | Not supported | Not supported | Not supported |
| Horizontal and Vertical Breakpoints | lg for horizontal breakpoints and sm for vertical breakpoints | Not supported | Not supported | Not supported |

#### Camera Hardware Information

The camera has a default [camera lens installation angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#camera-lens-installation-angle). When using the camera, you need to consider the lens angle and device rotation angle. For details, see [Preview Rotation Angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term#preview-rotation-angle). The MateTV is equipped with a camera fixed at the top of the screen. The camera lens does not support rotation and has a fixed angle of 0°. The screen also does not rotate and has a fixed angle of 0°. Therefore, the preview stream rotation angle is the sum of the camera lens angle and the screen rotation angle, which results in 0°. The camera lens angle and the required preview stream rotation angle for the MateTV are as follows.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Screen Rotation Angle (rotation) | 0 (0°) | 1 (90°) | 2 (180°) | 3 (270°) |
| Diagram | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/OOki6_LhTHKgRm90-Lrs8Q/en-us_image_0000002795564868.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F73170D8E205A4F9D45CE66DCE029A92FE86CDAD5CB3EDE72D8C776375BC565E) | Not supported | Not supported | Not supported |
| Rear Camera Lens Angle | 0° | Not supported | Not supported | Not supported |
| Preview Stream Rotation Angle of the Rear Camera | 0° | Not supported | Not supported | Not supported |
| Front Camera Lens Angle | Not supported | Not supported | Not supported | Not supported |
| Preview Stream Rotation Angle of the Front Camera | Not supported | Not supported | Not supported | Not supported |

- The MateTV has only one camera at the front of the device, and the CameraPosition parameter is CAMERA_POSITION_BACK. Pay attention to this device difference during application to avoid function exceptions caused by incorrect position judgment.
- You can view the camera installation angle cameraOrientation through the camera device information CameraDevice. For the MateTV, the camera installation angle is 0°.

#### Innovations and User Experience Enhancements

#### Ultra Remote

When the cursor is used for interaction, the Ultra remote is used. Compared to traditional focus-moving remote controls, it provides a more flexible and easy-to-use selection method. The control method is similar to that of a laser pointer, allowing you to precisely point to and select a target without having to switch icons level by level. This results in efficient, convenient, and smooth control.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/1fgnCflJSuS2Iwz7ET32yQ/en-us_image_0000002823964915.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A622C8DC0B9B9C031CA6E262D0EBB628463E5CE5A0E404A4B2C0EBB43481761C)

The following describes the buttons on the Ultra remote.

| Button | Description |
| --- | --- |
| Power button | Powers off or turns off the screen. |
| Home button | Returns to the home screen with a press. Enters the task center with a press and hold. |
| OK button & Touchpad | Clicks the pointed object with a press of the button. For example, users can point to an app icon and press the OK button to open the app. Interacts with the pointed object with slides on the touchpad. For example, users can slide left or right to switch between screens. |
| Arrow button | Focus adjustment is not supported. Swipes up, down, left, and right on the screen. For example, users can press the Up or Down button to switch between pages in the corresponding directions. |
| Menu button | Displays more hidden features of the current interactive object with a press. Enters the Control Panel with a press and hold. |
| Voice button | Wakes Celia for voice interaction with a press and hold. |
| Volume button | Adjusts the volume. |

With the Ultra remote, users can perform operations such as pointing, clicking, swiping, selecting areas, jumping to selections, and dragging. The device provides an interaction experience that is as precise as using a phone touchscreen, breaking the limitations of traditional large-screen remote controls that rely on buttons and focus navigation. This significantly improves operation efficiency and intuitiveness. The following table lists the interaction events supported by the Ultra remote. It is recommended that you use the following normalized gesture events and adapt to multiple input devices such as the Ultra remote, touchscreen, mouse, keyboard, and stylus to achieve multi-device compatibility with a single development effort.

| Event | Method | Description |
| --- | --- | --- |
| Hover | [onHover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover#onhover) | Triggered when the cursor points to a component. |
| Click | [onClick](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick12) | Triggered when the user presses the OK button. |
| Press and hold | [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture#longpressgesture15) | Triggered when the user holds down on the screen for more than 500 ms. At least one finger is required. |
| Drag | [Drag control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop) | Triggered when the user holds down on a component and starts to move it. It is used to respond to drag interactions. |
| Swipe | [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture#pangesture15) | Triggered when the set minimum swiping distance is reached, by either swiping on the touchpad or pressing the Arrow buttons. |

By default, MateTV interaction is controlled by a remote control. Apps can listen for remote control button events ([Key Event](https://developer.huawei.com/consumer/en/doc/harmonyos-references-V5/ts-universal-events-key-V5)) to perform corresponding functions. The following button values ([KeyCode](https://developer.huawei.com/consumer/en/doc/harmonyos-references-V5/js-apis-keycode-V5#keycode)) are specially defined for the Ultra remote to implement specific interaction operations.

| Name | Value | Description |
| --- | --- | --- |
| KEYCODE_MENU | 2067 | Menu button |
| KEYCODE_VOLUME_UP | 16 | Volume up button |
| KEYCODE_VOLUME_DOWN | 17 | Volume down button |

- The Power button, Home button, OK button, Back button, and Voice button on the Ultra remote have default functions and do not respond to the onKeyEvent event. For example, the default function of the Power button is to power off or turn off the screen, and the default function of the Home button is to return to the home screen with a press, and to enter the task center with a press and hold.
- The Up, Down, Left, and Right buttons on the Ultra remote respond to the PanGesture event and do not support custom responses. For more information about the interaction of the Ultra remote, see Gesture Events for multi-device interaction.

#### App Continuation

App continuation enables an app to [continue](https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-continue-cast) running on a Vision from another device, achieving cross-device task continuation and ensuring seamless user experience. For example, when a user is watching a video on their phone, the video can be continued on the Vision, with the playback progress synchronized, delivering uninterrupted viewing experience.

The core mechanism of app continuation is to seamlessly migrate the current complete task (including page routing, component status, and service data) of an app to the target device, ensuring the continuity of user experience. For details, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-continue-data#section58703554417) in the app continuation for data migration.

An app may use different bundle names on different types of devices. To support app continuation, you need to perform additional configuration to ensure it works properly. For details, refer to [Supporting Cross-Device Migration Between Abilities with Different Bundle Names in the Same App (Applicable to the Same Developer)](https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-continue-cast#section1610864011610).

#### Minor Mode Adaptation

[Youth mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-overview-minorsprotection) is designed to work together with app and device capabilities to build a safe and healthy online environment and strengthen network protection for minors. As a core device in the home scenario, the Vision is shared by all family members. It includes a large number of children's education apps, and therefore requires stronger supervision and content filtering for minor users.

By integrating Account Kit's [youth mode capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection), apps on the Vision can quickly and automatically follow the device's youth mode status, simplifying the setting process for parents and creating a safe and healthy online environment for minors. The main scenarios are as follows:

- Switching youth mode through app-device linking: The app continuously checks the status of the device's youth mode and keeps it the same on the app.
- Enabling app's youth mode: The app calls the leadToTurnOnMinorsMode() API for enabling the device's youth mode.
- Disabling app's youth mode: The app can independently disable its youth mode. It will first call the verifyMinorsProtectionCredential() API to verify the parent's identity. Then, once the verification is successful, the app can disable its youth mode.
- Disabling the device's youth mode: The app calls the leadToTurnOffMinorsMode() API for disabling the device's youth mode. Once the device's youth mode is disabled, the app also turns its youth mode off accordingly.
- Adjusting youth mode settings in the app: The settings such as content preferences and usage time are adjusted, and the parent's identity is verified. Before performing the operation, the app needs to call the verifyMinorsProtectionCredential() API to verify the parent's identity.

For details about the development guide, refer to [Synchronization of the Device's Youth Mode Status to an App](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-follow-minorsprotection).

#### Keyboard and Mouse Adaptation

When users use a Bluetooth mouse and keyboard, the app should adapt to the input features of the mouse and keyboard to improve operation efficiency and interaction experience.

- Mouse interaction: It is recommended that visual feedback (such as color changes, shadows, and zooming) be adapted for interactive UI components (such as buttons, menus, and list items) to enhance operation perceptibility. For details about the development scheme, see the floating scenario in Unified Interaction. Common mouse interaction events, such as clicks and long presses, have been unified. For details about the development guide, see the adaptation of unified interaction events.
- Keyboard operation: It is recommended that common shortcuts (such as Enter for confirmation, Esc for returning, and Arrow keys for navigation) be supported to improve text input and page browsing efficiency. For details about the development solution, see the adaptation of button events in Basic Input Events.

#### Common Device Adaptation Issues

#### Project Debugging

**How do I debug an app on a Vision?**

Problem: After obtaining a Vision, you may not know how to deploy and debug your app on the device.

Solution: Use Wi-Fi debugging for Visions (automatic signing is supported). The debugging procedure is as follows:

1. Connect the Vision to the PC where DevEco Studio is installed to the same WLAN.
2. Obtain the IP address of the Vision.
3. Connect to the Vision using the IP address and port number (5555) in DevEco Studio.
4. After the connection is successful, select the Vision to run the app.

Perform the preceding steps after the [prerequisites](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device#section1691422586) are met. For details, see [In Wireless Mode](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device#section9315596477).

#### Package Management Policy

**For app projects developed using the layered architecture based on the "One-Time Development for Multi-Device Deployment" paradigm, how should HAP packages for Visions and other device types be managed?**

Problem: You may not know how to manage HAP packages when your app uses the "One-Time Development for Multi-Device Deployment" paradigm to manage mobile device and Vision apps within a single project.

Solution: You are advised to flexibly select the HAP package management policy on the Vision, to balance uniformity and personalization, and ensure development efficiency and user experience.

1. Unified HAP for multi-device deployment: For apps with highly similar page structures and interaction logic (such as those that can be adapted through responsive design and have consistent core functionalities) to those of tablets, you are advised to use the same HAP package. Leveraging HarmonyOS's multi-device adaptability and responsive layout capabilities, this approach enables cross-device deployment (such as phones, tablets, and Visions). This helps reduce maintenance costs and improve release and iteration efficiency.
2. Independent HAP for precise adaptation: If there are significant differences in page design and function form between Visions and other devices (for example, if mobile devices have multi-element interaction interfaces while Visions focus on text and image displays with different functional scopes), create independent HAP packages and build modular components for devices such as phones, tablets, and TVs. This ensures device-specific UX design, resource optimization, and experience customization.

For details, see the content related to the product customization layer in [Layered Architecture Design](https://developer.huawei.com/consumer/en/doc/doccenter-architecture/bpta-layered-architecture-design).

#### Camera Development

**What should I do when the camera preview stream is rotated incorrectly?**

Problem: The camera preview stream rotates 90° or 270°, which is abnormal.

Solution: During development, use a consistent calculation model: Preview rotation angle = Camera installation angle + Screen rotation angle. For Visions, the camera installation angle and screen rotation angle are fixed values, and the preview rotation angle is 0°. For details, see [Cross-Device Camera Interface Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-camera).

**What can I do when the camera preview screen is black?**

Problem: The app camera initialization fails, and the preview screen is black.

Solution: A Vision has only one camera, which is located at the front of the device. The **CameraPosition** parameter is **CAMERA_POSITION_BACK**. If the app selects the front camera, the initialization fails.

Solution: During development, use the parameter values returned by the system. For the Vision camera, call the rear camera.

**What can I do if the app crashes when the camera is used for photo capture?**

Problem: The app crashes when the shutter button is tapped.

Possible cause: When calling the camera on a phone, the app sets the rotation angle based on the gravity sensor data. The Vision does not support the gravity sensor, and therefore the app crashes.

Solution: Shield the gravity sensor when developing Vision apps.

#### UI Layout

**Why does white text on a white background appear in the application, making the text unclear?**

Problem: White text on a white background appears in the app on the Vision, making the text unclear.

Possible cause: The Vision supports only the dark mode. ArkUI controls use the dark style by default on the Vision. Some apps that are not adapted to the dark mode may display abnormally because the page and control colors are inconsistent.

Solution: It is recommended that the app adapt to the dark mode or check the display effect of the app on the Vision to avoid issues such as white text on a white background. For details about the dark mode adaptation guide, see [Dark Mode Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-dark-mode-adaptation#section128661451172714).

**Why is an error message displayed when the agreement or privacy policy is opened?**

Problem: When the app agreement or privacy policy is opened, an error message is displayed.

Possible cause: The app calls the browser to open the agreement or privacy policy. Visions do not support browsers, and therefore the agreement or privacy policy cannot be opened.

Solution: It is recommended that Vision apps use the [Webview](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-webview) method to open the agreement or privacy policy.

**What can I do if the default display of ArkUI components on Visions is different from that on other devices?**

Problem: The default display of ArkUI components on Visions is different from that on other devices.

1. By default, ArkUI components are displayed in dark mode on Visions, which may cause issues such as unclear text and abnormal component display.
2. By default, the fadingEdge effect is enabled for the List component on Visions, which may cause the screenshot APIs of the current component and its child components to fail to obtain the correct images.

Solution:

1. It is recommended that the app adapt to the dark mode or check the display effect of the app on the Vision to avoid issues such as white text on a white background. For details about the dark mode adaptation guide, see Dark Mode Adaptation.
2. By default, the fadingEdge effect is enabled for the List component on the Vision. You can set this attribute to false to disable the effect. When the fadingEdge attribute takes effect, pay attention to the following restrictions and impacts:
  - Attribute overwriting and screenshot exception: The .overlay() and .blendMode() attributes of the original component will be overwritten, and the screenshot APIs of the current component and its child components cannot obtain the correct images.
  - Background attribute conflict: You are advised not to set the background attribute on the component where fadingEdge is set. Otherwise, the fade-out display effect will be affected.
  - Clipping restriction: A component will be forcibly clipped to the boundary. In this case, setting the clip attribute of the component to false does not take effect.
  For details, see [fadingEdge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#fadingedge14).
