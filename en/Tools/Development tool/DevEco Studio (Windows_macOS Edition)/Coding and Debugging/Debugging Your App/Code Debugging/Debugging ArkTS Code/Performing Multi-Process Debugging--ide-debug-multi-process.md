---
title: "Performing Multi-Process Debugging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-multi-process
fileName: ide-debug-multi-process
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Debugging ArkTS Code"
updated: "2026-12-03 06:51:48"
---
# Performing Multi-Process Debugging

On some devices, a UIAbility can run and be debugged as an independent process. For details, see [Dynamic Specification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/isolation-process-development-guideline#dynamic-specification). The following describes how to debug a UIAbility.

#### Configuration Before Building Your App

1. Create an ability that inherits **AbilityStage**, which will serve as the entry point for the independent process.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/QtO9JFKvTTKat_8z-Os_UQ/en-us_image_0000002821742625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B552F9C16DE4513BFB68FB3923C3ABD79CD24F9C3DF015C0C6EEA3A3406BD902)
2. Right-click the **ets** directory and create any additional UIAbilities that need to be started as independent processes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/hkwIUrw0S167-l_F8CFiMA/en-us_image_0000002792862712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=584E43A3BD58D750077D9FD9D79071CA2A631F7FE64810A2CC62E3ABA4F6657B)
3. Modify the **module.json5** configuration file and add the independent process entry and the **isolationProcess** configuration item.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/lbNHu-P2QKCer0pC_PqMoQ/en-us_image_0000002793022676.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C692F237C295F6D1DDC075098091A96DCF133782B7F5A5169CA008B5B0ABBC35)

#### Debugging Code

1. Write the code for redirecting to the UIAbility.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/-mGEBrz3QYuCAO-PKLZtIg/en-us_image_0000002821742619.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E55AE45D6F8CD88E7B829AE921136FD95F6D1A7364C8545D18640CFD654052F)
2. Set a breakpoint in the UIAbility or at the entry of the independent process, and start debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/tdcog0zBQkuH4b82Xqobbg/en-us_image_0000002793022682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=9745622FA721ACCB972D5C4F2734A7801D0255F4F456A678F36741DA3CCC20B4)
  When you navigate to a UIAbility that is started as an independent process, a new debugging session window will be launched.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/cnBELJ9TSjSmDwQt6s9Uuw/en-us_image_0000002821822615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=709928C4B41EFD056A443000518281CC6ED773D838B7CEB0CA9252D56B74AC43)
