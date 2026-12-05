---
title: "Running a Lite Wearable App via the Simulator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-simulator
fileName: ide-run-simulator
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging"
updated: "2026-12-03 06:50:20"
---
# Running a Lite Wearable App via the Simulator

The Simulator provided by DevEco Studio can run and debug HarmonyOS apps on lite wearables, supporting both signed and unsigned HAPs.

#### Procedure

1. Select Huawei Lite Wearable Simulator from the device dropdown in the upper-right corner of DevEco Studio.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/a2ILGEgFQO2RtTMRrT8nvw/en-us_image_0000002821822589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=25342AD98C67FC1C4F968C2EF7A925773C6E96ABCCB673F281E7E478BC1B2591)
2. Click Run ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/-_1685LyRPS1t3a2myxNjA/en-us_image_0000002792862698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D8A57E0BC5AFD9DE5DD3186634F52A7D8AF72624B4018D7A972CB8CDDE44C09) or Debug ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/DrQ1KZiCRA6upaD0uWe8pA/en-us_image_0000002792862688.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A87AEBCE210C83FFA0524B252E7006204899F44781C60159D19A672554B5112). In the dialog box displayed, set the device shape and resolution, and click OK to run or debug the app.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/MH57iC2XShKlUSJ_dXgPUQ/en-us_image_0000002793022652.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C99FDBFBEE1869D00DF12ECE0859EDB45BCC0A7DCE0BA1FC28C99711A7F72CB6)
3. DevEco Studio begins compilation, building, and installation. Upon completion, the app can run on the Simulator.

#### Supported Features

In the Simulator screen, click **More** above the device to expand additional features.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/MmhebVasTOq-_LSTLYPJZQ/en-us_image_0000002793022658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E989D2CF1C9FEA73016B1C0B97387CEC89C44B9DA89612119D7FBB8B460D2099)

#### Screen

- Turn screen on: Controls the screen on/off.
- Keep screen on: Controls whether the screen remains on. When disabled, the screen will automatically turn off after the timeout period, and the Turn screen on switch will also be disabled. After turning the screen on, you must enable Keep screen on to keep the screen awake.
- Brightness adjustment mode: Adjusts the screen brightness.
  - Manual: Adjust by dragging the slider or entering a brightness value.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/8CJuPIuEQCSVxJFU6pLjow/en-us_image_0000002821742603.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=245DC36C23E46456B61AC4C1A8FA7BAF22E95C1C95AF0961ABA9106EC817D465)
  - Automatic: Adjust automatically.
- Resolution: Adjusting resolution is not supported in run or debug mode. To change it, stop the current session and select a new resolution by following the operation steps.

#### Sensor

The Simulator provides virtual sensors to emulate hardware capabilities. On this page, you can adjust various sensors to test your app. Use the [@system.sensor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-sensor) module to listen for changes in sensor values and the [@system.geolocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-location) module to listen for geographic location changes. The following virtual sensors are available:

- On-body status: indicates whether the device is being worn.
- Barometer: Measures the ambient air pressure in Pascals (Pa).
- Heart rate: Measures the user's heart rate. Adjust the value by dragging the slider or entering it directly.
- Step count: Tracks the number of walking steps. Adjust the value by dragging the slider or entering it directly.
- Geographic location: Simulates the device's geographical position by allowing you to input longitude and latitude.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/rPsQK8N9TgG1iiKIjbtroQ/en-us_image_0000002792862692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=48224F29FFDFBEAC738EA87A00B66663D5AAB5353B5358A89DA32B0C419E3F79)

#### Battery

The Simulator allows you to simulate different battery states, including three charging states. You can also change the battery level manually by entering a value or dragging the slider. In your app, use the

@system.battery

module to query the simulated device's battery level and charging state.

- Not charging
- Charging
- Wireless charging

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/Ajoz-bAgS-6YyqE227NF1w/en-us_image_0000002821822591.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C5F8876409F7C0CD71E600F8DC70DC111EADAEB49B470939A2541B9E92BAAA0)

#### Device Settings

You can change the device's language and region. This is only supported in run mode, not in debug mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/ZA1Ky4MMRO6wrZFW7EaWzg/en-us_image_0000002792862686.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F8A3B8256E28A8E777E0F8E2D53070506D2314153151375B9F9CD009AFA9E0D)

#### Debugging

- Screen coordinate system: When enabled, moving the cursor over the watch face will display the screen coordinates.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/ZEUmSbSVTFCR2vvR9CMcPg/en-us_image_0000002821822601.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2B5FFED20A912017433B73812C6D4FD1E4DA71830C3B434C3B0036B1621C096)
- Show device mask: When disabled, the color of the crown around the watch face fades.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/YID8MTVyQkeoIA_mBgU41A/en-us_image_0000002821822597.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=15E919F61EA24F7F8C7EA5F62C89180089DC637C65057BDBDF999DE7BCB44138)
