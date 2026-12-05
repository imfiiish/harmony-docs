---
title: "Mirroring Device Screens"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-screen-mirroring
fileName: ide-screen-mirroring
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:51:14"
---
# Mirroring Device Screens

Since version 26.0.0, device mirroring is available for connected devices, allowing you to view the device screen and control the device remotely, improving development and debugging efficiency.

#### Constraints

- Only HarmonyOS devices (excluding wearables) connected via USB or Wi-Fi are supported.
- This feature is available only in the Chinese mainland.

#### Procedure

1. Click Screen Mirroring at the bottom of DevEco Studio or choose View > Tool Windows > Screen Mirroring from the menu bar to open the device mirroring pane.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/gVQTRwLUQH2OcN48sYlVTw/en-us_image_0000002793023068.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BEA2BD5471CED1C02B7EC3DBDBF855092286674E860F0DEE02224CF8E120D8B)
2. Select a device (which must already be connected) from the drop-down list and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/EmFKjxkFQp6Z73YEuqqtEQ/en-us_image_0000002793023076.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8CB9346FB1A92CFB8F3863FC5DEF140618F9E4A559C49F3ACEB41A9E3017D9A) to start mirroring.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/9aDNxvPkStqsTAXMsNfhhQ/en-us_image_0000002792863096.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A9E7F7074B45D5F683E62B86B7A01231CA475E448FB705DA9DB6C0EEEECD106)
3. After mirroring starts, the following control buttons are available:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/0-bEJIbERKe-6E3tz4jv9w/en-us_image_0000002793023056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=114C48B14037910C4E7928E533A4539F7D25697D1A26FFE6F74DE1B5E8FF4D1E): Stop mirroring.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/7AYkQNbHRNStO0-hLPzz-g/en-us_image_0000002821743005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=75711882F1E6C307074F964BADDC93C8C3FCBFBA7558404BCEE47B4B89B34ABA): Refresh and reconnect the device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/fpjg1z0mSqmx1ue7T1wOUw/en-us_image_0000002821823013.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B809AA635FFA96FE6E1AC4EE8B766142334F93FAABC6783490511AD9D373BAB) (back key): Return to the previous screen or exit apps.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/WDMYfRX7QSaNzu65eIyapw/en-us_image_0000002792863108.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=71BE67DF5E8E0CD56ADAC92118E6977FC987151ADEFC9B32898AB7F09D8C5649): View the list of recently used apps.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/dpX5NU22S6eCwj3MWGG-DQ/en-us_image_0000002792863104.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A609F1FE2D5245DA251B81930194E26DD856F68931E2A9101AA1FA0BA91BA5C7) (home key): Return to the home screen.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/P8jinI8gTbenzivAHaL3Uw/en-us_image_0000002821743019.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0E1BDAA46BA60D1174C9E9DC62C185A40DF082C50F429566AEE989FACCA0E22) (power key): Lock or wake up the screen.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/O73CUHYoQkeOp_B7otwHeQ/en-us_image_0000002821823017.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D3EE2F7C290DEE8AB0C3A92F40DEF085F8407839C023C1A53FF2EA335D62713): Switch the screen interaction mode, which defaults to the mouse mode. Click this icon to switch to the touchscreen mode, with the icon changed to ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Z4GDpgo1Sa6ZzBnYMR_DYw/en-us_image_0000002793023062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C6CC39C62DCAA097DBA027D7D7E9D77EDC55C3F975AC81E74C03114161DA921).
4. Mouse control and keyboard input are also supported. See below for details.

#### Controlling the Screen

You can use your mouse to simulate touch or mouse interactions with the device screen.

| Operation | Description |
| --- | --- |
| Tap | Click the left mouse button to simulate a tap, such as tapping an app icon. |
| Double-tap | Double-click the left mouse button to simulate a double-tap on a 2-in-1 device, such as double-tapping an app icon. |
| Tap/Long-press | Click or long-press the right button to open menus, consistent with device native behavior. For example, long-pressing on the screen brings up a menu, which can be replicated by long-pressing the right button during mirroring. |
| Drag and drop | Press and hold the left mouse button to simulate a long press , such as pressing and holding an icon to drag it. |
| Swipe | Press and hold the left mouse button and drag to simulate a swipe gesture. In mouse mode, this can be used to select text, and in touchscreen mode, it can be used to scroll through lists or pages. |

#### Using the Keyboard

Click the input box and use the computer keyboard to enter characters on the device.

#### Installing Apps and Uploading Files

You can drag files to install apps and upload files to the device.

- Installing apps: Drag HAPs or HSPs to auto-install them on the device. Multiple packages can be installed in a batch.
- Uploading files: Drag local files to the device screen to upload them. Batch upload is supported. Uploaded files are stored in the /storage/media/100/local/files/Docs/Download/ directory on the device. Files with the same name are overwritten. Upload may fail if the total size exceeds 10 GB. You can view uploaded files in Files > My Phone > Downloads on the device.
