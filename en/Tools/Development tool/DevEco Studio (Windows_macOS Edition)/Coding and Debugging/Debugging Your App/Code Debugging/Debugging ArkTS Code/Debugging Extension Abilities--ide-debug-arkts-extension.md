---
title: "Debugging Extension Abilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-arkts-extension
fileName: ide-debug-arkts-extension
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Debugging ArkTS Code"
updated: "2026-12-03 06:51:47"
---
# Debugging Extension Abilities

You can debug the [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) lifecycle functions in either of the following ways:

- Debug the app in wait-for-debugger mode.
- Specify the currently running or being debugged ability as an ExtensionAbility by modifying the run/debug configuration.

#### Debugging the App at Startup

1. Debug the project as instructed in [Debugging an App at Startup](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-arkts-attach-to-process).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/VL4RIX3SSzmFBNBbKTZvag/en-us_image_0000002821743603.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D7882040240D99A15E5A4B958B86371C67EC706524A741F19501132B4B0F14A)
2. Set breakpoints in the lifecycle of the ExtensionAbility.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/6Z2UjxMuREeVLzoxnYytGg/en-us_image_0000002792863698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C15483008A4D2971136FD2A15CD6883B8DCCC5411AD954C388655D38CB9CA34)
3. Wait for the ExtensionAbility lifecycle function code to be called to hit the breakpoints.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/i7AIZtlrR-20_nks221vww/en-us_image_0000002792863696.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADC05E1097EDDDF3EFBCD8CBF847F2B45F7F312F8242CE8E8F3ACB49B83A9FAE)

#### Modifying the Run Configuration

1. In the **Run/Debug Configurations** window, set **Launch Options** to **Specified Ability**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/tL0guQzlSgujjBT7qZBG5g/en-us_image_0000002821743609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C783CA19B7B3C20BCF97DB9B2C89527FA1B8224F1C210D8F3025E35C730DF985)
2. Select the ExtensionAbility you want to debug.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/sqHN8pXiSCa5p4G-w9vAPw/en-us_image_0000002821743607.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=28369D1B2714C1E797CAE8C3F6E2FC0C1AE4819CF3630095D81E428484CFE0BD)
3. Click **OK** to save the configuration and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/wtP69uMfSuaz5Ul78l6cMw/en-us_image_0000002792863706.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1821892D22A23ADD1D516C3BA535CDB3958484C61EE8B5E87C66D7A326E87782) to start debugging. This will hit the lifecycle function breakpoints in the ExtensionAbility.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/m-Mr5pKmTimJqbheQfgSJA/en-us_image_0000002792863702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE6B967EDAC8C534ED21855BD0F1864E325DB3F6256D883075897D6365C45F44)
