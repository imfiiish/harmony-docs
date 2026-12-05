---
title: "反向调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-reverse
fileName: ide-debug-native-reverse
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:34:23"
---
# 反向调试

针对C/C++开发场景，DevEco Studio在提供基础调试能力的基础上，同时提供反向调试能力，帮助开发者更好地理解代码和更迅速定位问题。

反向调试是指在调试过程中可以回退到历史行和历史断点，查看历史调试信息，包括线程、堆栈和变量信息。支持的调试操作为：

- 进入/退出反向调试模式
- 反向Step Over回退到历史行
- 反向Resume执行到历史断点
- 在程序执行历史的记录点上查看全局、静态、局部变量值

#### 前提条件

在**File > Settings**（macOS为**DevEco Studio > Preferences/Settings**）**> Build,Execution,Deployment > Debugger > C++ Debugger**设置界面，勾选**Enable time travel debug**开启C++反向调试开关。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/Y5fWkBovRsyyWcam8PhiOA/zh-cn_image_0000002792862666.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BF577C8B2988EF6C0F2393EB40EDED4B29CC5B4AFBA1F56653BC499FE940081)

#### 操作步骤

1. 设置断点，进入调试模式。
2. 开启反向调试开关后，在Debugger中会出现反向调试相关按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/KiF-pcq-QEOyRrzQfBBdPw/zh-cn_image_0000002793022630.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F34A9E7E6FB67360364131AAF823503BFB8E9DCF4677A03FBD90CC8D015CFCF)
  需要查看历史调试信息时，点击“Open Time Travel Debug”按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/PWQXRIzDRnqjhiw1ja6QJA/zh-cn_image_0000002821742575.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=34FD3F02B1A7B5A5959FC01D2416FB84405B2ADB4468385FB418BA7567F4713E)进入反向调试模式，您可以在此模式下进行调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/2lKrXNwQSsOkU1K8vBPEbQ/zh-cn_image_0000002793022638.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A668DED6D8C5382AE7EFA8A8CB91BAE8872153E550A89F69C89CE1C1998D58A)
  其中，操作按钮说明如下：
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/TQLQbolBT6uUpZP3FBhW4A/zh-cn_image_0000002821822577.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6584A21C6C4101BCAFBEFF4ABAC907691E55BC72D381AD053A2A1A5C533A85CB)：退出反向调试模式。
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/LR5cjqWwTBy7OjugGjWn0Q/zh-cn_image_0000002821742577.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EE1AE236D2F82019C8BBAFC95A6CE5D65C4B700EFF3E0535C8A2126867EC29D)：切换当前高亮行到下一个历史断点，并显示断点相关信息。
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/yfuVVegqRES6jiOZlXPqZw/zh-cn_image_0000002792862660.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD36DFF2C70C5A5B2F1D697DDEFB9116F072DF669D3627EE5EAF0F5490870578)：切换当前高亮行到上一个历史断点，并显示断点相关信息。
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/tZG5EsLEQUiQEd4mw5XqTA/zh-cn_image_0000002793022632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC874926EA45830F4BB94119BD13BAE826D847847334A6DB6A71E911B6142734)：切换当前高亮行到下一个历史行，并显示历史行相关信息。
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/30Ro1b-5QHStEtit874gfA/zh-cn_image_0000002792862670.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF0712CBBD0CD7E37F94B96E91650B459E43973A36CF8535EA98B201918936EF)：切换当前高亮行到上一个历史行，并显示历史行相关信息。

某些功能在反向调试模式下无法使用，此时会根据您的行为进行对应提示。
