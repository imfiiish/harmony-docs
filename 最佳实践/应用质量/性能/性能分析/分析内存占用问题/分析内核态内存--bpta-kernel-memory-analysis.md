---
title: "分析内核态内存"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-kernel-memory-analysis
fileName: bpta-kernel-memory-analysis
lang: cn
section: "最佳实践 > 应用质量 > 性能 > 性能分析 > 分析内存占用问题"
updated: "2026-11-30 08:03:06"
---
# 分析内核态内存

**DevEco 工具堆内存抓栈功能说明**

DevEco Studio Profiler插件Allocation模板可以帮助用户分析堆内存分配、释放的信息，memory mapping信息，调用栈信息。

#### 操作步骤

1. 打开IDE后，选择Profiler。
2. 点击Allocation选项。
3. 点击Create Session创建录制会话。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/b3wwxt-bRgq-2t5yAcKDAw/zh-cn_image_0000002370565340.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=013C39F8DED81E7777057985E13F1C9113784A304F72D0A7EA88CCF3E7B6ECA5)
4. 在筛选中勾选Memory。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/2RxKz0heQ5eXuMR3D39uNg/zh-cn_image_0000002404125005.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=1932E0C71EE2F132D5ABFDFA1BF7F197E830736927E328FCD12E00BAFF3AA9FE)
5. 点击按钮开始抓栈。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/8s9XNFnBRTiD5TECbcXS2w/zh-cn_image_0000002370405452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=A68264DB90F7380826E64690F9F11B3F1B4A185BA65C576CEFE0EB23DA1D89C3)
6. 录制完成后点击录制的结果，分析Memory中各内存的增长趋势。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/RSxEq-P-SOKzDfEHOtNNBQ/zh-cn_image_0000002404045177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=19AFCC8F471026692679962E0935BB1ACB3AC2BF2803A18260B34DA0F26D9911)

#### 内存类型说明

- FilePage Other：应用使用的ashmem（Anonymous Shared Memory，匿名共享内存）；
- GL：应用使用的GPU内存；
- Graph：应用使用的ION（内核内存管理器）内存。

如果这类内存发生增长，往往会导致卡死、花屏等较严重的问题，遇到这类问题，需要尽快修复，具体分析方法见[内存泄漏分析方法](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-leak-way#section728319329442)中的ashmem、ION内存泄漏分析方法。
