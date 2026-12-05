---
title: "Using Smart Step Into"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-arkts-smart-step-into
fileName: ide-debug-arkts-smart-step-into
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Debugging ArkTS Code"
updated: "2026-12-03 06:51:50"
---
# Using Smart Step Into

When multiple functions are nested or invoked in a single line of code, you can use the Smart Step Into feature to step into the function to be debugged. If you want to skip some files during debugging, you can customize the list of files to skip.

#### Procedure

1. Start debugging. If there are multiple method calls on the line where the breakpoint is located, you can highlight the available functions to step into by clicking the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/bbMkuuJ8QpiuLW61md14mg/en-us_image_0000002793023848.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFA32267ED21B6D2C24FB7EA82231AFAE6DB7378C55615A53FAD2934A85C4F55) button in the debugging window or pressing **Shift+F7**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/X8iQ180vTQ2ij2Ddrw1tpA/en-us_image_0000002793023850.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2920E1CD2AA6BB547F1E83A80A469A7BD01E1A30DB1B0F4F2D4D506CA74FDB42)
2. Click one of the functions.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/0r_ScjAcQuGOrxeKZyoabg/en-us_image_0000002821743789.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E10A42A61A9AB558DDB4CE661FF3FEC4FE7E006268E9CC4490B855163F325866)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/Yw5fBwmBSW2BlLBd24EyCA/en-us_image_0000002792863890.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=226AC294A6CA3DBDFFE7E5EA8F6EE778AB8898EAC46CB04D04E9DCC914709B9C)

#### Filtering Script Files

1. Choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Build, Execution, Deployment** > **Debugger** > **Stepping** and select **Do not step into ArkTS scripts** to prevent smart stepping into certain scripts during debugging. Use the toolbar button to manage the list of scripts to skip.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/9UW31dvoSjGC_oegxmz5FQ/en-us_image_0000002821823797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C2A15EBE170D4ADAEA753447EEEDDD5AF1C9F082D56E9DB4FE4476A4D8295E7)
2. Click **+** to add a script filter. In the displayed dialog box, enter the name of the file to skip or use wildcards. For example, to always skip JavaScript files, enter **.js**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/ioEDmKaOQbqG9GEOKwQUUw/en-us_image_0000002821823801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=00508CF5913BC4B0AD42490FF6DC23FBADE74218FD954F6AC2F0F40C2ACB5660)
