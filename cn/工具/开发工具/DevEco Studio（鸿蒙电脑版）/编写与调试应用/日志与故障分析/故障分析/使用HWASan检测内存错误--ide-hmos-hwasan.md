---
title: "使用HWASan检测内存错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hwasan
fileName: ide-hmos-hwasan
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:36:08"
---
# 使用HWASan检测内存错误

HWASan（Hardware-Assisted Address Sanitizer）是一款类似于[ASan](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-asan)的内存错误检测工具。与ASan相比，HWASan使用的内存减少很多，因而更适合用于整个系统的清理。关于HWASan的检测原理请参考[HWASan检测原理](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section187526511146)。

在适配过程中，若遇到应用崩溃等问题，可参考[适配常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-address-sanitizer-faq)。

#### 使用约束

- HWASan检测仅适用于AArch64架构的硬件。
- ASan、TSan、UBSan、HWASan不能同时开启，四个只能开启其中一个。

#### 开启HWASan

#### 方式一

1. 点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/Bq7f1sQ2SB2JvDpFdmNhPQ/zh-cn_image_0000002791841126.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7534BCAD81CF4EA0FFD3BC73047701A9243180F266077405305A01C83D5BDBC)按钮，在菜单中点击Application并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/Q3arm1EVStyFMVJB8nLV8A/zh-cn_image_0000002792001098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=59449A2436C16CC830EFB5E92A91FFA05C8C97E2AE8A06501F238B21FFEACFD0)按钮打开配置界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/SAy8us4NRfiSprCQ98lzEg/zh-cn_image_0000002791841124.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=31F8F8790D2EED3C37FEA65E462EAE1A4CAD5FF4DA7FF9E0203771D9399E9A23)
2. 在配置界面点击故障分析，勾选硬件辅助地址检测。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/IsggCNryS9iUCuaLunYaZA/zh-cn_image_0000002791841128.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B96D130EEE9761235ACD9C375A9B45A9A38146EF5D9A6DFFEC574545C0C369F)

#### 方式二

1. 修改工程目录下的AppScope/app.json5文件，添加HWASan配置开关。
  ```
  "hwasanEnabled": true
  ```
2. 在需要开启HWASan的模块级build-profile.json5中，添加构建参数开启HWASan检测插桩。
  ```
  "buildOption": {
    "externalNativeOptions": {
      "arguments": ["-DOHOS_ENABLE_HWASAN=ON"]
    }
  }
  ```

#### 使用HWASan

1. 运行或调试当前应用。
2. 当程序出现内存错误时，弹出HWASan log信息，点击信息中的链接即可跳转至引起内存错误的代码处。日志中各字段的说明请参考HWASan日志规格，异常检测类型请参考HWASan异常检测类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/cswb1NpPR_qzDC4s5zZjag/zh-cn_image_0000002820681057.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C031A7EA75892BD38D6ECD914CB165158EF5663833522ED80261E61BD0E77DA9)
