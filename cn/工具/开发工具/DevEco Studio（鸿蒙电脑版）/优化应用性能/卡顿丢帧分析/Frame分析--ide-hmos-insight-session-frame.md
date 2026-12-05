---
title: "Frame分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-frame
fileName: ide-hmos-insight-session-frame
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 优化应用性能 > 卡顿丢帧分析"
updated: "2026-11-28 01:35:34"
---
# Frame分析

#### 功能介绍

开发应用或元服务过程中，如果发现有表单滑动不顺畅、页面交互延迟、动效不流畅等卡顿现象时，可以使用DevEco Profiler提供的Frame场景分析能力，录制卡顿过程中的关键数据并进行分析，从而识别出导致卡顿丢帧的原因。

Frame模板支持的泳道包括：Frame、Callstack、CPU Core、Process。本文介绍Frame、CPU Core、Process泳道，Callstack泳道的介绍请参考[基础耗时分析：Time分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-time)。

卡顿丢帧分析前，需创建Frame分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-deep-recording)，或在会话区点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/7zAbRg4CTW2pIJXypM9hAQ/zh-cn_image_0000002791841194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=79495005B5B8F39459B0139EFC8740E409381DE6186D82CFC1E421E014BBEAB3)图标，导入历史数据。

#### 查看GPU使用情况

**Frame**泳道显示当前设备的GPU的使用率，将其展开，子泳道显示渲染服务（Render Service）侧帧数据和App侧帧数据。

在带有

RS Frame

和

App Frame

标签的泳道中，正常完成渲染的帧显示为绿色，出现卡顿的帧显示为红色。

- 一帧的绘制，一般需要由App侧提交渲染到Render Service侧，然后Render Service侧再提交给硬件进行合成渲染，因此App侧的帧和Render Service侧的帧存在关联的情况。并且可能多个APP侧的帧/同一APP侧的多个帧提交到同一个Render Service侧帧上，出现帧之间的一对多的关联情况。
- 一帧绘制的期望耗时，与fps的大小有关，一般情况下fps为60，对应的Vsync周期为16.6ms，即App侧/Render Service侧的帧耗时，一般需要在16.6ms以内。App侧帧/Render Service侧帧判断卡顿的标准为帧的实际结束时间晚于帧的期望结束时间。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/qaJrOGC1S5KHEql5UvtKLA/zh-cn_image_0000002820721137.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CF103FE44D339B68E66CBC272E009C91187BB2CADBE540375612033A3F755E5)

#### 查看指定时间段内所有进程的Frame数据统计信息

1. 在时间轴上拖拽鼠标选定要查看的时间段。
2. 框选Frame主泳道。
  窗口下方的**Statistics**区域中会以进程为维度对选定时间段内的Frame信息进行统计，包括卡顿率、卡顿次数、最大连续卡顿次数、最大卡顿耗时、平均卡顿耗时以及平均正常耗时等。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/oNK3ihKaTIqiEizPzYsOWg/zh-cn_image_0000002791841196.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBCCB873CAE38889F261BFEFFFA40D657E496D8609E2A4DC2C9B7B22CCD4914F)
3. 点击Statistics列表中任一进程的跳转按钮，在Frame List区域将展现该进程对应的Frame列表。体现各帧的起始时间、总耗时、GPU耗时以及卡顿丢帧类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/IL7jYxWkRqKEoluE8gfx0g/zh-cn_image_0000002820681133.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF48FCBA9823706F7CC647AF0C9BF1E63BC0C582942A8F112791702942646727)
4. 单击Frame List列表中任意一帧，右侧的More区域中会显示该帧更多关键信息。在获取该帧的预期起始时间、预期持续时间之外，您可以单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/iPFkVX4mRTy3fD41xrwxsQ/zh-cn_image_0000002792001168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=882DC620CDC22E2148927718178FBBFD81F082B89BE2C10BC6DD9A4C20839765)跳转至关联的切片。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/SoMgzaYJTcqQ7-hr62_hmw/zh-cn_image_0000002792001170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCBB1E1BD93414E4A6B00F202300CA14A9244BE3DD039210B457DB0AE3EAD71B)

#### 查看指定时间段内指定进程的Frame数据统计信息

