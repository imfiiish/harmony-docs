---
title: "使用UBSan检测未定义行为"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-ubsan
fileName: ide-hmos-ubsan
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:36:10"
---
# 使用UBSan检测未定义行为

代码中出现未定义行为，最初可能不会产生任何问题，但是随着代码的复杂度提高，未定义行为可能造成程序崩溃或发生错误，检测出根源会变得更加困难。UBSan（Undefined Behavior Sanitizer）可以检测代码中出现的未定义行为，帮助用户清除未定义行为引起的运行时错误。

常见的未定义行为有：

- 除数为零。
- 使用未对齐的指针，或未对齐的引用。
- 浮点数转换导致的溢出。
- 访问空指针。

#### 使用约束

ASan、TSan、UBSan、HWASan不能同时开启，四个只能开启其中一个。

#### 开启UBSan

可通过以下两种方式开启UBSan。

#### 方式一

1. 点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/gq5WUVCrSiWTKVRfTyLJIw/zh-cn_image_0000002791841252.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2AAC0B6FE4F85E3E28982A1C1AB031BAC48BC01816F92A2ED1F5265AAF111EE)按钮，在菜单中点击Application并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/JGpjDdwFSXSE7fKJjqFfBw/zh-cn_image_0000002820721197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=169F2A168F1AEAE5D542C9C56E07A92F582DB9AFF7EA12752007466E2816DAAA)按钮打开配置界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/m_j0tP5aQD-F8OjfE3eunA/zh-cn_image_0000002820681185.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=1279F7BED9EA59EBCB0A99441B652462C707E06A59FD6973043A10E25B17EC10)
2. 在配置界面点击故障分析，勾选未定义行为检测。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/ZQkKRj5JRtWvVyx-JSNmog/zh-cn_image_0000002792001222.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC1668B35CAEA1F53664405D5DF456A6FF6B211AEB7BFE0CAC2BD955B048A5EC)

#### 方式二

1. 修改工程目录下的AppScope/app.json5文件，添加UBSan配置开关。
  ```
   "ubsanEnabled": true
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/9MLwJk8TQYCVtADzBeOT7g/zh-cn_image_0000002792001226.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B903FBC4F7D86A185C4687D454E820DD3E2E9648A2C13427D08F405A01EDFB24)
2. 在需要开启UBSan的模块中，通过添加构建参数开启UBSan检测插桩，在对应模块的模块级build-profile.json5中添加命令参数：
  ```
  "arguments": "-DOHOS_ENABLE_UBSAN=ON"
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/hYZCyVwFTmCOHJI3bNZfug/zh-cn_image_0000002791841248.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=18F4F5F2CFA9459AD8770BA910F0EAC43756826E68E56EFC5E8D1E53DD882141)

#### 使用UBSan

1. 运行或调试当前应用。
2. 当检测出未定义行为时，弹出UBSan log信息，点击信息中的链接即可跳转到未定义行为的代码处。日志中的异常检测类型请参考UBSan异常检测类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/DfFgNdaxT8eBz921sib5SQ/zh-cn_image_0000002791841246.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=53F2F397F4D8A2F429B5DD6178343BAC5B1C6AC7486E24583D1CBAB22262DF57)
