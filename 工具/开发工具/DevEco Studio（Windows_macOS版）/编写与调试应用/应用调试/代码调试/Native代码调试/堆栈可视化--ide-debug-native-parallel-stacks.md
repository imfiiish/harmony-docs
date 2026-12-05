---
title: "堆栈可视化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-parallel-stacks
fileName: ide-debug-native-parallel-stacks
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:34:23"
---
# 堆栈可视化

在native调试窗口中，点击**Layout Settings**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/qE05TQfCSK2Go8Pyzr6p5A/zh-cn_image_0000002821823051.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0594F1F3993AC06BC6432E9BCF1E92089EBC443671993F6397A27275F41CD293)，勾选**Parallel Stacks**，打开并行栈视图。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/jAG6k2BmQ3ahwpvqJNZXrw/zh-cn_image_0000002821743049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=793D73C9F1ECE9DD17F04B7080863A6F68D84A3B233E6BBDC646F9462A5FC259)

在程序停下时，并行栈视图可以同时展示多个线程的调用栈信息，合并重复调用栈，帮助您更好地理解程序的并发执行情况，以及发现潜在的多线程问题。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/mfC3WmufSfGopmdfoPjjeA/zh-cn_image_0000002821823047.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D38F35D1AD305CBFDF7437B7ACE54D5C8A4C45547C8A1266E6C1AAB3012441B)

#### 调用栈跳转

您可以在视图上对某一个调用栈双击来跳转到对应堆栈，Frames页签中会随之跳转，此时可以查看该堆栈的变量等信息。

#### 线程信息查看

在多个线程合并的位置处悬停鼠标，可以显示这些线程的具体信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/JqgTwAuFRs2VKGn2mEU0JQ/zh-cn_image_0000002793023100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4179B973DA9D9DAB07D34702817D733092E4F04A7731EB421CF1C9682348E8C)
