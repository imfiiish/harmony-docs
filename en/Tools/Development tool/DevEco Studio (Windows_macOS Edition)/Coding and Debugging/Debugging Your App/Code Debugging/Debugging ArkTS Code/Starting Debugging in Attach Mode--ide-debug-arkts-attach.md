---
title: "Starting Debugging in Attach Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-arkts-attach
fileName: ide-debug-arkts-attach
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Debugging ArkTS Code"
updated: "2026-12-03 06:51:45"
---
# Starting Debugging in Attach Mode

You can also attach the debugger to an app that is already running for debugging.

The difference between **Debug** and **Attach Debugger to Process** is that the latter allows you to debug an app/atomic service in running or start an app/atomic service installed on the device for debugging. **Debug** allows you to start and debug an app/atomic service in sequence.

#### Prerequisites

The attached app on the device is running code that matches the local source, with source maps pre-built for debugging.

#### Constraints

The attach operation does not support the following cases:

- There is no source code locally.
- The local bundle name does not match the bundle name of the app to be attached to. If this occurs, the message "The selected process does not match the bundle name of the current project!" will be displayed, but the debugging process will not be blocked.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ZVeQldmaSh6KFQ5UqjM0DQ/en-us_image_0000002821823431.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A00A3DCC45C28097B169689BA49BB9F4E3BBF960977163FE34D31D965F67845)

#### Procedure

1. On the toolbar, select the device to be debugged and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/_bFqiQ_XTaKV5rLX1uut1w/en-us_image_0000002793023490.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=883E04ABBD419C7B8A263A71F1222C4D2CBC5C113CB2ADD9DC13B794C1C4C610) **Attach Debugger to Process**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/kr8D7aG9QdG3U3g12ok7vg/en-us_image_0000002792863520.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA5452ECBDF682085CA29A8490EEB72E89EC05EBDAB870781F4BD8ADA2C31E77)
2. Select the app to be debugged. If the bundle name of the app is different from that of the current project, select **Show all processes**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/CsVb0XP-Reu-nhbybT1RvA/en-us_image_0000002821823437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=28F73F7A0CED1C96EFEB2C7988170AADD01A85A6640F22D5B18D80E6EE75BE2C)
  In general, attach debugging only supports apps signed with a debug certificate. Since DevEco Studio 6.0.2 Beta1, apps on PCs and 2-in-1 devices can also be attached and debugged if they are signed with a release certificate and have been granted the **ohos.permission.kernel.ALLOW_DEBUG** permission.
3. Select the debugger settings to be used, or use the default settings.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/EMFL0WsOQTCDgjRWIW_-kw/en-us_image_0000002821743419.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D26B350CFC7FD038981E5929FEF4085F17F6C06487F814661B360A5E61583F0)
4. Select the debug type. The debug type can be changed only on the **Run/Debug Configurations** page. If you select configured debugger settings, the debug type cannot be changed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/HhvZXtSbRLWWEdiRIJrT0w/en-us_image_0000002793023476.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7634F639E046E6E90E39B79A6FC736CC2B7F9721779BB877AD5BDC6DE0099B06)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/JXDj5K_BQ1-_mINb5kn-Ig/en-us_image_0000002821743421.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA2A5E2CA9841CF09CC2A5E95D299DA0F00434D2F670C877C03B9A8F3E701460)
5. Click **OK** to start debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/xg6toWflR8evTKC0X0Qbtw/en-us_image_0000002821823429.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=581FD7FDED3CB6AEF1C706F66723F5C737F53FD6C2D368A6E36CE3075CBC28E1)
