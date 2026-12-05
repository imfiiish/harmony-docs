---
title: "Scenario-based Power Consumption Test"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-application-power-test
fileName: bpta-application-power-test
lang: en
section: "Best practices > Application Quality > Power Consumption  > Detecting Application Power Consumption > Power Consumption Detection in the Development State"
updated: "2026-11-23 13:53:21"
---
# Scenario-based Power Consumption Test

The scenario-based power consumption test is used to evaluate the power consumption of an app in static scenarios (for example, no operation is performed on the UI) and dynamic scenarios (for example, video playback and page scrolling). This test aims to measure the power consumption of an app in actual use and provide a basis for continuously optimizing the power consumption of the app, thereby improving the battery life of users. In addition, comparison tests in similar scenarios help develop more competitive products. This section describes two common power consumption and thermal impact detection tools.

#### HiSmartPerf Power Consumption Detection

HiSmartPerf can quickly collect key information such as the app frame rate, entire system power consumption, and temperature, and generate a test report after the test is complete. This tool is mainly used by development and test personnel to test the power consumption in specific scenarios. The following figure shows the specific procedure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/cJ4m9lbJT46-SrhsU8STCA/en-us_image_0000002795565164.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF8CA6C81A2824C75667E96C461BF6E5C2766079CEBB8D4052DD9CEB8DDFC763)

Manually set the prerequisites:

1. Go to Settings > Display & brightness, and set automatic to Off and screen timeout to 10 minutes.
2. If multiple tests are required, the network environment must be the same (ensure that either Wi-Fi or mobile data is used throughout all tests).

After the test is complete, view the temperature rise and current data on the HiSmartPerf test report page (refer to the typical values in the following table).

The following table lists the reference current values of the Mate 60 Pro in typical scenarios (the screen brightness is fixed at 50% of the maximum brightness when Wi-Fi is connected). If the deviation exceeds 100 mA, pay special attention to it.

|  |  |
| --- | --- |
| **Scenario** | **Current Reference Value** |
| Playing music while the screen is on | 270 mA to 300 mA |
| Playing a video in full-screen mode | 350 mA to 400 mA |
| News scrolling (scrolling every 5s) | 350 mA to 400 mA |
| Playing short videos | 300 mA to 350 mA |
| Using the camera | 700 mA to 800 mA |

#### Profiler Power Consumption Detection

DevEco Profiler is a scenario-based analysis tool integrated in [DevEco Studio](https://developer.huawei.com/consumer/en/deveco-studio/). It offers real-time monitoring and post-recording analysis to help you measure and optimize app power consumption.

To use Profiler, a USB connection to the phone is typically required. To reduce the impact of USB charging on data accuracy, you are advised to enable **Disable charging** in **Developer options**. (Removing and inserting the USB cable may affect this setting.) Go to **Settings** > **System** > **Developer options**. (If **Developer options** is not displayed in the system, go to **Settings** > **About this device** > **Software version** until the message "Enable developer options" is displayed.)

1. Real-time monitoring page: On the real-time monitoring page, you can view the temperature, system current, app power consumption, and power consumption of each component of an app in real time when the app is idle or active, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/mkJtlkt4T12lExs_RyfexA/en-us_image_0000002795405228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBBE654184ECE0EFDE6918EF439D591B5AFA649CA8B3EEFC58F5B69ACCA581E0)
  - Temperature: displays the device temperature during app runtime with a 3-second sampling cycle. If the power consumption is too high, the temperature may rise and the device may heat up. Perform thermal control for systems at different thermal levels, which may affect the overall user experience of the app.
  - Device Current: displays the device's maximum current, average current, and latest current. (A negative value indicates that the device is charging).
  - Energy: displays the average power consumption proportion of each component (primarily focusing on CPU, Display, and GPU) within a cycle, with a 3-second sampling cycle.
2. Recording and then analyzing data using scenario-based templates: The Profiler provides scenario-based templates such as Energy and Frame to record data such as power consumption. It can also integrate information such as hitrace and hiperf for in-depth analysis. The following figure shows the Energy lane.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/UaBUgz8aQ8qbaFZpJFzDqQ/en-us_image_0000002824005201.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6C77EAA247A2700DF453C62BFCC70B09DFAF16B9250D006A4AA1097E000761B)
