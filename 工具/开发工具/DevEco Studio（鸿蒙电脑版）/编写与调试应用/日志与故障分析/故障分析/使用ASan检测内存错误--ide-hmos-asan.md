---
title: "使用ASan检测内存错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-asan
fileName: ide-hmos-asan
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:36:04"
---
# 使用ASan检测内存错误

为追求C/C++的极致性能，编译器和OS运行框架不会对内存操作进行安全检测。针对该场景，鸿蒙电脑DevEco Studio集成ASan（Address-Sanitizer）为开发者提供面向C/C++的地址越界检测能力，并通过FaultLog展示错误的堆栈详情及导致错误的代码行。关于ASan的检测原理请参考[ASan检测原理](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section159561141247)。

#### 使用约束

- 如果应用内的任一模块开启ASan，那么entry模块需同时开启ASan。如果entry模块未开启ASan，该应用在启动时将闪退，出现CPP Crash报错。
- ASan、TSan、UBSan、HWASan不能同时开启，只能开启其中一个。

#### 开启ASan

可通过以下两种方式开启ASan。

#### 方式一

1. 点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/tdDybv-6R2WSBEgdothxUg/zh-cn_image_0000002791841154.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=377973F19FD152F3CD7F10861D6A6D916A7A5789CBB2EF4369160901DFEE3AE0)按钮，在菜单中点击Application并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/KESXRQKCQ4-COLBdYXfsYw/zh-cn_image_0000002792001130.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=70127D4466BE72E1588D650E434F684D11F4FEFC0D6AF46FE6D6001536EEBAE8)按钮打开配置界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/XKi_2aqvQA6aL3CQQpDOKg/zh-cn_image_0000002820721095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C2F4BDD9028D1D9475336A20A556A207F5317D4B40963A096F73E6E28A3E728)
2. 在配置界面点击故障分析，勾选地址越界检测。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/asSD8ZD_R0-MlXWI6VaM8Q/zh-cn_image_0000002820721097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D9F9CE14CD45092ECF18F31ED4E64D90F2F528523173E63652BFB2ED31C174A)
3. 如果有引用本地library，需在library模块的build-profile.json5文件中，配置arguments字段值为“-DOHOS_ENABLE_ASAN=ON”，表示以ASan模式编译so文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/yFCqMWntQi2Xc5WxOr_Vdw/zh-cn_image_0000002820681089.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A22240B91F4EB7EEA9846C7DD66737B247099A24F5C81451D07592F6726F7EE)

#### 方式二

1. 修改工程目录下AppScope/app.json5，添加ASan配置开关。
  ```
   "asanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/GDtD6dtDSOi_Yd0ZBxsOdw/zh-cn_image_0000002791841156.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E0343077E259975A69B5AF21004D0B692B31ACC7166BF3F15D38981E5B5857C)
2. 设置模块级构建ASan插桩。
  在需要开启ASan的模块中，通过添加构建参数开启ASan检测插桩，在对应模块的模块级build-profile.json5中添加命令参数：
  ```
  "arguments": "-DOHOS_ENABLE_ASAN=ON"
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/ESYfMC_QQ0aQsZNHAQ1okQ/zh-cn_image_0000002820681091.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFD3DE85FFFF7063A777A21A158795A4288D8EED9E63B362169C9499BE64C180)
  该参数未配置不会报错，但是除包含malloc和free函数等少数内存错误外，出现其他需要插桩检测的内存错误时，ASan无法检测到错误。

#### 配置参数（可选）

ASAN_OPTIONS用于在运行时配置ASan的行为，包括设置检测级别、输出格式、内存错误报告的详细程度等。ASAN_OPTIONS支持在app.json5中配置，也支持在运行/调试配置中配置。app.json5的优先级更高，即两种方式都配置后，以app.json5中的配置为准。关于ASAN_OPTIONS的配置方式和常用参数请参考[配置参数](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-asan-detection#section1496994494018)。

#### 使用ASan

1. 运行或调试当前应用。
2. 当程序出现内存错误时，弹出ASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。日志中各字段的说明请参考ASan日志规格，异常检测类型请参考ASan异常检测类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/qmc9W4lWTwWGoWlOMXumlA/zh-cn_image_0000002792001128.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2F0E96DD77C5C605924EEAF106250F7CE039FE31F4BC2BE2F19B9BCF839491B)
