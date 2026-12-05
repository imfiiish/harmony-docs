---
title: "GPU活动分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-gpu
fileName: ide-profiler-gpu
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能"
updated: "2026-11-28 01:32:37"
---
# GPU活动分析

#### 功能介绍

从DevEco Studio 6.0.0 Beta3版本开始，DevEco Profiler提供GPU模板展示不同GPU硬件模块利用率的详细信息，这些信息可用于识别GPU利用率低、执行图形和计算工作负载性能瓶颈的根本原因。

GPU模板支持的泳道包括：Counters、ArkTS Callstack、Callstack、CPU Core、Process。本文介绍Counters泳道，其他泳道的详细信息请参考对应模板内容。

- ArkTS Callstack、Callstack泳道的介绍请参考基础耗时：Time分析。
- CPU Core、Process泳道的介绍请参考CPU活动分析。

#### 约束与限制

- 该功能仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。
- 仅支持Phone设备。

#### 操作步骤

1. 创建GPU分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)。
  GPU分析任务支持在录制前单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/0LVVPNKcQY6nHJCnfKKbdw/zh-cn_image_0000002792862856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=B82B1B7C0B6DAF4125B2D14EA66BBC65358F5EACAEF33E368230E0D210FA7D39)指定要录制的泳道。单击工具控制栏中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/6zVVCx9aQYaiZkFfGfhdcg/zh-cn_image_0000002821742765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABA77463194075BB67996217344624701DEAD4916B3B96FA4D7865605FE422F7)按钮，可以设置采样时间间隔（Sampling Interval），可设置范围为1ms~1000ms，默认为10ms。
2. **Counters**泳道显示当前设备GPU的使用率。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/u5TR4qPOTPCfxLgnI3GLiA/zh-cn_image_0000002821822767.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCA4E1A8A524B2939375159EA5C4EFE333377671703A0DCAD69BAC1120E2991E)
3. 将**Counters**泳道展开，**子泳道**显示GPU各项活动信息，包括counters_gather、GPU执行命令的频率、GPU执行命令的持续时间等。除counters_gather外，其他子泳道信息可参考[GPU Counters](https://developer.huawei.com/consumer/cn/doc/Tools-Guides/gpu-counters-0000001886127538)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/-DAtY8ZoQuupDCuJ50FSaA/zh-cn_image_0000002821742767.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE5AA1C90892B3CE5682EC3D7073765E255D42BA0B88E88ADD61F12559FC70A9)
4. **counters_gather**子泳道显示线程对各CPU核心的占用情况。单击运行状态的时间片段，显示线程在该时间片段的起始时间、持续时长、运行状态、频率、线程优先级、所属进程、所属线程、上一运行状态、下一运行状态，并且支持跳转到上个或者下个线程运行状态。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/9gmyb3jATN6hK2trTmlXZw/zh-cn_image_0000002792862860.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=064329C5AF93792AFDB3FCBD07973FF57CB1FCBAC3EA45D668A55A51EF41B2EA)
5. 框选**counters_gather**子泳道，可查看此时间段内的统计信息，包括线程状态统计信息、CPU单线程使用情况、线程中的中载重载数据统计。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/UnYvvjXmTViZy31BZi70Fg/zh-cn_image_0000002792862862.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBCF3AD9BCB4078716A78FFA1B738A897DA7199E4B162CBCD3CF584667F442B5)
