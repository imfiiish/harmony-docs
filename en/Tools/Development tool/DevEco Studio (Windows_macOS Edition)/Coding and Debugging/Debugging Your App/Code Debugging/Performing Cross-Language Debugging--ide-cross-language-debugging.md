---
title: "Performing Cross-Language Debugging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-cross-language-debugging
fileName: ide-cross-language-debugging
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging"
updated: "2026-12-03 06:51:26"
---
# Performing Cross-Language Debugging

DevEco Studio supports cross-language debugging for both C++ and ArkTS, allowing you to debug these two languages simultaneously. The overall operation experience is consistent with single-language debugging, eliminating the need to add breakpoints in the respective languages.

1. Connect DevEco Studio to a device. If the device to connect is a real device, sign your app/atomic service first. For details, see [Signing Your App/Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing).
2. On the menu bar, choose **Run** > **Edit Configurations**, select the module (for example, **entry**) under **Application** in the left pane, select the **Debugger** tab in the right pane, and then set **Debug type** to **Dual (ArkTS/JS + Native)**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/EQYW38eDRZK70EoGmOErYg/en-us_image_0000002821823677.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E04D878E34E1FBF7B0DF6FC2918E3D9EFDC8CBDA08331B84ED992F65F1B79B00)
3. When the code debugging execution reaches the point where ArkTS calls a C++ method, click **Step Into** to navigate to the first line of the corresponding C++ method.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/FFDzSFutTSuaYKy8WDmNfg/en-us_image_0000002793023728.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F402D6B37FD9D20295F5E8F680AE18FFE83B7C40660EA4D021115AA028A106DC)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/EUSisXczTeaU8qrUbKKEZQ/en-us_image_0000002793023724.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=44F33FA09F6B5ECF0848B54537C3E84B5B8F5111BB5411E92AA1F54FC7AC5F5E)
4. After stepping into the C++ code, you can view the C++ call stack in the **Frames** pane. To view the corresponding ArkTS call stack, right-click within the **Frames** pane and check **Show ArkTS Stack Frame**. Clicking any stack entry will then navigate you directly to the corresponding code line.
  DevEco Studio 6.0.0 Beta3 and later support ArkTS variable viewing. Other operations related to variables are not currently supported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/iqpHHN0ARZijyVGdZFL80A/en-us_image_0000002792863766.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEFFC2EC5B90F03C4B69EE3C2380BC0C82B5EBC5AA5B49D892EAA3991AE96175)
5. If there is a breakpoint in the code after the ArkTS call the C++ method, clicking **Resume** will return you to the next ArkTS breakpoint, allowing you to continue debugging the ArkTS code.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/aPk9HjFMTl2e-oEQz1gk6w/en-us_image_0000002821823675.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=60F6035E91DE8430707945617FA772E86261FAA2FBC970A0B8A3985E51D3EA16)
