---
title: "使用ASan检测内存错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-asan
fileName: ide-asan
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:34:01"
---
# 使用ASan检测内存错误

为追求C/C++的极致性能，编译器和OS(Windows/Linux/Mac)运行框架不会对内存操作进行安全检测。针对该场景，DevEco Studio集成ASan（Address-Sanitizer）为开发者提供面向C/C++的地址越界检测能力，并通过FaultLog展示错误的堆栈详情及导致错误的代码行。关于ASan的检测原理请参考[ASan检测原理](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section159561141247)。

#### 使用约束

- 如果应用内的任一模块开启ASan，那么entry模块需同时开启ASan。如果entry模块未开启ASan，该应用在启动时将闪退，出现CPP Crash报错。
- ASan、TSan、UBSan、HWASan不能同时开启，只能开启其中一个。

#### 开启ASan

可通过以下两种方式开启ASan。

#### 方式一

1. 点击**Run > Edit Configurations >****Diagnostics**，勾选**Address Sanitizer**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/LeMZKiWvTM-xkGIlIkKBcQ/zh-cn_image_0000002821823221.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A25DA0116A1019722B6769CC5F24E093F4BBCCB948D53B6CB4C7E5737F32C03C)
2. 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_ASAN=ON”，表示以ASan模式编译so文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/IppdRmhfSR6PL_2sUx1gWg/zh-cn_image_0000002793023276.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD402B23139A7451A39B3F99509023B5CE07E31A7AB2F9120701800BC55E83D8)

#### 方式二

1. 修改工程目录下AppScope/app.json5，添加ASan配置开关。
  ```
   "asanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/u6atWykYQ1y6kXnHKgX0ww/zh-cn_image_0000002792863318.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=30C13E101756D8B70EA1C774B507A3B9F0AE1EF45A7ECDA70742CE03388EB7B5)
2. 设置模块级构建ASan插桩。
  在需要开启ASan的模块中，通过添加构建参数开启ASan检测插桩，在对应模块的模块级build-profile.json5中添加命令参数：
  ```
  "arguments": "-DOHOS_ENABLE_ASAN=ON"
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/q9RPM8DoSfGoOFW7dpcDZQ/zh-cn_image_0000002793023280.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=53A446B20BDE1538D765BE6FF85FBF606783AE55F7D3D98F043FA10DF33E0756)
  该参数未配置不会报错，但是除包含malloc和free函数等少数内存错误外，出现其他需要插桩检测的内存错误时，ASan无法检测到错误。

#### 配置参数（可选）

ASAN_OPTIONS用于在运行时配置ASan的行为，包括设置检测级别、输出格式、内存错误报告的详细程度等。ASAN_OPTIONS支持在app.json5中配置，也支持在Run/Debug Configurations中配置。app.json5的优先级更高，即两种方式都配置后，以app.json5中的配置为准。关于ASAN_OPTIONS的配置方式和常用参数请参考[配置参数](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-asan-detection#section1496994494018)。

#### 使用ASan

1. 运行或调试当前应用。
2. 当程序出现内存错误时，弹出ASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。日志中各字段的说明请参考[ASan日志规格](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/address-sanitizer-guidelines#asan日志规格)，异常检测类型请参考[ASan异常检测类型](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-asan-detection#section12508111110451)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/eTWXZ58hS8eTxx3LWX3FaA/zh-cn_image_0000002821743223.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F2D83854C04C07D7817C38073DFEAD905A81ACC5385509F9B9006DD474E9C69)
