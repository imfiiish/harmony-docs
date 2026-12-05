---
title: "视频录制完成后的加载时间过长"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-21
fileName: faqs-performance-21
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:19:59"
---
# 视频录制完成后的加载时间过长

#### 问题现象

用户在使用应用录制完视频后，会显示正在加载中，且需要等待一段时间后才完成加载。

#### 背景知识

- LoadingProgress：用于显示加载动效的组件，常用于加载时间较长的业务场景，比如页面加载、视频录制和图片处理等。
- ArkUI Inspector：DevEco Studio提供的布局分析工具，开发者可以借助它预览真机或模拟器中的UI效果，快速定位布局层级问题，也可以观察组件属性、不同组件之间的关系等。
- DevEco Profiler：集成在DevEco Studio中的性能调优工具，提供场景化的性能调优功能体验，可以检测应用的性能指标、录制Trace信息，通过分析Trace数据能够发现代码中的性能瓶颈，进而优化性能，更多详细内容可查看使用Profiler进行性能调优。

#### 问题定位

1. 使用ArkUI Inspector抓取加载过程页面，发现加载动效的组件为LoadingProgress。
2. 使用DevEco Profiler Frame模板抓取加载动效从显示到消失过程的Trace信息，在Profiler页面上方搜索框中搜索H:FrameNode[LoadingProgress]找到加载动效首次渲染和最后一次渲染的Trace点。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/h361wjaFSPe4LyN96iLCOQ/zh-cn_image_0000002658914375.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EC214972BFF853F2646056111AC0710752582538109E42A9FF8F160119C0CA3)
3. 视频录屏完成后加载过程通常是在处理视频数据，但无法确认数据处理线程是什么线程，可以通过查看CPU Core泳道中应用线程在CPU上的运行占比来确定，从下图中可看到运行占比最多的两个线程为应用主线程和OS_FFRT_2_13线程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/vrFiQEFKQau8BGArhZChLw/zh-cn_image_0000002658794419.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=43EB2985594D1C3D2475BD5E6909757DDBE78C9723BB54AF72DBB8E0D22E5555)
4. 处理视频数据耗时通常较多，如果在主线程中处理视频会导致主线程卡顿，而在该过程中加载动效流畅运行，因此推测视频数据处理是由OS_FFRT_2_13线程完成。分析OS_FFRT_2_13线程的Trace信息，发现该线程调用napi接口ffmpeg时耗时较多。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/dOdBtF2_Tcy0Mul4OvzkZQ/zh-cn_image_0000002628555056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D4DE0802663175A875254FC91E06FB21210AE1FD773D82FB36247ADF012FF92)
5. 查看Callstack泳道中OS_FFRT_2_13子泳道的调用堆栈，可看到视频数据处理逻辑在libffmpeg.so文件中。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/AB80OJ_UQcWzpy2pdH9urA/zh-cn_image_0000002628395152.png?HW-CC-KV=V1&HW-CC-Date=20261205T121408Z&HW-CC-Expire=31536000000&HW-CC-Sign=AABF34046B7039A9D9A8B1205EBA960921B1008C15C5B36FB7EF71080F91D3F5)

#### 分析结论

应用处理视频数据由单线程完成，业务逻辑复杂，耗时较多，导致视频录制完成后加载时间长。

#### 修改建议

采用多线程处理视频数据，可参考[CPU密集型任务开发指导 (TaskPool和Worker)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cpu-intensive-task-development)。
