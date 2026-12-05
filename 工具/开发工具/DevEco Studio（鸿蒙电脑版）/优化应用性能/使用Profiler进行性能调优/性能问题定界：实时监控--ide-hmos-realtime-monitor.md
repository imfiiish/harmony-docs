---
title: "性能问题定界：实时监控"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-realtime-monitor
fileName: ide-hmos-realtime-monitor
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 优化应用性能 > 使用Profiler进行性能调优"
updated: "2026-11-28 01:35:43"
---
# 性能问题定界：实时监控

#### 功能介绍

解决性能问题，首先对当前应用的运行情况以及设备的资源消耗进行监测，以初步确定可能存在的性能问题以及问题出现的位置。

DevEco Profiler提供实时监控（Realtime Monitor）能力，可以实时监控CPU占用、内存占用、实时帧率、GPU使用率，帮助开发者了解到当前应用具体运行情况和可能出现性能问题的热点区域。

#### 实时监控面板和泳道介绍

#### 面板整体介绍

整个实时监控页面从上到下，依次展示CPU占用、Memory（内存占用）、FPS（帧率）、GPU使用率等各个维度的数据，帮助您从多个维度来对比识别当前应用的性能热区。

界面左侧为实时数据展示区域，该区域的数据显示了每一项监测内容的瞬时值，并通过饼图或者仪表盘的形式让您更加直观地观察到各项数据的使用占比以及具体数值。界面右侧则是各项数据随着时间推移的变化趋势，通过不同的图像形式（直方图、柱状图、折线图等）来更加清晰的展示某一项资源在一段时间范围内的变化趋势，以帮助您快速判断性能热点区域。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/KUuEL0VFSJ2t8FovTMkrXQ/zh-cn_image_0000002792001038.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=2015B6FCDF660BA85734098F3325DF82B733F0E070331C38BAB12057EA42B5FB)

#### 泳道介绍

- CPU泳道：左侧饼图展示了当前时刻应用/元服务的CPU使用率、其他进程的CPU使用率以及空闲情况。右侧的泳道图则展示了时间窗内的整体CPU使用情况，其中绿色的部分代表系统中其他进程的CPU占用，蓝色部分则展示了当前应用/元服务的CPU占用情况。
- Memory泳道：左侧饼图展示了当前时刻应用/元服务的内存占用、其他进程的内存占用以及未使用的内存。右侧的泳道图则展示了时间窗内的整体内存使用情况，其中绿色的部分代表系统中其他进程的内存占用，蓝色部分则展示了当前应用/元服务的内存占用情况。
- FPS泳道：左侧仪表盘展示了当前设备屏幕的帧率瞬时值，红色、黄色、绿色区域则代表当前屏幕帧率是否达标理想状态。右侧柱状图则展示了每一次采集设备帧率时的数值。
- GPU泳道：左侧仪表盘展示了当前设备GPU使用率的瞬时值，右侧泳道则展示了时间窗内的整体GPU使用率。

#### 实时监控常用操作

实时监控页面除了展示各个维度数据的瞬时值以及时间窗内的变化趋势之外，还提供了多种交互方式协助您更加便捷、快速、细致地分析您的数据。

- 启停控制
  点击会话区实时监控页面上的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/fRy8KN0STwe7Vk6dHuNmbQ/zh-cn_image_0000002820680999.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBE51B495909F0DA197E778205A337E0BB356DA136EACFC55CF9A4444FE852B0)、![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/rOPredHOSIetBjbtL4S8DQ/zh-cn_image_0000002820721007.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=B75F837114FB42D1137FCFFE62D69CF90FBF47A19A72708DB33D7C135E4C09D4)按钮来即时控制实时监控界面的录制状态。
- 详细数据展示
  将鼠标悬浮于所关心的泳道数据上时，界面上会出现当前时间点的时间标线以及含有当前时间点上泳道详细数据的Tooltips。更进一步，当您将鼠标悬浮于时间轴之上时，实时监控页面内的所有泳道均会以Tooltips展示出该时刻的数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/6t4naFNvStGxZbvQNYf8gQ/zh-cn_image_0000002820681003.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=A17954A923D6B7DA14FC2250ABD9B53FF861B4F92E80EB6C5CDC2B9C5D9432D3)

- 图例选择
  实时监控界面部分泳道内的图例均支持选择/反选来增加/去除泳道内这一数据的展示，内容改变后泳道内的数据会自动缩放以适应泳道的高度，能够更加专注地分析所关心的数据。

#### 启动实时监控录制

1. 使用USB连接方式完成设备连接，并启动您想要监测的应用。
2. 通过如下两种方式打开Profiler：
  方式一：在鸿蒙电脑DevEco Studio图标右键，选择**调优**打开DevEco Profiler。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/LwLnKC7eTZmvh7lFLsfQFA/zh-cn_image_0000002791841064.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=31FD3AE4D3CD431851E8C13A8333D1F67AD4919A61248A2EA486AF64C658822F)
  方式二：打开DevEco Studio后，在菜单栏点击**运行** > **调优**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/7BGLm_RySMytsPlOaw0Qqg/zh-cn_image_0000002820721011.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=735F4D0310BD16D28843008B42003DCBD08E966B9487C6179FB54698A921977C)
3. 选择待调优的设备、应用或进程，以及选择实时监控的模板后，点击右下角立即开始录制，或点击打开文件，导入历史数据。
  录制时若设备不止有一个主进程，还存在Extension或者Render进程，那么您需要再手动选择一个您想要监控的进程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/wSIN5k1MTxuYdWlSmgojzw/zh-cn_image_0000002792001040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=A72E60C1585B5686402678135A54EC95EFDCE04FD221AC1A141A52BFA5FE4606)
4. 在数据区点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/wyuhZqkKSkeje0gRucMVYw/zh-cn_image_0000002791841068.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=71F61BE62BAA2391AD4EB791DED70C8FDD9F75C98ACDC03AFC0A77BA158EB33D)、![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/UtiaPJWdTOmA_39EUCWU0w/zh-cn_image_0000002791841066.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E78615D333B69C8E73CE1D518884FD7A6F47E180DF67F6302EDB635CB0A5175)，开启/停止会话录制。