1. 在时间轴上拖拽鼠标选定要查看的时间段。
2. 展开**Frame**主泳道，选择要观察的带**App Frame**或带**RS Frame**标签的子泳道。
  窗口下方的**Details**区域中会显示选定时间段内的RS帧统计信息列表，体现各帧的起始时间、总耗时、GPU耗时以及卡顿丢帧类型。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/geKoDVTAQcm4xFtByPMn5A/zh-cn_image_0000002820721125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B64C2A979010FAF9279879C564373DC87DFF496CB8DA462B9BAB1B354935D85)
3. 单击列表中任意一帧，右侧的**More**区域中会显示该帧更多关键信息。在获取该帧的预期起始时间、预期持续时间之外，您可以单击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/6uYx2LdRT6iD6pn76AFlrA/zh-cn_image_0000002820681127.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=1350BB69A0E07B697282FA015D3D76CA1195C5453B8241E12D657435A3DF939C)跳转至关联的切片。

#### 查看指定Frame信息

展开**Frame**主泳道，选择带**App Frame**或带**RS Fram****e**标签的子泳道，该泳道图区域上方是耗时最长的非UI函数，下方是UI主线程泳道。将鼠标悬浮在任意帧上，会冒泡显示该帧的Jank信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/JzHQ0gMOSpicKJyyg_qn3g/zh-cn_image_0000002792001172.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DA513E93C71E6E0DADDEB4D7F32D3D584F69EB98595A3F7AAC9D9BB7BFD046A)

窗口下方的**Frame**区域中会显示选定帧的关键信息，如VSync编号、开始时间、App应用侧持续时间、App应用侧业务逻辑耗时、Render Service侧持续时间、GPU持续时间、总持续时间、卡顿丢帧类型以及可能出现卡顿的原因等。在带**App Frame**标签的子泳道中，**Non UI**区域中会显示非UI耗时最大的函数，如开始时间、结束时间、持续时间，函数名等。

- 在选定观察对象后，DevEco Profiler会自动关联与其相关的切片，用箭头连接。
- 如果该帧是由于超出期望结束时间引起的，则显示两条线，对应期望开始时间（Expected Start）和期望结束时间（Expected End），用于关联分析同一时刻Trace或者函数采样信息。
- 卡顿丢帧类型（Jank Type）：No Jank（不卡顿）、AppDeadlineMissed（App侧的卡顿）、RenderDeadlineMissed（Render Service侧的卡顿）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/gciXdYQhRUav4TZ2KuLtMw/zh-cn_image_0000002820681129.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=065322242C6C1397B03198B4985226E9491DD00E66AFEB2CCA18BFBFE9136AF3)

#### 查看帧率统计信息

1. 展开**Frame**泳道，框选一段数据。
2. 带**App Frame**和**RS Frame**标签的子泳道会出现FPS标记，展示当前框选范围内的帧率统计信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/1Mpnbn57QICztOrdrlOs5Q/zh-cn_image_0000002820681131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=57DEBA85630A24CB501FBC75FF37620891B28AF35E1E2922EDEA815FB5C6EA22)
3. 在带**RS Frame**标签的子泳道中打开**筛选出ArkWeb数据**开关，筛选过滤出包含ArkWeb帧的数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/X4F0nv31Teemm6WiF9ImiQ/zh-cn_image_0000002791841184.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8E42931DB58DDB9FEECA5C82841A64184D12D75ED77083520F8D677161DF66C)

#### 查看各CPU使用情况

1. CPU Core泳道显示当前选择调优应用或元服务的CPU的使用率，在泳道右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/Lz4JowJmTmmSncCArT2PHg/zh-cn_image_0000002820681123.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=908F981E5EC3A58A28A1042AFED24A0E98CB891C2C7E5638E13C1E2A88C42F39)图标下拉列表中选择显示内容：
  - Slice and Frequency：每个子泳道包含时间片和频率两部分，时间片显示占用该CPU核心的进程、线程。
  - Usage and Frequency：每个子泳道包含CPU核心使用率和频率两部分。
  框选主泳道，可对所选时间段内的CPU使用情况进行汇总统计，可查询多时间片的进程维度统计信息、线程维度状态统计信息、线程状态统计信息、状态分类统计信息，以及所有时间片的数据统计信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/RbC00k0PS-SsskbUXjatPg/zh-cn_image_0000002820721135.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5E32966BB87C85558522EF0AC1054ECCFE1D4E9EAE50DE0151766BC79884D47)
