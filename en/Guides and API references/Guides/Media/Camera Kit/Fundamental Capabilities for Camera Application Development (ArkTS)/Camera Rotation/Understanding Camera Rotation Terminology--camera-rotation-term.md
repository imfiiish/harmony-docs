---
title: "Understanding Camera Rotation Terminology"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-term
fileName: camera-rotation-term
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Fundamental Capabilities for Camera Application Development (ArkTS) > Camera Rotation"
updated: "2026-12-02 11:47:59"
---
# Understanding Camera Rotation Terminology

In the process of adjusting camera rotation angles, several key terms are involved, including the device's natural orientation, camera lens installation angle, and screen display angle. Understanding these terms is essential for you to learn how the camera framework operates.

#### Device's Natural Orientation

**The natural orientation of a device** is its default positioning during use. For example, for a mobile phone, the natural orientation is portrait, with the charging port facing downwards.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/iWvgS2maSBGulvANmIa3hQ/en-us_image_0000002828669877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0F652BBA14A3532D20A20DA0A44E7FFCE231D97F18AE3E1508671F5F0B94A0B)

#### Screen Display Direction

**The screen display direction** is how the device should be oriented for correct viewing from the user's point of view.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/GufObwVEQxO43ix9Nf8yjA/en-us_image_0000002800269992.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CEFEF26B5E9811E166157ECB12487081DF3B4191EA00BDA4C959C6CCF738065)

#### Screen Rotation Angle

**The screen rotation angle** is the clockwise angle measured from the device's natural orientation to its current direction.

As shown in the figure, the included angle is the screen rotation angle, which can be obtained through [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/MkWXqJqPSXCgl8AMpFz2lA/en-us_image_0000002800110056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A85D8A7FD3FD3A6AFA6FEFDFEF31CA00ED74B2E63B727C358700F7B13A3DCA5)

#### Camera Lens Installation Angle

**The camera lens installation angle** refers to the clockwise angle from the image capture direction of the camera to the device's natural orientation.

For example, on mobile phones, a rear camera sensor is installed horizontally, and the direction of an image captured by a rear camera in portrait mode is shown in the figure.

To align with the device's natural orientation, the image must rotate 90 degrees clockwise, meaning that **the lens installation angle of the rear camera is 90 degrees**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/WA-qIfkCQwSBY-vphyXLEg/en-us_image_0000002828549951.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2DA725ADD2E5170DC07168B31CAF25B9BBDD8CC4FE67E96EC0E914525AED3BB)

Conversely, the front camera, facing the user, **has a lens installation angle of 270 degrees** in portrait mode, as its output direction is the reverse of the rear camera's output.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/PLOtNctyT5acQWIfS3GlSw/en-us_image_0000002828669879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BFDA8E40A8CF4BD07890194E806134BA9B323EDB5B5F268CDBFC8A76E512C2A)

#### Preview Rotation Angle

You are advised to call the [API to obtain the preview rotation angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-angle-adaptation#preview) during development.

During preview, the image rotation angle is related to the screen rotation angle. The system uses the original image direction as the baseline and rotates the image based on the camera lens installation angle and the screen display compensation angle.

Formula: Image rotation angle = Camera lens installation angle + screen display compensation angle, with the latter being equivalent to the screen rotation angle.

The following uses a mobile phone as an example to describe how the camera processes an image in preview mode. The calculated angle is set on the system side and applies to the direct display scenario. For details about the application self-drawing, see [Preview Rotation Angle in Self-Drawing Scenarios](#preview-rotation-angle-in-self-drawing-scenarios).

| Device and Lens Direction | Processing Diagram |
| --- | --- |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing downwards. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Screen rotation angle = 0°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 0 - **Image preview rotation angle = 90° + 0° = 90°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/QNVmNj4cTLe1Zl-z1FCxkA/en-us_image_0000002800269994.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=813E97296C127B39DCF09D84EE76DA74122892C4C92F613F1A56F8E1EA0D80EC) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing leftward. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Screen rotation angle = 90°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 1 - **Image preview rotation angle = 90° + 90° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/tDqwpUOlRdOY1TSwzgowFw/en-us_image_0000002800110058.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E0BFC41E0E8FAA56BBD2B5CBB624ACCBAFAA742F9AA32DA07D12E31A32DA24E) |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing upwards. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Screen rotation angle = 180°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 2 - **Image preview rotation angle = 90° + 180° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/G7wwVXscTNKm394vcxVQ2w/en-us_image_0000002828549953.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D398A0E92FE1C9D476DBEF15542300CFF674D14F3A37276D10278B5938BCD7F) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing rightward. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Screen rotation angle = 270°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 3 - **Image preview rotation angle = 90° + 270° = 0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/2EOY1JD7QemoRVgC8PnSsA/en-us_image_0000002828669881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FF6D71F5B839251395BC35DC9C9C1296946FADDCC2A8F87036BA8D0FA09B2F9) |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing downwards. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 0°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 0 - **Image preview rotation angle = 270° + 0° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/k4dnQ5-VTnusTn6xFEm-wg/en-us_image_0000002800269996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0457DE70F7EAD143A81D1BE110F89E8BD2F59DC822A6B8529F927788837601E) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing leftward. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 90°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 1 - **Image preview rotation angle = 270° + 90° = 0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/9TbIsGOVSEu9quYg3N-9OQ/en-us_image_0000002800110060.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C403734D01654122F03E5FF91D6D0E548190CC0E9A699548C4609269D64FE84) |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing upwards. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 180°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 2 - **Image preview rotation angle = 270° + 180° = 90°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/92gwizN8RVClUVxvw1BRig/en-us_image_0000002828549955.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EA7F1C43C6785FBB0FDE6F73AC4577B51BF84EB6CD3917A7EF9D1FFBF28CB76) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing rightward. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 270°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 3 - **Image preview rotation angle = 270° + 270° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/xwgC5BEySoikqTNNx-TaBA/en-us_image_0000002828669883.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=EED8F7DC9736070C9F688D1B4AC92663A8E74E21BE3EB994035E9DF330A7391D) |

