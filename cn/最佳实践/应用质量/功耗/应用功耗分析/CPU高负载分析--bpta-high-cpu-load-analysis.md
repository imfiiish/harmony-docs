---
title: "CPU高负载分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-high-cpu-load-analysis
fileName: bpta-high-cpu-load-analysis
lang: cn
section: "最佳实践 > 应用质量 > 功耗 > 应用功耗分析"
updated: "2026-11-30 08:03:16"
---
# CPU高负载分析

#### 日志获取

对于CPU高负载问题的分析，需要在Profiler工具中启动Energy模板分析任务，并重现问题场景。

IDE工具中集成了CPU高负载故障的异常检测功能，操作步骤如下：

1. 点击Profiler工具，选择要分析的应用进程，创建一个Energy Session，按照复现路径操作应用，捕获大约15秒的信息。
2. 观察Energy Anomaly泳道，若标注为红色的异常则表示已识别到CPU高负载异常。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/Eg9HZL-hSsqTJ03c8UoU1g/zh-cn_image_0000002370405460.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE565F66FC8FC64C17C673D861E407BE02DDA81460858436E4F0FAEF873775D1)
  CPU负载是3秒内的平均负载值。如果线程连续在大核最高频率下运行3秒，负载值将达到100%。当线程在不同的核心、不同的频率下运行，且运行时间不同时，将根据芯片的计算能力和运行时间进行相应的比例折算。
3. 点击下方中的三角形，可展开后直接查看当前函数执行的总时间比较长的函数，可接着分析函数执行时间长的原因。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/UT__u7aDRIa-b4b2tTbmlA/zh-cn_image_0000002404045185.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=04F2FF03B7C88EBEAE0195EAF857513B50767F35AE1F6D8EB0BF624AFDD9C4AA)

#### 分析思路

CPU高负载问题通常涉及以下三种情况：

1. GC线程负载高。需要通过Allocation和Snapshot模板来分析内存使用情况。
2. UI线程负载高。应通过Trace泳道分析是否存在冗余绘制及组件未复用等问题，主要结合应用主进程、render_service、RSUniRenderThre以及RSHardwareThread这些管线中的帧率、帧长和未送显情况进行详细分析。
3. 应用侧其他线程负载高。需要借助callstack泳道分析函数栈，排查应用的业务逻辑是否存在异常，是否频繁执行了长耗时任务，或因异常业务逻辑导致了无限循环。

针对上述情况进行详细分析和定位，确认根本原因后进行修复，随后观察功耗和发热情况是否满足性能要求。如不满足，则需重复上述分析和定位过程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/-6HkWD1mSdOu0ZWCbGFgUA/zh-cn_image_0000002416845134.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=9942EAA82790E826ED029EE61590D026C2416BC26FAD3E7636038761A9EC0403)

#### 分析步骤

#### 案例一：应用侧某线程负载过高

某应用使用过程中，边刷视频边查看评论或推荐时，手机发烫严重，关闭应用后逐渐恢复正常。

1. 在Profiler工具中开启Energy模板分析任务并复现问题场景。
2. 观察CPU Core泳道找到运行时长占比比较高的线程，详细分析方法可参考：[CPU活动分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-cpu)。
  选择CPU Core泳道，通过下方详情区可以看出应用进程占比时长较高。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/eHNHA3XRTcesN1JzUkrnoA/zh-cn_image_0000002404125017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE77EBEF5187ED565B941B761C1F17405A74B8B136796EF308887B0461024209)
  查看CPU频点情况，通过查看Frequency泳道发现CPU核的频点都很高，CPU调度非常频繁。
  Frequency子泳道：表示CPU频率，鼠标悬浮在Frequency泳道上，可以看到CPU的运行频率。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/vAtSuSw6S766bhXyGKmiZg/zh-cn_image_0000002370405468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=F361A92D1E6C5AEA208BD045AEFFD62C06A527FF6CC492D35AF3701C8BBF832F)
  当所有CPU核频点都较高时，选择CPU Core泳道，查看CPU负载来源。通过详情区，可以看到CPU负载主要来源于应用侧的子线程（线程号55523）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/aN-ZSU9dRIeN9HN8SpY2tA/zh-cn_image_0000002404045189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B02CD6F114B3B11EFB4D0B90E720B354A5DF189C00502D63322A9603BD2DB63)
3. 根据CPU高负载线程类型进行详细排查。本案例中，CPU负载主要来源于应用侧的子线程（线程号55523）。需要借助[点击完成时延分析](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-click-to-complete-delay-analysis)该线程执行的任务，结合函数栈排查业务逻辑是否存在异常。大多情况下都是由于该线程频繁执行长耗时任务或者无限循环逻辑导致的。

#### 案例二：GC线程负载过高

某应用使用期间，屏幕发烫严重，壳温高达40摄氏度；结束应用后，温度自行恢复正常。