2. 将其展开，子泳道显示各CPU核心调度信息、各CPU核心频率信息以及各CPU核心使用率信息。
  将鼠标悬浮在某时间片上时，能够置灰非同进程时间片，通过此方法可以确定时间片的关联性。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/MDELvD74TkivQTZtwlixfg/zh-cn_image_0000002791841190.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC74CFD68157AD154A7A5A19EE304BEBFA948B810D31B6710E197CEDCAA0B604)
3. 指定时间片，查看统计信息。
  - 单击某个运行状态的时间片，可查询这个时间片的基本运行信息及调度时延信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/OlethPgjQNSMi7g0QG4qSw/zh-cn_image_0000002791841188.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D933CAF50CEBF47DE22314C3C75A0A66AF3BFE9E3B7937FC09800B8249D6826)
  - 框选多个时间片，则可查询多时间片的进程维度统计信息以及所有时间片的数据统计信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/4vi90gj0Q_WdwOfmRzR5Dg/zh-cn_image_0000002820681125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B59745F0FF5D55AE3D0287B94D993A389BAEAAA4A0D4F5EAF69173380E596A4)
  - 开启查看完整调度链后，点击CPU时间片泳道的节点可以查看某一个CPU运行线程的完整唤醒调度链。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/fkIdX9J2T9Kk5sGz5uD73w/zh-cn_image_0000002820721133.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4698938A96D99969706A475BE3779DF0D8A643E3A5D63FC3A9C3DEEACB0D4C2)

#### 查询进程详情

进程泳道显示进程对各CPU核心的占用情况。展开进程泳道，显示进程下的线程列表以及线程的运行状态。

- 单击运行状态的时间片，显示线程在该片段的运行详情，包括起始时间、持续时长、运行状态、所属进程，支持跳转到上个或者下个线程运行状态，支持跳转到唤醒线程状态等。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/S5lsXyUiRuSTt6HRl2hNMA/zh-cn_image_0000002791841192.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4DC92F35B2BD24BADDA441D3A92FBCE621EA5AAB6BB26D22367386F70E5D2A4)
- 框选Thread泳道中多个运行状态的时间片，可查看此时间段内的不同运行状态的线程的统计信息，包括总耗时时长、最大耗时、最小耗时、平均耗时、处于当前状态的线程数量以及线程中的中载和重载数据统计。
  中载、重载数据每100ms做一次统计，24ms < Running时长 ≤ 48ms 记为中载，Running时长大于48ms记为重载。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/h5un5WmFQ-OHuCZBedJN_A/zh-cn_image_0000002820681137.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF79F84CDDB689996B48995055244B8EE464F30196C7F867E5BEBCA24294585E)
- 框选应用进程Process主泳道，可查看此时间段内该进程下的线程并行度统计信息。并行度数据每100ms做一次统计，可以查看100ms内运行的总线程数量、各线程数并行的总时间和并行度。点选某一行，可以查看对应线程编号和运行时间段。
  并行度（Parallelism）取值范围是[1, cpu核数]，数值越小代表并行度越低。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/_rDndlq6TM2t1HYX7W-psQ/zh-cn_image_0000002792001158.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=F72D575E209D547D54FF3D752AD0468089934C19B583B8E098F94F4B8C765A82)

#### 查看Trace详情

当存在Trace任务时，可在对应的线程泳道查看到当前线程已触发的Trace任务层叠图。选择待查询的Trace。

- 点选泳道中的Trace片段，可查看单个Trace详情，包括名称、起始时间、持续时长、深度等。
  - 如果用户对线程进行了自定义打点，在此处亦可查看到对应的User Trace打点信息。
  - 从所在线程名称可分辨当前Trace的类型，系统Trace对应的线程名称为“线程名+线程号”，User Trace对应的线程名称为“打点任务名”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/-2Y6V5mVTr29_ieBtdHK6A/zh-cn_image_0000002792001166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=165DE9ADCA48C8A5875C3189B8B53890393AF0913BE06AE0BD51822F845D97B5)
- 框选多个Trace片段，可查看到Trace统计信息列表，包括Trace名称、此类Trace的总耗时、单个Trace的平均耗时、以及该时间段内该类Trace的触发次数等。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/nO8w9bYRTnyjdKFyctSICg/zh-cn_image_0000002820721139.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=81A4F01F0F17478DDAD1D1FA4079D756C722E0F405FF6458D1F6F731AAC70F0E)
