---
title: "Understanding Camera Rotation Terminology"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term-native
fileName: camera-rotation-term-native
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Fundamental Capabilities for Camera Application Development (C/C++) > Camera Rotation"
updated: "2026-12-02 11:48:00"
---
# Understanding Camera Rotation Terminology

In the process of adjusting camera rotation angles, several key terms are involved, including the device's natural orientation, camera lens installation angle, and screen display angle. Understanding these terms is essential for you to learn how the camera framework operates.

#### Device's Natural Orientation

**The natural orientation of a device** is its default positioning during use. For example, for a mobile phone, the natural orientation is portrait, with the charging port facing downwards.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/YItybMeyQQeK9aOSb9o8yw/en-us_image_0000002828669877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=70C4779C92AAE6F04A32BD5681573DC71D379C98C38FBD40AB3BADF282F7F94C)

#### Screen Display Direction

**The screen display direction** is how the device should be oriented for correct viewing from the user's point of view.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/u2Z7P4sURTm0RNm7YWQvZg/en-us_image_0000002800269992.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=011258FF26DD134C9A447D514733CE4274053864605EF84E6269D674BB2E99BC)

#### Screen Rotation Angle

**The screen rotation angle** is the clockwise angle measured from the device's natural orientation to its current direction.

As shown in the figure, the included angle is the screen rotation angle, which can be obtained through [OH_NativeDisplayManager_GetDefaultDisplayRotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-manager-h#oh_nativedisplaymanager_getdefaultdisplayrotation).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/Nt2E-qhJR4uKMGrKv9EJZA/en-us_image_0000002800110056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AB23F7BF7C840E64F96CEB7F1F5EB7AF1AE5A3014844391EEB820FE6A461069)

#### Camera Lens Installation Angle

**The camera lens installation angle** refers to the clockwise angle from the image capture direction of the camera to the device's natural orientation.

For example, on mobile phones, a rear camera sensor is installed horizontally, and the direction of an image captured by a rear camera in portrait mode is shown in the figure.

To align with the device's natural orientation, the image must rotate 90 degrees clockwise, meaning that **the lens installation angle of the rear camera is 90 degrees**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/Z07voiucR6qaZHg2zbz3Ng/en-us_image_0000002828549951.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=55CDFB557ADA4D221181E3C08E3A535F00E874D48A8852EAB08AA971F36189F9)

Conversely, the front camera, facing the user, **has a lens installation angle of 270 degrees** in portrait mode, as its output direction is the reverse of the rear camera's output.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/dQO6nkktSR6tdSgW5iFh1Q/en-us_image_0000002828669879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C7673DF79BDE71EF6773C38309E5906F031B7EF09154B404834DF6618A84816)

#### Preview Rotation Angle

You are advised to call the [API to obtain the preview rotation angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-angle-adaptation-native#preview) during development.

During preview, the image rotation angle is related to the screen rotation angle. The system uses the original image direction as the baseline and rotates the image based on the camera lens installation angle and the screen display compensation angle.

Formula: Image rotation angle = Camera lens installation angle + screen display compensation angle, with the latter being equivalent to the screen rotation angle.

The following uses a mobile phone as an example to describe how the camera processes an image in preview mode. The calculated angle is set on the system side and applies to the direct display scenario. For details about the application self-drawing, see [Preview Rotation Angle in Self-Drawing Scenarios](#preview-rotation-angle-in-self-drawing-scenarios).

| Device and Lens Direction | Processing Diagram |
| --- | --- |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing downwards. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Screen rotation angle = 0°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 0 - **Image preview rotation angle = 90° + 0° = 90°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/-Y3ChYJaQrqOAZnfMSmMqQ/en-us_image_0000002800269994.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=131FD28B1D14FA467700E6E0D5BA5F88B569ED269C525C348A3F330D5AEEC1CF) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing leftward. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Screen rotation angle = 90°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 1 - **Image preview rotation angle = 90° + 90° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/SguaWcfLTYuUxLcf94L-vw/en-us_image_0000002800110058.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2FF4C20FEC1A2E28BDA4B003A9C1E55FF354685C579521DB9A629DEFDE846A0) |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing upwards. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Screen rotation angle = 180°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 2 - **Image preview rotation angle = 90° + 180° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/TFU9fwGhTuKijeQtWJIW2w/en-us_image_0000002828549953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE5BD2A04F70B029B6BC88D8E8AC2D977EF5CBAAE7BF2E78BD2CDD38C9194690) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing rightward. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Screen rotation angle = 270°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 3 - **Image preview rotation angle = 90° + 270° = 0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/RxnJQmOvTbyXV0DBoH6-Ew/en-us_image_0000002828669881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=46007CC0BE98CC946B03EF3780380988513230E48BC9B9B0BC12463F70314EB7) |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing downwards. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 0°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 0 - **Image preview rotation angle = 270° + 0° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/4r4FwpyZR1uF6RbrJJJ0AA/en-us_image_0000002800269996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=44996FAFFCB39A6D00F7505053499CD9655FFF31FBDA72581708E376D3AFC26A) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing leftward. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 90°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 1 - **Image preview rotation angle = 270° + 90° = 0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/SlVWI8WXTQCEq3sWGMPCZg/en-us_image_0000002800110060.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC784AAF1EB3D0D37C648716585D23C813F04A3E4238C0F8E28F8A55226B21F1) |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing upwards. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 180°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 2 - **Image preview rotation angle = 270° + 180° = 90°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/zStmkQ0STzytiohQkFsIFg/en-us_image_0000002828549955.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=F41BF34546A2A331C64B333AAD712E04F6327E41158D0DD50D2DD416785F8D04) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing rightward. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 270°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 3 - **Image preview rotation angle = 270° + 270° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/bIsCm2zCSZa0fnJqCHbYSQ/en-us_image_0000002828669883.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7CC1A5180DD322406E6D3AF7A5A6A6745E2037099E5A4812D968D066C0C383D) |