#### Preview Rotation Angle in Self-Drawing Scenarios

In self-drawing scenarios, applications obtain images and then use graphics processing libraries like libyuv or OpenGL for secondary processing. This generates new image data, which is subsequently sent to a display device for rendering.

A typical implementation involves using a callback stream created by ImageReceiver, where the application layer functions as the consumer to handle operations such as image rotation, thereby meeting the preview angle requirements in self-drawing scenarios. The preview angle in the self-drawing scenario is slightly different from that described in [Preview Rotation Angle](#preview-rotation-angle).

The primary differences are seen in scenarios involving the use of a front camera for previewing.

- In self-drawing scenarios, the image can be rotated first based on the camera's installation angle, then mirrored, and finally rotated again to match the screen angle, as illustrated in [Preview Rotation Angle](#preview-rotation-angle). However, this approach involves multiple steps and is therefore not recommended.
- In self-drawing scenarios, you can also rotate the image and then mirror the image. In this mode, horizontal mirroring and vertical mirroring need to be considered. The following figures show the detailed processing. For details about the code implementation, see [Normalization of Preview Angles in Self-Drawing Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-angle-adaptation#normalization-of-preview-angles-in-self-drawing-scenarios).

| Device and Lens Direction | Processing Diagram |
| --- | --- |
| **Device conditions:** The mobile phone is in portrait mode, with the charging port facing downwards. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 0°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 0 - **Image preview rotation angle = 270° + 0° = 270°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/r2okyS0YRAC6Qrz-IrJHzQ/en-us_image_0000002800269998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=65F5B7F3CE519BF5CF796D0AD198F7FBED672DA4190ED967B91441A6F170020D) |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing leftward. A front camera is used to take photos. **Angles determined:** - Lens installation angle of the front camera = 270° - Mirrored output from the front camera - Screen rotation angle = 90°, [Display.rotation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display#attributes) = 1 - **Image preview rotation angle = 270° + 90° = 0°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/mEj0TRUxSsWvk24l4ziwbQ/en-us_image_0000002800110062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=67EB239C619D3F46842F85BE48D30EACD6954F29B75BF32C96A035D5D5681347) |

#### Photo or Video Capture Angle

During photo capture or video recording, the image rotation angle is related to the gravity direction of the device (specified by the device rotation angle).

- When the rear camera is used for shooting, the image rotation angle is calculated as follows: Image rotation angle = [Camera lens installation angle](#camera-lens-installation-angle) + Gravity direction.
- When the front camera is used for shooting, the image rotation angle is calculated as follows: Image rotation angle = [Camera lens installation angle](#camera-lens-installation-angle) – Gravity direction.

| Device and Lens Direction | Processing Diagram |
| --- | --- |
| **Device conditions:** The mobile phone is in landscape mode, with the charging port facing leftward. A rear camera is used to take photos. **Angles determined:** - Lens installation angle of the rear camera = 90° - Device rotation angle = 90° - **Image preview rotation angle = 90° + 90° = 180°** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/Lh6HRaVyTNuqC2EXul5KoQ/en-us_image_0000002828549957.png?HW-CC-KV=V1&HW-CC-Date=20261205T130448Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C1FFA6A093FBF149F74D8B1290A10FBDBE5C1DF7A1F640CD68F5AE50175326B) |

The application needs to listen for **SensorId.GRAVITY** to obtain the data of the gravity sensor in the x, y, and z directions and calculate the rotation angle. For details, see [Calculating the Device Rotation Angle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-angle-adaptation#calculating-the-device-rotation-angle).
