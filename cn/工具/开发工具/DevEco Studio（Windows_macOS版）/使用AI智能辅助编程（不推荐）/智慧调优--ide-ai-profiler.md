---
title: "智慧调优"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ai-profiler
fileName: ide-ai-profiler
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐）"
updated: "2026-11-28 01:32:36"
---
# 智慧调优

DevEco Studio的Profiler工具中已集成智慧调优能力，支持通过自然语言交互，分析并解释当前实例或项目中存在的性能问题，帮助开发者快速定位影响性能的具体原因。

从DevEco Studio 6.0.0 Beta1版本开始，支持对Launch冷启动问题和Frame卡顿丢帧问题进行智慧调优分析。

从DevEco Studio 6.0.0 Beta3版本开始，支持对Allocation内存分配问题和Snapshot内存堆快照问题进行智慧调优分析。

从DevEco Studio 6.0.2 Beta1版本开始，增加了OOM内存溢出场景的分析能力，主要包括ArkUI组件、NAPI、闭包等内存问题场景。

从DevEco Studio 6.1.0 Beta1版本开始，增加了Snapshot对比场景的分析能力，主要包括监听事件、动画资源、泄漏次数分析等内存问题场景。

从DevEco Studio 6.1.0 Beta2版本开始，支持在智慧调优中使用和切换模型。

#### 操作步骤

1. 首次使用请先根据界面提示完成CodeGenie授权登录。当前支持如下两种开启方式：
  **方式一：**若Launch、Frame、Allocation、Snapshot模板已录制完成，点击**Session**窗口中该条会话上的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/oauQ1iXqQve4qSZDHRzJrQ/zh-cn_image_0000002821742665.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6873582FF7932691BFD5382DFEB8A2A7D412B302F78CC6DE742F58874B60489)图标，即可开始智慧调优分析。录制方法具体请参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/b16v3DKWSo61-ihc69TUOA/zh-cn_image_0000002821742661.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF3995CE62301480EA2B9717D9925580ADE7936434CF7B561012057E779ED6BE)
  **方式二：**切换至**Assistant**窗口，点击**Create Session**开始录制调优任务；或点击**Open File**按钮导入已有的调优数据文件，当前支持导入的文件类型包括.insight、.heapsnapshot、.rawheap。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/CdS8ymAhQICwJto0O_UNxg/zh-cn_image_0000002792862756.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=41EE91B66E8889D4ED44688BE9FC78C36E4E6F0DD99FB8F0182F3AA8DD2CE0FA)
2. 对于方式二，在**Assistant**页面，点击**Create Session**按钮，从**Launch**、**Frame**、**Snapshot**、**Allocation**中选择一个分析模板。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/sT3BpGc3TuSvEzxEFioevA/zh-cn_image_0000002793022728.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=069D4CE1748957F62A392C370A96593F197427D9D578FE04632703753E411702)
  使用Snapshot模板对堆快照问题进行分析时，支持在对话框中选择单个Snapshot分析，或选择两个Snapshot进行对比分析。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/jcD1T45oRRCWyKJV-rXH2A/zh-cn_image_0000002792862760.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA40205F4CDD3D8E783B83538388D4D05F59DB4CCEB160968DB0F2A8E0F9D567)
3. 以Allocation为例，录制新的调优任务或导入本地已有的调优数据模板文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/7F86yJHDSTuNmcMJGf1JRg/zh-cn_image_0000002792862766.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=504012B09BB0B773BC042FBACA9AEB16FE699FCACCA4454B83A40FD17D1E6B56)
4. 等待AI完成初步分析。左键点击高亮的泳道名称，点击**Analyze**进一步分析该阶段的具体内存信息，点击**View Lane**在右侧查看具体的泳道信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/VrIEaT1WSTO_ruwD0Nc0KQ/zh-cn_image_0000002792862754.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=95751BCFD108938C077C2718D29BE0BC931B9E9A8D444BB162A78F5EC2E43101)
5. 点击**Analyze**后，逐步深入挖掘当前异常场景，找到影响性能的可能原因。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/BHBaNwOPTfKijTXHlZC9pA/zh-cn_image_0000002793022730.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=5086A9AD57DF715CC8E93FDEF4B9CEE34E1EAA716A1DD1690E1C5C39A7D3FF93)