#### Preview Rotation Angle in Self-Drawing Scenarios

In self-drawing scenarios, applications obtain images and then use graphics processing libraries like libyuv or OpenGL for secondary processing. This generates new image data, which is subsequently sent to a display device for rendering.

A common implementation method is to use the callback stream created by [image_receiver_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-receiver-native-h). The application layer functions as the consumption side and processes operations such as image rotation by itself to adapt to the preview angle requirements in the self-drawing scenario. The preview angle in the self-drawing scenario is slightly different from that described in [Preview Rotation Angle](#preview-rotation-angle).

The primary differences are seen in scenarios involving the use of a front camera for previewing.

- In self-drawing scenarios, the image can be rotated first based on the camera's installation angle, then mirrored, and finally rotated again to match the screen angle, as illustrated in [Preview Rotation Angle](#preview-rotation-angle). However, this approach involves multiple steps and is therefore not recommended.
- In self-drawing scenarios, you can also rotate the image and then mirror the image. In this mode, horizontal mirroring and vertical mirroring need to be considered. The following figures show the detailed processing.

| Device and Lens Direction | Processing Diagram |
| --- | --- |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing downwards. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 0°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 0 - **Image preview rotation angle = 270° + 0° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/BZoIhsO0QbOI4JthDNbh9A/en-us_image_0000002800269998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=01AEE83DCFAF6F0CD24B1CAE82484BFCA05A7062C7005C1B510A133864715C95) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing leftward. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 90°; [display rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h#nativedisplaymanager_rotation) = 1 - **Image preview rotation angle = 270° + 90° = 0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/nq_Zfg4sSB6FBKfq3P9nKQ/en-us_image_0000002800110062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=695312AAF73719296E8867CC8BA39BF692B288A9DE4055412960B326FDA56620) |

#### Photo or Video Capture Angle

During photo capture or video recording, the image rotation angle is related to the gravity direction of the device (specified by the device rotation angle).

- When the rear camera is used for shooting, the image rotation angle is calculated as follows: Image rotation angle = [Camera lens installation angle](#camera-lens-installation-angle) + Gravity direction.
- When the front camera is used for shooting, the image rotation angle is calculated as follows: Image rotation angle = [Camera lens installation angle](#camera-lens-installation-angle) – Gravity direction.

| Device and Lens Direction | Processing Diagram |
| --- | --- |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing leftward. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Device rotation angle = 90° - **Image preview rotation angle = 90° + 90° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/rSsQfSO7Q3C58ovfQcDUEg/en-us_image_0000002828549957.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC5003324BD0F63A524B661EEFB70A74DDF77D3A7AA92A1DA2D149A106D61097) |

The application needs to listen for [OH_Sensor_Subscribe](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-sensor-h#oh_sensor_subscribe) to obtain the data of the gravity sensor in the x, y, and z directions and calculate the rotation angle. For details, see [Calculating the Device Rotation Angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-angle-adaptation-native#calculating-the-device-rotation-angle).
