---
title: "Launch模板基本操作"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-launch
fileName: ide-insight-session-launch
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能 > 冷启动：Launch分析"
updated: "2026-11-28 01:32:49"
---
# Launch模板基本操作

#### 功能介绍

开发应用或元服务过程中，启动速度是很重要的一个指标。如果开发者需要分析启动过程的耗时瓶颈，优化应用或元服务的冷启动速度，可使用DevEco Profiler提供的Launch场景分析能力，录制启动过程中的关键数据进行分析，从而识别出导致启动缓慢的原因所在。

Launch模板支持的泳道包括：Launch、Frame、ArkTS Callstack、Callstack、Network Traffic、Network Request、CPU Core、Process。本文介绍Launch泳道，其他泳道的详细信息请参考对应模板内容。

- Frame泳道的介绍请参考Frame分析。
- ArkTS Callstack、Callstack泳道的介绍请参考基础耗时：Time分析。
- Network Traffic、Network Request泳道的介绍请参考网络诊断：Network分析。
- CPU Core、Process泳道的介绍请参考CPU活动分析。

- 任务分析前，需创建Launch分析任务并录制相关数据，操作方法可参考性能问题定位：深度录制；或在会话区选择Open File，导入历史数据。
- 不支持命令拉起的Release应用，不能进行Launch分析。
- 锁屏状态下可进行Launch录制。
- 不支持应用预加载和应用快启机制。
  - 上述机制会由系统提前完成应用进程创建与基础资源初始化，跳过冷启动完整流程，导致Launch泳道无法采集从进程创建到首帧渲染的全链路启动节点，无法输出完整的启动生命周期分析数据。
  - 可以通过重启系统或者重新安装应用之后清理系统缓存，确保录制应用是冷启动过程。

#### 启动模式介绍

录制前应用的启动模式分为![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/aeKcAzxfRDu_JxyZ7LbNjw/zh-cn_image_0000002792862870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=5353B1780C86C7CE32AC52C183BB88DDB8F7C406AB17EDE29CA31DD881B907D0)自动启动和![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/I-9eOQ4jSCSGxD6mo5TnpQ/zh-cn_image_0000002793022840.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F7C78C0D84B3A5188F03BB60BC976FBF685930DCF4604DD243F63A486E169BB)手动启动，可点击图标切换两种不同模式：

- 若选择自动启动模式，当用户使用Launch模板并开始录制时，将自动重启所选应用。
- 若选择手动启动模式，在开始录制时，只会自动终止所选应用，等待界面出现弹窗提示启动应用后，开发者需要手动启动应用。

#### 查看启动过程中各阶段的耗时情况

1. 框选**Launch**泳道图区域的一个阶段或多个阶段，在下方的**Details**区域中，可查看到所选阶段的耗时统计情况。
  展开各阶段的统计信息折叠表，可以看到各个任务的具体耗时信息，单击跳转按钮，可直接跳转至相关线程打点任务中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/QGeQ0COqRQauUQhSS7H4mQ/zh-cn_image_0000002793022830.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E24C11E415739DD90E895FE6BA73936BEB99C4915E1508AE9E6F1B4B779F06B)
2. DevEco Studio 6.0.0 Beta1版本新增**Load ETS Files**区域，支持查看冷启动过程中.ets文件的加载情况。各字段含义如下：
  - Category：该.ets文件在应用启动过程中是否被使用。
  - Weight：该.ets文件加载子节点文件（不包括自身）的总耗时。
  - Self：该.ets文件自身加载的耗时。
  - Import Count：该.ets文件被其他文件导入的次数。
  - File Name：该.ets文件的名称。
  - Path：该.ets文件构建产物的路径。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/sdrtHq4VSySja7ko1Zysdg/zh-cn_image_0000002792862866.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=8158CBD1754A627A26278E23EC6A43B2A7D4882A157EC98463B9B47C7F86E41E)
3. 切换到**TOP Redundant**区域，可查看冷启动过程中TOP 100冗余ETS加载文件信息。若File Name字段显示为蓝色，双击可快速跳转至对应工程源文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/c_VWh1jhQ5ua2OuvbMmULw/zh-cn_image_0000002793022832.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=605F51C08C342D7DA4AF502C10B0CA1646EFD19368BB49AAFFCB7D97D10FD4B1)

已上架应用市场的应用，不支持使用Load ETS Files或TOP Redundant页签查看冷启动过程中.ets文件的加载情况。

#### 分析静态资源库加载耗时

1. 展开**Launch**泳道，其中的**Static Initialization**子泳道展示启动过程中各静态资源库的加载耗时。
2. 单击单个静态资源库色块，或框选多个静态资源库**色块**，下方的**Details**区域展示所选对象的耗时统计信息。
  针对耗时超过预期的加载任务，可单击跳转按钮，跳转至相关线程打点任务中进行深度分析。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/Pt6-czG4Q0yZhGgFyMacuw/zh-cn_image_0000002793022836.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D499EDE4406BE721BC9EE39776B1C7B8EC83013E5E395B2C3207FFA188B18DA)

#### 查看核心线程在CPU Core的运行情况

1. 展开**Launch**泳道，其中的**Running CPU Cores**子泳道展示启动过程中的关键线程具体运行在哪个CPU核心。
2. 单击单个进程色块或框选多个进程色块，下方的**Details**区域展示所选对象的运行情况统计信息，单击CPU的跳转按钮，可跳转到CPU Core泳道查看详细的调度信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/PGOqiFBXTBS5wJHPgJcsUQ/zh-cn_image_0000002792862874.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A6B28D3EBF53D459FB4A8E5702F16FF0B2174FB09D40FB304F880DF2B28AA05)

#### 查看启动过程相关的线程Trace数据

1. 展开**Launch**泳道，除Static Initialization和Running CPU Cores子泳道外，还包含启动过程的关键线程的状态和Trace数据。
2. 单击单个切片色块或框选多个切片色块，可查看所选对象的详情。
  - Details区域对所选对象进行树状统计，显示任务的名称、起始时间以及耗时信息。
  - Thread States区域展示线程的状态统计信息。
  - Thread Usage区域展示线程的使用情况。
  - Slice List区域展示所选对象的切片统计信息。
  - Load Statistics区域展示所选对象的中载和重载信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/uq7ruZNwR0yDqxK_-KMesA/zh-cn_image_0000002821822777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5418181B8A45976DD56A62389754109C508F2C2D468358D8E117076C23C3578)
