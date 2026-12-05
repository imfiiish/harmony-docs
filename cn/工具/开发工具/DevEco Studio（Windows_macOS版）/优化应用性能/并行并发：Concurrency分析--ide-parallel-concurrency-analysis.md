---
title: "并行并发：Concurrency分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-parallel-concurrency-analysis
fileName: ide-parallel-concurrency-analysis
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能"
updated: "2026-11-28 01:32:36"
---
# 并行并发：Concurrency分析

#### 功能介绍

[任务池（TaskPool）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-taskpool)是为应用程序提供一个多线程的运行环境，降低整体资源的消耗和提高系统的整体性能，且您无需关心线程实例的生命周期。您可以使用任务池API创建后台任务（Task），并对所创建的任务进行如任务执行、任务取消的操作。

DevEco Profiler提供的Concurrency场景分析能力，帮助开发者针对并行并发场景，录制并行并发关键数据，分析Task的生命周期、吞吐量、耗时等性能问题。Concurrency模板支持展示ArkTS异步接口、NAPI异步接口、TaskPool、FFRT并发模型相关信息。

Concurrency模板支持的泳道包括：FFRT、TaskPool、Async NAPI、Async ArkTS、ArkTS Callstack、Callstack、Process。本文介绍FFRT、TaskPool、Async NAPI、Async ArkTS泳道，其他泳道的详细信息请参考对应模板内容。

- ArkTS Callstack、Callstack泳道的介绍请参考基础耗时：Time分析。
- Process泳道的介绍请参考CPU活动分析。

任务分析前，需创建Concurrency分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，或在[会话区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-session)选择**Open File**，导入历史数据。

#### 查看Task统计信息

1. 选择展开某个泳道，可以用options下拉框筛选不同进程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/UyST4Zb3TNC5mPSkZDZ8Mw/zh-cn_image_0000002821823699.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=C62C18D55A96B68E979E8D4594032E24ACC6E5431F6D634D264C01AC3D1B3425)
2. 框选子泳道中某段时间范围，详情区会出现该时段内，泳道对应执行状态下，并行并发任务的统计信息。
3. 点击Task Name的跳转按钮可跳转到对应的Task泳道。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/oWvpp8GUQgWQ7Fi1SPJfpA/zh-cn_image_0000002793023746.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=614A0C41749A56BAE0B66683190B97558FDF7A6BDC734E093ADFA626D58F926B)

#### 查看某一个Task的所有状态

1. 选择展开某个泳道，可以用options下拉框筛选不同进程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/-0QiIlHAShyeOgv-tlRjlw/zh-cn_image_0000002793023742.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=03C8C8C2D230E68D1765E44E0B4C9DC2EA0D7F2031F5C874145FCDA8999CAAAD)
2. 框选子泳道中某段时间范围，可以看到该Task在框选时间范围内的任务状态。
3. 点击Task Name的跳转按钮可跳转到对应线程的泳道，可查看在该Task执行时间范围内，trace文件的打点信息，反映的是线程该时段内的函数执行情况。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/qUoMxSE9QFufTSgKkAuNmw/zh-cn_image_0000002821743687.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=620F6F3E6EE4A625BBF578EAE7FA005FDCDFF433AF07388593E80B1E62B65DB6)
4. 展开**Async ArkTS**泳道，可单独查看ArkTS异步调用任务详情。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/UESkQLGdR3qr6E93NJAzjg/zh-cn_image_0000002793023748.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E7409C176C691DA8C66E00B9E16B978AEB436120DE7A4ADB6BBE329DE211153)
5. 展开**Async NAPI**泳道，单独查看NAPI异步调用任务详情。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/MAGOfDEwR7Wu5h51M_BnDw/zh-cn_image_0000002821823697.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=52D519D47B91FD3EC7114D809A6AA8D1D53B2B747687150EBDB79A06BD76B7B9)

#### 查看Task的某个状态

点击Task子泳道的某个执行节点，**Details**详情区里会出现task在该状态下的详细信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/2PXj2dYcRaWGSlaIDekkZQ/zh-cn_image_0000002821823695.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EC35A280FF924A995691A219AD79ECCCCEB0A1838A6C1EBD8F2D3259994AAC2)
