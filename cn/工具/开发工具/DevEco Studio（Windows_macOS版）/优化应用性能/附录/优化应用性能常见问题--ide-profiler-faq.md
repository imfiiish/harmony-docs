---
title: "优化应用性能常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-faq
fileName: ide-profiler-faq
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能 > 附录"
updated: "2026-11-28 01:33:14"
---
# 优化应用性能常见问题

#### Native Leaks泳道录制捕获的泄露数据减少或丢失

**问题现象**

应用生命周期中，使用Allocation模板在当前会话录制ArkTS Snapshot泳道后，未重启应用在后续会话直接录制Native Leaks泳道，可能会导致捕获的泄露数据减少或丢失问题。

**解决措施**

录制ArkTS Snapshot泳道后，需重启应用，再录制Native Leaks泳道。

#### Allocation模板录制时，仅能录制Memory泳道数据，重启应用后应用的进程号不变

**问题现象**

使用Allocation模板录制时，单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/8rqQadvATMyb6UDmBMHPcg/zh-cn_image_0000002824684387.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CB1AF3927A6DB7B3EC4C8857E88946A71F5913A55E72A350510DC9C572FA08F)开启启动模式后，单击任务窗口左上角的 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/1FNnZsRqTCeBabXYcCKQgw/zh-cn_image_0000002796204356.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=50F38E5E489BF59A2E846B2B580D74424CD2B2CBC372DC4E0ECBFC2D4B19D6B2)或左侧的任务列表中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/U2L71PEeSZqfC_6C7xjQsA/zh-cn_image_0000002796044412.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0A074D02E1D95539EA30EACFB864282B9A6573CCB1D43127FC5047599B980D3)，启动录制。当前仅能录制Memory泳道数据，不录制其它泳道数据；以及重启应用后，应用的进程号不变。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/1kH-POK2RdutkYv1lFAJ2A/zh-cn_image_0000002824564397.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DFA0C6FEAD46AB16F0FD1120316D7F39E6E9DB5EE99C54C248B6D1F9F191206)

**可能原因**

启动录制时，应用会先退出[快启启动](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-hypersnapmanager)，再按常规方式启动，此时可正常抓取数据。当前启动录制时，应用未能退出快启模式，导致数据抓取失败。

**解决措施**

重启手机，或卸载并重新安装应用。

完成上述操作后，DevEco Profiler能够识别当前为录制数据场景，启动录制时，应用会退出快启启动（表现为每次启动应用后进程号发生改变），随后即可正常录制数据。
