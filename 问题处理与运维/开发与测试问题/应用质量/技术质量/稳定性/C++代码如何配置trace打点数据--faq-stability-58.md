---
title: "C++代码如何配置trace打点数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-stability-58
fileName: faq-stability-58
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 稳定性"
updated: "2026-10-27 03:20:09"
---
# C++代码如何配置trace打点数据

#### 问题现象

在C/C++项目开发过程中，如何配置trace打点数据？具体包括如何使用同步跟踪打点接口和异步跟踪打点接口标记耗时任务，以及如何通过hitrace命令行工具或Profiler工具查看打点信息。

#### 背景知识

开发者可以在代码中调用HiTraceMeter接口进行trace打点，然后使用[hitrace命令行工具](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hitrace)获取程序运行时产生的打点信息，从而了解程序运行的进程、线程、时间戳、cpu等信息，以帮助开发者进行问题分析和性能调优等活动。

HiTraceMeter提供ArkTS和C/C++两种接口，开发者可根据实际开发语言选择合适的接口。

- 使用HiTraceMeter跟踪性能（ArkTS）
- 使用HiTraceMeter跟踪性能（C/C++）

#### 解决方案

OH_HiTrace_StartTraceEx用于标记一个同步跟踪耗时任务的开始。同步跟踪打点接口OH_HiTrace_StartTraceEx和OH_HiTrace_FinishTraceEx必须配对使用。

OH_HiTrace_StartAsyncTraceEx标记一个异步跟踪耗时任务的开始。用于在异步操作前调用进行开始打点，异步跟踪开始和结束数据由于不是顺序发生的，所以解析时需要通过一个唯一的taskId进行识别。必须和OH_HiTrace_FinishAsyncTraceEx配对使用，参数name和taskId相同的开始与结束打点相匹配，构成一个异步跟踪耗时任务。

- OH_HiTrace_StartTraceEx和OH_HiTrace_FinishTraceEx配套使用，要用cpu insight才能看到trace信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/2X-Qyp1zTP2lP_PSmEu6Kg/zh-cn_image_0000002677871739.png?HW-CC-KV=V1&HW-CC-Date=20261205T121407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5D8E814B6028682AD645E05FAB07093ABA8ACAC27BDEB625F51DD8CC314EA47)
- OH_HiTrace_StartAsyncTraceEx和OH_HiTrace_FinishAsyncTraceEx配套使用，Time insight和cpu insight都可以看到trace信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/y9iCQ5-7StivPmm4_D8zZw/zh-cn_image_0000002677872197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F6A53D35BFAE6CBB2DB92A4E88DB0C2DB64AB7BE830DCB5D0827C45A1D3ED0D)
- 如果是配合ArkTS/HarmonyOS排查函数耗时，用OH_HiTrace_StartAsyncTraceEx和OH_HiTrace_FinishAsyncTraceEx进行打点，然后使用Profiler的Time insight模板就可以看到。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/wkG7qkhKRfuEiK3SjyFz5g/zh-cn_image_0000002647792546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A71B4983C4AA978C8B2739CBC37A8E0F593265ADA519B14DAAEC945CD58772A)
- 运行hitrace打点，要在这里添加libhitrace_ndk.z.so。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/ZD6vf8NYTzekAobz2Dqfcw/zh-cn_image_0000002647792624.png?HW-CC-KV=V1&HW-CC-Date=20261205T121407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A81EB7FA210E704E8363DC690B7229BDCE7C228A7BEE378139C36369BF7F061F)

#### 常见FAQ

Q：通过OH_HiTrace_StartAsyncTraceEx、OH_HiTrace_FinishAsyncTraceEx等接口打点后，在Time Profile中看不到User trace信息怎么办？

A：建议通过IDE中抓取Time/CPU的Profiler trace信息来显示打点信息。若仍无法看到，请升级IDE版本到26.0.0 beta1版本后再尝试。
