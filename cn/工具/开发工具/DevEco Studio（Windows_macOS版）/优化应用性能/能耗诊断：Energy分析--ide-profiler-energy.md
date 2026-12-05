---
title: "能耗诊断：Energy分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-energy
fileName: ide-profiler-energy
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能"
updated: "2026-11-28 01:32:34"
---
# 能耗诊断：Energy分析

#### 功能介绍

从DevEco Studio 5.1.0 Release版本开始，DevEco Profiler提供Energy模板，帮助用户在应用运行过程中查看能耗信息，包括不同器件的能耗、整机温度以及能耗异常帧，从而方便用户对能耗问题进行调优。

Energy模板支持的泳道包括：Energy Anomaly、Temperature、Energy、Frame、ArkTS Callstack、Callstack、CPU Core、Process。本文介绍Energy Anomaly、Temperature、Energy泳道，其他泳道的详细信息请参考对应模板内容。

- Frame泳道的介绍请参考Frame分析。
- ArkTS Callstack、Callstack泳道的介绍请参考基础耗时：Time分析。
- CPU Core、Process泳道的介绍请参考CPU活动分析。

- TV设备暂不支持使用Energy模板进行应用性能分析。
- 任务分析前，需创建Energy分析任务并录制相关数据，操作方法可参考性能问题定位：深度录制，或在会话区选择Open File，导入历史数据。

#### 定位能耗问题

录制结束等待处理数据完成。默认包含Energy Anomaly、Temperature以及Energy三条能耗相关泳道。

**Energy Anomaly泳道**

用于展示能耗相关的异常帧信息。该泳道暂不支持在Wearable设备和2in1设备上进行应用性能分析。其中，从26.0.0版本开始，不支持2in1设备。

- 将鼠标悬浮于泳道上，可以查看空跑的渲染帧数（RS Empty Run）、不能正常调用动态系统合成器（DSS）合成而直接使用GPU进行渲染导致能耗恶化的帧的次数（GPU Consumption）、UI空跑次数（UI Empty Run）、CPU高负载异常次数（High CPU Load）。下方Details区域，可以看到所选范围内的能耗异常类型、开始时间、结束时间、能耗异常信息、能耗异常原因、能耗异常数量。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/jqZve5gJT1WQtway8MkBMg/zh-cn_image_0000002821742755.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=658E516E6E96E51BEE156CB40165431C95E1128C5806EDE67DAFD76E09EFEF99)

- 点击对应的异常类型数据（RS Empty Run、UI Empty Run、GPU Consumption），右侧More区域展示该异常帧信息，包括VSyncId、帧持续时间。点击异常类型数据为RS Empty Run和GPU Consumption中的跳转按钮可以跳转到Frame泳道中对应的具体帧，可以参考Frame页面布局信息查看页面组件的布局情况，和识别存在能耗问题的组件。点击类型为UI Empty Run中的跳转按钮可以跳转到Callstack泳道。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/GrIv1N2qSTOACjcPtM937w/zh-cn_image_0000002792862852.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2FD82576447F65AAC22D803BF8DD2D7B29D274C7B6198E7A2D9B71F0BEC69E5)
- 点击CPU高负载异常数据，右侧More区域展示该异常帧信息，包括进程ID、线程ID、负载值，点击跳转按钮可以跳转到对应线程调用栈。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/iOBRLiuGRK-4d8tmb_QpgQ/zh-cn_image_0000002821822755.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CE2DA98C195427F13C92D7D8A99DBDCFC9D1CC4EF405B13F0519D3DA8C79D28)

**Temperature泳道**

用于展示整机的温度信息。该泳道暂不支持在2in1设备上进行应用性能分析。

- 将鼠标悬浮于泳道上可以查看对应时间范围的温度、温度等级，帮助用户明确温度是否有明显上升，从而进行进一步的能耗定位。下方Details区域，可以看到所选范围内的最大温度、最小温度、平均温度。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/aaQRcvHPT4mF3xi88bg89Q/zh-cn_image_0000002793022814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=662C6F88DCBA5B917AAF11DA825B791966C042F774CDBD5884BEA3D8CF9D20AA)

**Energy泳道**

用于展示各器件的能耗信息及整机电流信息。

- 可在Energy泳道中查看录制范围内具体器件消耗的电量，器件包含：CPU、*Display（屏幕显示耗电量）、GPU、Location（定位模块耗电量）、Camera（相机耗电量）、Bluetooth（蓝牙功能耗电量）、Flashlight（闪光灯功能耗电量）、Audio（声音模块耗电量）、Wifi（无线功能耗电量）、Modem（信号模块耗电量）。*Device表示整机电流消耗情况。
- 框选Energy泳道数据，Energy Detail中呈现框选时间段内的详情信息，根据不同器件的消耗可结合Callstack泳道的调用栈信息进行进一步分析。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/WNXQtP2QRAyVMlnOt5k7Jw/zh-cn_image_0000002793022810.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=E40FA5F79976FE4058CEF0587F6ACD524B3B126AA5A117DF819AA1489E36DC0E)