1. 在Profiler工具中开启Energy模板分析任务并复现问题场景。
2. 观察CPU Core泳道找到运行时长占比比较高的线程，详细分析方法可参考：[CPU活动分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-cpu)。
  选择CPU Core泳道，通过下方详情区可以看出，应用进程占比时长较高。不同应用的应用进程名称不同，一般与应用包名一致。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/uyAcgaVKTKmq0ZLzxz9i-A/zh-cn_image_0000002370565356.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=204E0E394EDCBC724423795CE0D38543EFFD95AAD8CCA230CC1477D1D17D12EB)
  查看CPU频点情况，通过查看Frequency泳道的CPU频率可以看出CPU部分核上频点很高，基本保持在最高频状态运行。即下图中的CPU10、CPU11，其对应的Frequency子泳道基本被填满。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/NQ1GDQRxRym55gaubFenBQ/zh-cn_image_0000002404125021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED066AFD214FE9AB7602758AAEC58A153AD9BA9C4CB0DD60180B042700D773FF)
  当部分核频点较高时，选择CPU频点比较高的核对应的Slice子泳道，查看CPU负载来源。即CPU10与CPU11对应的Slice子泳道，通过详情区可以看到CPU负载主要来源于应用进程的OS_GC_Thread线程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/kp4X5qurS6aUu8bOatEKxQ/zh-cn_image_0000002370405472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD34AD1AA0ED6F83D80E83311C8D5CE56450FDE6D083E31A1AE368D5876359BE)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/-QI23KjTThadafQUbyKEew/zh-cn_image_0000002404045193.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA9A868E4744D254C3FDF4A00186E8E217B61D7A441786702A4D481097CF8EAC)
3. 根据CPU高负载线程类型进行详细排查。本案例中，CPU负载主要来源于应用进程的OS_GC_Thread线程。针对GC线程负载高的情况，需要借助Allocation和Snapshot模板具体分析内存使用情况。详细分析方法参考：[基础内存：Allocation分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-allocations)和[内存泄漏：Snapshot分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-snapshot)。

#### 案例三：UI主线程负载过高

在某应用上进入直播页面进行观看，功耗超100mA，手机温度持续升高。

1. 在Profiler工具中开启Energy模板分析任务并复现问题场景。
2. 观察CPU Core泳道找到运行时长占比比较高的线程，详细分析方法可参考：[CPU活动分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-session-cpu)。
  选择CPU Core泳道，通过下方详情区可以看出，应用进程占比时长较高。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/MY3OtmrJR2it9WiPR-UhZg/zh-cn_image_0000002370565360.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD175C87582042370173C13FD2E6F652EC5E9C94F99BAC951FC0042C55518023)
  查看CPU频点情况，通过查看Frequency泳道发现CPU部分核（CPU10、CPU11）的频点很高，且每个CPU核调度都非常频繁。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/JyIskfISTcmymdbR2qf7BA/zh-cn_image_0000002404125025.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B7BE6642D8C2C14FD73A48AC494D6F9D7439B4FBFFC74BC5ED5245044B2BC4C)
  选择CPU Core泳道，查看CPU负载来源。通过详情区，可以看到CPU负载主要来源于应用UI主线程（线程号43436，与应用进程号一致为主线程）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/TB9ZhT_WSEa-cfuvy0-62w/zh-cn_image_0000002370405476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=02E9286D34045E10030A87A2668F8BCABA6C71A0432E6DBD538D2516682D7C01)
3. 根据CPU高负载线程类型进行详细排查。本案例中，CPU负载主要来源于应用UI主线程。需要分析UI主线程的Trace泳道判断是否存在冗余绘制及组件未复用等情况。
  找到UI主线程对应的Trace泳道（可以根据应用包名或上一步中的线程号查找）。选择对应的线程泳道，可以看到详情区包含了线程运行状态，选择Thread States，可以看出Running状态占比非常高。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/xAsOHARjT4updqfVgnJ56A/zh-cn_image_0000002404045197.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=79E784C55C40B6AC2A88E42EFBEE8530135BA19ECA46B1EE29E34B2BCAC8B187)
  查看Slice List，检查是否存在冗余绘制及组件未复用等情况。选择Slice List，发现id为-1的Image一直在执行绘制任务，Occurrences达到了4万多次。然后借助ArkUI Inspector工具进行排查确认组件是否存在冗余绘制情况。关于ArkUI Inspector的使用可参考：[布局分析](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-inspector)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/6YQ-41hfQd2BplTuCJPQLQ/zh-cn_image_0000002370565364.png?HW-CC-KV=V1&HW-CC-Date=20261205T121455Z&HW-CC-Expire=31536000000&HW-CC-Sign=19B7051EB13C199D5CBAD0FE78FC4F341458ED5E8301B86BC740BE0A53A8B7AC)
