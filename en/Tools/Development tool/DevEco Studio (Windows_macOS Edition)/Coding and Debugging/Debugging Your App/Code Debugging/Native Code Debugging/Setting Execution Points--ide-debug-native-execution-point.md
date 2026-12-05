---
title: "Setting Execution Points"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-execution-point
fileName: ide-debug-native-execution-point
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:49"
---
# Setting Execution Points

With the **Set Execution Point to Cursor** feature, you can jump to any line of code in the editor during a debugging session and set an execution point at that location, bypassing all the code between the current location and the target location.

This feature applies to linear and non-linear execution paths, used for interrupting and skipping loops, or for selecting another branch in if-else statements or switch-case statements. For example, if you want to check another branch without restarting the debugging session, you can use this feature.

#### Procedure

1. Drag the current execution pointer (the orange arrow representing the current running position) to the desired line of code.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/SpnihG1hQ7ui9CTDtMqW3w/en-us_image_0000002792862680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5AF35EF8406B11480D5F9052E27E896D47C47F85DE444F9A38A31454ABCE21D)
2. Right-click the line where you want to set the execution point, and select **Set Execution Point to Cursor** from the shortcut menu.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/37dCrD31SFi3_OYSdR3FSg/en-us_image_0000002821742589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=149F9CB0F1D839CABB11F3E6C7CAB4DD17A14C5F3FF2BC57C510A9CBCC353794)

With **Set Execution Point to Cursor**, only the value of the program counter is changed, and the values of other registers are not modified, which may lead to unpredictable errors, such as:

- If the line where a variable is initialized is skipped, the app will fetch the value from the stack/register, which may cause a segmentation fault.
- If the executable code has been optimized by the compiler, you may get an unpredictable result, or it may not be possible to move the execution point.

There may be other unexpected issues, such as variable value confusion and abnormal stack information.
