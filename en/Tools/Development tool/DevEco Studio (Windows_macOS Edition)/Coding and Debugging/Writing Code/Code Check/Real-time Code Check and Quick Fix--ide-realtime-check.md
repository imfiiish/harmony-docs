---
title: "Real-time Code Check and Quick Fix"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-realtime-check
fileName: ide-realtime-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check"
updated: "2026-12-03 06:51:14"
---
# Real-time Code Check and Quick Fix

#### Real-time Code Check

The editor analyzes your code in real time and highlights any problematic code it detects based on the severity level. If you hover over the highlighted code, the detailed error information will appear.

Since DevEco Studio 4.0 Release, the editor also analyzes your ArkTS code on the fly for performance issues when **compileSdkVersion** is greater than or equal to 10.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/yeiqUbWwQwaHPJHuY4qb-Q/en-us_image_0000002792863074.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=6173DC66541F1FC8482E285779B84A17FF7E1832E7AC10E786C6FB852AB9A2B9)

If the value of **compileSdkVersion** is greater than or equal to 10 and the value of **arkTSVersion** is greater than or equal to 1.1 (default), ArkTS strict type checking can be conducted in real time.

For C/C++ code, you can use the built-in or custom Clang-Tidy for real-time code inspection. Before inspection, you need to configure the options. For details, see [Clang-Tidy Code Inspection (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-clang-tidy).

#### Quick Fix

The Quick Fix feature in DevEco Studio helps you quickly fix detected issues with ArkTS and C++ code.

**View issues**: Press the **Shift** key twice to open the search window. In the search field, enter **problems** to access the issue list. Double-clicking an issue displays the source code location and cause of the issue.

**Quick fix**: When an issue is highlighted, move the cursor over it, and a popup will appear to provide the issue description and suggested quick-fix solutions; click **More actions** to view more quick-fix suggestions. Alternatively, when a light bulb icon appears on the page, you can click the icon and implement quick fixes based on the suggestions provided.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/GxPSgwO_SQuRbcmxhuueWA/en-us_image_0000002821742983.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF4BA641E1EF2637754FB854E18C421A3CE4E5FED4FE796620B594F619ADABA5)

Examples

The following describes how to use Quick Fix for C++ code.

- Place the caret at the condition of the problematic switch statement, click the light bulb, and select Create missing switch cases from the drop-down list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/PEE-oRJiSjeCCRVaA4oLZQ/en-us_image_0000002821822987.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C30D06ECE69B656C1120F0EBE734A5F79CE485CDF957243A0FC0EF0B120FBB8)
- Place the caret at the constructor name, click the light bulb, and select Create new constructor 'xxx' from the drop-down list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/LELfUAbvScy-NPY1k5x7iw/en-us_image_0000002793023036.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=75985A0DAFDACAC5B3515ADB93CF01108890D8384C14AE85CBBEC88351BF128B)
