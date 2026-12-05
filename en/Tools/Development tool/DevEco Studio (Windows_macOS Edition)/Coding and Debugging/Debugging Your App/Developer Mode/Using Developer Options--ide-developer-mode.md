---
title: "Using Developer Options"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-developer-mode
fileName: ide-developer-mode
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Developer Mode"
updated: "2026-12-03 06:51:15"
---
# Using Developer Options

The developer mode, configurable in **Settings** on HarmonyOS devices, provides options designed to assist in the development, testing, and optimization of HarmonyOS apps. It provides additional features (such as API capabilities) and debugging options beyond the commercial release versions. In this mode, you can configure various options, such as USB/wireless debugging, DFX stability options, and overdraw, to help you analyze and debug apps.

#### Enabling Developer Mode

On your device, check whether **Developer options** exists in **Settings** > **System**. If it does not exist, choose **Settings** > *Device name*, tap the software version number seven times in quick succession until a message is displayed asking you whether to enable developer options. Tap the confirm button and enter the PIN (if set). The device will automatically restart. Wait until the restart is complete.

#### Disabling Developer Mode

On your device, choose **Settings** > **System** > **Developer options** and disable **Developer options**. When prompted, tap the confirm button. The device will automatically restart.

#### Common Developer Options

- Charging temperature limit: prevents the device from overheating during charging by strictly controlling the charging temperature.
- System rollback: allows you to roll back the device from HarmonyOS NEXT to HarmonyOS.

#### Debugging Options

- USB debugging: allows you to debug the device by running commands on the computer connected through a USB cable. When this feature is enabled and authorization granted, the HarmonyOS device can connect to the computer for debugging. You can copy data between the computer and device, install or uninstall debug apps on the device, and read log data.

- Wireless debugging: allows you to debug the device by running commands on the computer connected through Wi-Fi. When this feature is enabled, you can view the IP address and port number of the device, and run the hdc commands or use DevEco Studio to connect the device. Ensure that the device and computer are connected to the same Wi-Fi network. If you connect to the device for the first time, authorization from the device is required.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/WufZMp7sRcqfEee1nrc3-Q/en-us_image_0000002793023494.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=59A208201B814E05374045993C3C04EF7087F58917B5FBB1B464D1A1A50CBCDC)
- Remove all trusted devices: revokes USB/wireless debugging access permissions for all previously authorized computers.

The DFX stability options include the following:

- System tracing: captures system traces to a local file for easier local fault locating and reporting.
- Screen freezing information log: generates stability logs when a fault occurs to provide more detailed log information.
- System resource leak log: generates memory-related logs when a fault occurs to locate resource leak issues.

Other debugging options are as follows:

- InsightIntent debugging: enables you to verify the intent framework on the device. Some verification mechanisms can be disabled, and the recently used intents can be displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/9zRn3t7DTyOt6PRPDBY-ww/en-us_image_0000002821823435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3D25E8E9FB80C83A611E445A468EB0068AA952632A8E202150CFF13312E4934)
- Show refresh rate: shows the refresh rate level and the real-time frame rate of RenderService in the upper left corner of the screen, providing a better understanding of device performance and screen performance for targeted optimization or adjustment.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/dbnQ_InqRZ6eVTS9k699YA/en-us_image_0000002821743415.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4F0C5C54D96D6C204ABAEE56465D82A8D88DA4FCD7F6CCE98B0226C9033C8C6)
- Disable charging: disables USB charging, which is enabled by default. The default settings can be restored by removing and inserting the USB cable.

#### Network

- Network Navigator: enables you to select a preset or custom network simulation scenario for network verification, improving the application testing and verification efficiency. For details, see Network Navigator.

#### Input

- Show touches: shows a dot that follows the finger movement when the user touches the screen, displaying the user's touch actions.
- Pointer location: shows a crosshair on the screen to indicate the pointer (tap) location. A bar is displayed at the top of the screen to track the coordinates of the crosshair. When you move the pointer, the coordinates in the bar follow the position of the crosshair, and the pointer path is drawn on the screen.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/9CdB4N1dT1-CksKCyW2qXA/en-us_image_0000002821743433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BD23EA146DE140441FAAF151CB13C8B6FB8C4C2B7F19CA913F5F746F8926745)

#### Drawing

- Display edges: displays the app's clipping boundaries, margins, and other UI structures on the device, enabling you to inspect the component layout, blank spaces, and component overlap issues.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/J7UD84YyQ6ayFXTVrsra0g/en-us_image_0000002792863512.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2579B3BA4759704BF52391D011A65E5E0E050A790E29CCD39659B5C4025DDCFC)

- Show redraw refresh area: highlights the screen area that is redrawn due to tapping, scrolling, or system-initiated refreshes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/rRaed6ljRG-CHdrFoMtOZA/en-us_image_0000002821743411.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CF163DB0A4AADD50544940831871B2C831252A714EC82C703912CB1E0C2AD9D)
- Cache hit detection: identifies, by color, UI elements that do not hit the RenderGroup cache, which is useful in improving the performance of property animations.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/-OnbPS4qTOiEoMU9TV8Y1w/en-us_image_0000002793023482.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FA7B81EA6C08E68B470F70D4EC1C217B8CFA5EEE338CE4E734F7F51AF557FCC)
- Overdraw detection: displays color coding on the device to visualize how many times the same pixels are drawn in the same frame, showing where the app may be rendering unnecessarily. The degree of excessive drawing can be represented by color.
- Transition animation scale: sets the playback speed of transition animations, making it easy for you to check performance at different speeds. The smaller the scale, the faster the speed.

#### App

- Waive restrictions for services under development: temporarily enables the permission to debug embedded atomic services before applying for permission. By default, the embedded atomic service capability is restricted and requires you to apply for permission to use it.
