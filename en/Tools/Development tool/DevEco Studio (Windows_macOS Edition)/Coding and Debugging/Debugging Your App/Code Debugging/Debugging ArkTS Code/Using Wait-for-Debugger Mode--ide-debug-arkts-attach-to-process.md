---
title: "Using Wait-for-Debugger Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-arkts-attach-to-process
fileName: ide-debug-arkts-attach-to-process
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Debugging ArkTS Code"
updated: "2026-12-03 06:51:45"
---
# Using Wait-for-Debugger Mode

You can set an app to **Wait for Debugger**. This way, you can quickly start debugging by launching the app.

- Starting a debugging session will cancel the current wait-for-debugger mode.
- Before setting the wait-for-debugger mode, you need to install the target app on a device.

#### Procedure

1. Select the device to be debugged and choose **Run** > **Attach to Process by Name**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/YOWjRmdVTny7lG2UFOKPPA/en-us_image_0000002821743883.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=744826D104C6A45FAA0DCD8993F65257EACA98B451EDE844DFA707222751880D)
2. Select the target app (the current project is selected by default), configure **Debug Type**, and click **Attach**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/LzMyA-K3TWOwZWbmmeaRTA/en-us_image_0000002821823887.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=499733B781DEF31F227933DC227E602369DA951F824A62A347A6DBD4C4720C44)
  A waiting progress bar is displayed at the bottom, and it will remain in a waiting state until the app is launched. You can cancel it by clicking the Cancel button on the right side of the progress bar.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/DCj5bVUQSlmqBYK7hwb2Xg/en-us_image_0000002792863980.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B96FC549D30C6251ED4CE490F5BA2EE699FFF67FB47D152CBA96E9BE118763A6)
3. Start the app on the device to start debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/tr3ObTQLQGucJqxNd234Pg/en-us_image_0000002793023942.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D76B63C72C55B6EC7526E8E4E561D39911A3E4EFBDF031A8338729416C3FBB83)
