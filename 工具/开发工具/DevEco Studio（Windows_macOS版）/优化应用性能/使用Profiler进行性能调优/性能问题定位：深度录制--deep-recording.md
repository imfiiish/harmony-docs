---
title: "性能问题定位：深度录制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording
fileName: deep-recording
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能 > 使用Profiler进行性能调优"
updated: "2026-11-28 01:33:13"
---
# 性能问题定位：深度录制

#### 功能介绍

开发者可针对不同的性能问题场景选择不同模式的分析任务，对应用/元服务进行深度分析。当前支持以下调优场景：

- Frame：主要用于深度分析应用/元服务的卡顿丢帧原因。
- Launch：主要用于分析应用/元服务的启动耗时，分析启动周期各阶段的耗时情况、核心线程的运行情况等，协助开发者识别启动瓶颈。
- Snapshot：支持多次拍摄ArkTS堆内存快照，分析单个内存快照或多个内存快照之间的差异，定位ArkTS的内存问题。
- Allocation：主要用于应用/元服务内存资源占用情况的分析，可深度采集内存相关数据，直观呈现不同分类的内存趋势，提供内存实例分配的调用栈记录，深入分析内存问题。
- ArkUI：主要用于定位由于组件耗时、页面布局、状态变量更新导致的卡顿问题。
- ComMemory：主要用于定位UI组件内存占用情况。
- Energy：主要用于应用/元服务的能耗异常分析。
- ArkWeb：主要用于定位web应用加载和丢帧问题。
- Network：主要用于定位http协议栈网络信息诊断，用于网络请求分段耗时分析。
- Concurrency：主要用于显示并行并发应用的实际运行情况，用于帮助优化并行并发代码。
- GPU：主要识别GPU利用率低以及执行图形和计算工作负载性能瓶颈的根本原因。
- Time：主要用于改进函数执行效率的分析，深度录制函数调用栈及每帧耗时等相关运行数据，并完整展现ArkTS到Native的跨语言调用栈，支撑Native API典型问题分析。
- CPU：通过深度采集CPU内核相关数据，直观地呈现出当前选择调优应用/元服务进程的CPU使用率、CPU各核心时间片调度信息、CPU各核心频率信息、CPU各核心使用率信息、系统各进程的CPU使用情况、线程状态及Trace信息等。
- FileSystem：可以结合应用逻辑IO和物理IO的读写耗时、整机（设备上所有应用）逻辑IO和物理IO的读写耗时等情况，定位IO耗时问题。

#### 启动深度录制

1. [打开DevEco Profiler](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-layout)，选择场景模板，创建会话。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/9E7bNmkTS4e9eXx-BO6Cgw/zh-cn_image_0000002821742731.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=26A831AD95947A2588271FAF978A567823F4E503C4F152D89DB0615DAF013FDF)：在设备列表中选择设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/GNtHFANmShei2eeXAxBD1A/zh-cn_image_0000002792862824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=4379914064CF32DA8B57D6319564F24CE3F18F0FF2155C7EDB72149F9C5E92F5)：在进程列表中选择要调测的应用（可以是正在运行的应用，也可以是已安装但未启动的应用）。从26.0.0版本开始，支持将前台应用展示在进程列表中Running Applications的最上方。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/S20DO3wtQm2auoNCZ8jdNg/zh-cn_image_0000002821742737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=4534E6B429C236BD9C6957EB605685846326FB4A27437A006876A8E097A51C5B)：在主界面的新建任务区域，单击要创建的场景调优分析任务类型，并单击“Create Session”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/swM3dppvS7WtQm5WDKrcfw/zh-cn_image_0000002821742739.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECFD74ADBF0FDDBE0F8E1D4CB09F2F7ABE2CCB158DABC57086B4AFE477EEA610)
2. 配置并确认会话环境。在录制详情区域![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/bphb1LNxSsOOBKlSDDIEBA/zh-cn_image_0000002793022794.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBFA08678D1C1F8914B865A71DC4F75084B7430D630FEEA774C1DF5CC0236210)，工具控制栏上有很多小图标，鼠标放上去会有一些功能提示，可以添加一些录制选项，各泳道区域也有下拉框选项，下拉选择不同的设置可以调整录制功能。具体请参考[数据区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-data)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/yRzl9uKoSmaQDKe8xIRK9A/zh-cn_image_0000002792862840.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CE983C71AD55B708FE134523DBE3F745951B596C8EE1996CE6695E152E6F1F6)
3. 启动录制，复现性能劣化场景。
  单击任务窗口左上角的 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/L74YaT_dTeOc0bycKaIvZA/zh-cn_image_0000002792862826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=40BE035A5394BAA4207AD8712804109CF0ADA4339E27FC1C0228827BD5B232C6)或左侧的任务列表中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/1Fm38rKXQ4O4m9mAeJ4YEA/zh-cn_image_0000002821822737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC1B74384DFF27DD33411511D440CD0EE0D06CFD0F50EB1F2D570D1233B75AD8)，启动录制。在调优设备操作APP，执行要验证的操作，等待任务状态由“initializing”变为“recording”。录制过程中整个DevEco Profiler不能再点击其他的模板进行操作，如果想录制其他模板可以结束本次录制重新选择其他模板开始录制。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/9uWk-XDKR_-hDDuypfsLcw/zh-cn_image_0000002821822745.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB4722900E254F8D1F0119914F21EF844B55FB6F3D2F35B9AF884ADED4C455F1)
4. 性能劣化场景完成，停止录制。
  单击停止按钮 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/80M0G9M1R7Stbhj90Ff4eA/zh-cn_image_0000002793022804.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=154879750E5BDE8A0A0A3B9ECE5B986BECEB8B76CD323B79B17C30417041F9A3)，进入数据解析阶段，泳道任务状态由“analyzing”变为“rendering”时解析结束，右侧调优详情区域显示具体调优内容。解析过程可能包含大量的数据，请耐心等待解析完成。
  若录制结束后，ArkTS Callstack、Callstack、All Heap & Anonymous VM、All Heap、All Anonymous VM、ArkTS Allocation等泳道显示No Data，在泳道名称处可将光标悬浮于三角告警图标处，查看泳道报错的原因。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/Lz4ATcw-RvSE70r_jSKTUA/zh-cn_image_0000002821822747.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=20EDBAB40D1B248E2E79B66BDFB7238A0438D079BD69CAD564590EBF9B21A002)
