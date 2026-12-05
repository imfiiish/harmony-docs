---
title: "Performing Reverse Debugging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-reverse
fileName: ide-debug-native-reverse
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:47"
---
# Performing Reverse Debugging

In addition to basic debugging capabilities, DevEco Studio provides reverse debugging to help you better understand code and quickly locate faults in C/C++ development.

Reverse debugging, also called time travel debugging, allows you to roll back to historical lines and breakpoints during debugging to view historical debugging information of threads, stacks, and variables. DevEco Studio supports the following debugging operations:

- Enter/Exit the reverse debugging mode.
- Reversely step over to a historical line.
- Reversely resume execution to a historical breakpoint.
- View the values of global, static, and local variables at the record points of the app execution history.

#### Prerequisites

Before you start reverse debugging, ensure that reverse debugging is enabled as follows: choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Build,Execution,Deployment** > **Debugger** > **C++ Debugger**, and select **Enable time travel debug**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/RCTpfKo2R9y-rMCd9hU7rw/en-us_image_0000002792862666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=54CB07A4A21C5ADAEE41B895D8B3F13D9FA4CB42461A7329F5499B7873FCA229)

#### Procedure

1. Set breakpoints and enter the debugging mode.
2. Click the reverse debugging buttons in **Debugger** to perform reverse debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/nkOoIScwQfOrRRLiSqwUfg/en-us_image_0000002793022630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=163C42F563CE80711BF190D0584B5662059E4C82D00F26F296A7BBC7B5C14479)
  To view historical debugging information, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/ZKQMlvfMQ6yg40wyAwgv3Q/en-us_image_0000002821742575.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=246B0C3B82CA43A824AC16533D6395358644B4BBCFC70CD1257E43F8567D1C03) **Open Time Travel Debug** to enter the reverse debugging mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/XSsV_n5HQSeet3hbPTDVFg/en-us_image_0000002793022638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=303B0E16B7E449B76A43A3AB196A8270E7C24425C8279B0B6DC418E76AA5EFF3)
  You can use:
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/BdX3KPfNSlq5Ii_8C6U6cA/en-us_image_0000002821822577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF5E6CA4F68EBA5299F52D2AE45CA99E5A4214FAEF134B167F8B9D29121B978B) to exit the reverse debugging mode.
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/GNucbmpqQ96VWsnSlKmTZQ/en-us_image_0000002821742577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1F6BA8690A2AED2B2A593195CEC1865157CDDB68AC502E97F6B73FBEFB2946C) to go to the next historical breakpoint from the current highlighted line and display the breakpoint information.
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/AyqppHNbQdiBv8Wg4VGtjw/en-us_image_0000002792862660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7FF82926F45CB19F02368718820D3780C843712669D66E95BCF35B111A78B27) to go to the previous historical breakpoint from the current highlighted line and display the breakpoint information.
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/Itl7G3-0TMeW_wfNic2z4Q/en-us_image_0000002793022632.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDADF378B3E9F755F6D67B99DEC9F8514C78C1DDEFEB774D25A3E6146E0A8254) to go to the next historical line from the current highlighted line and display the code information.
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/cKIVazkxS0a6-w4TSsiHtg/en-us_image_0000002792862670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E805C8E405E6EFA930ADB5F93D0E75D741695978C2AD30ED2871AD64EE01EFC2) to go to the previous historical line from the current highlighted line and display the code information.

For the features that cannot be used in reverse debugging mode, a message will be displayed based on your behavior.
