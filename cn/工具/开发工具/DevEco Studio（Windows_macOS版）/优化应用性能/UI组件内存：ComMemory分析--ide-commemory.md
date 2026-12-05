---
title: "UI组件内存：ComMemory分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-commemory
fileName: ide-commemory
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 优化应用性能"
updated: "2026-11-28 01:32:32"
---
# UI组件内存：ComMemory分析

#### 功能介绍

从DevEco Studio 6.1.1 Beta1版本开始，DevEco Profiler新增ComMemory模板，可以分析UI界面各组件内存的分配情况，帮助定位UI组件内存泄漏问题。

ComMemory模板支持的泳道包括：Memory、ArkUI Snapshot、ArkTS Snapshot、All Heap & Anonymous VM、All Heap、All Anonymous VM、System Resources、Graphic Memory。本文介绍ArkUI Snapshot泳道，其他泳道的详细信息请参考对应模板内容。

- Memory、All Heap & Anonymous VM、All Heap、All Anonymous VM、System Resources、Graphic Memory泳道的介绍请参考基础内存：Allocation分析。
- ArkTS Snapshot泳道的介绍请参考内存泄漏：Snapshot分析。

任务分析前，需创建ComMemory分析任务并录制相关数据，操作方法可参考[性能问题定位：深度录制](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/deep-recording)，或在[会话区](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-session)选择**Open File**，导入历史数据。

#### 查看组件树和组件信息

1. 开始录制后观察**Memory**泳道的内存使用情况，在需要定位的时刻单击任务左上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/_BI5lPDZTN-sQcz_4U_JCw/zh-cn_image_0000002821822607.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=87DBBD5755B9B0B5E7516155FCAC5246A6333987E9DB4852C5B1CF37D402D7B4)启动一次快照，一次快照完成后会在**ArkUI Snapshot**泳道出现紫色区块。
  **Details**区域显示当前快照的详细信息，点击**Open**，将在[ArkUI Inspector](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-inspector)中打开相应的.arkli文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/scVdJBXHQCCAIQ6SYVvEjA/zh-cn_image_0000002821742611.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=6071E9BCCB668EB4FCA85127E0800638B9DD4E012C88C7F08AD0AA042B1B9C60)
2. 在ArkUI Inspector中查看组件树。26.0.0版本新增Show Free-Node Components。
  默认勾选**Show Component Size**和**Show Free-Node Components**，Show Component Size显示各组件的内存占用情况，Show Free-Node Components显示游离组件（未在组件树上的组件）。点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/beAFpBaiTx2z3K2cBk_-wg/zh-cn_image_0000002821822611.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=B07E198E89D55D0D4608020FBE4E8BF8375054F17C544770FB69D3985930655D)，勾选**Show Recursive Size**，显示各组件为根的子树的内存占用情况。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/huBIcnR2QFCoBPX30_XBoQ/zh-cn_image_0000002821742623.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7D9B5C0C003CA6E42C6A93B962218C880C2D6F4B579138265BBD5AE16A7D608)
3. 在ArkUI Inspector中查看组件的信息。
  - 在ArkUI Inspector的Memory >Statistics中，查看组件的内存统计信息。
    - Current：当前组件ArkTS内存和Native内存的占用情况。
    - ArkTS：当前组件对应的ArkTS堆快照对象的Retained Size。
    - Native：当前组件新增占用的Native内存。
    - Subtree：当前组件及其子组件的Current内存之和。
    - nativeCount：当前组件存活的Native分配内存个数。
    - arktsCount：当前组件的ArkTS堆快照对象个数。
    - recursive：递归统计信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/LCRsmwIvTLyLByMxwQ0AwQ/zh-cn_image_0000002793022680.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA2E6D1FF7E83E7B9DBC7DADE25C1B1D53526E243201535203202EB36D12708A)
  - 在ArkUI Inspector的Memory > Details中，点击Details中任一项后，打开DevEco Profiler查看显示组件的详情。
    - ShowAllocationDetail：显示当前组件的Allocation详情。
    - ShowSnapshotDetail：显示当前组件的Snapshot详情，系统组件不显示该项。
    - ShowRecursiveAllocationDetail：显示当前组件及其子组件的Allocation详情。
    - ShowRecursiveSnapshotDetail：显示当前组件及其子组件的Snapshot详情。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/tkXQP81SS-KmQoUkBUtmzQ/zh-cn_image_0000002821742615.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C8629175C4BFAC8EBC8EC1A932806EE7A6C262F5CD82B1E828F3AD0AA4469AC)
  - 在ArkUI Inspector的Memory > States中，查看UI组件的状态变量内存。
    memory字段表示该状态变量在对应组件的ArkTS堆快照中的Retained Size，更多请参考[查看UI组件的状态变量](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-inspector#section19923158103412)。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/ErvBQz0NSFi-dq1PPeuAGw/zh-cn_image_0000002793022672.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE7BF3CDF7DDC6A91E6EADF362F7B2C17A684A00AAEC83A425ECBDC1C39C0B9E)
4. 在中间栏点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/IQ07XjwGRHCAH0o8rgYBzQ/zh-cn_image_0000002792862702.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDC787BA533E8EF740D31E5A8C7167D6F8EAF8A833A72F9550204C1767A0FD0E)可以将包含内存信息的组件树快照导出到本地。

#### .arkli文件对比

从26.0.0版本开始，支持对比.arkli文件，通过对比快速定位异常增多的组件。

1. 开始录制后观察**Memory**泳道的内存使用情况，在需要定位的时刻单击任务左上角的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/GL-sGKwYT6qHsORbeTuTSw/zh-cn_image_0000002821822619.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA1627B18DA68EA8C287F9EC276151B515AF6AD8396F0AC9C3B7C52364E395B5)启动一次快照，一次快照完成后会在**ArkUI Snapshot**泳道出现紫色区块。
  **Details**区域显示当前快照的详细信息，点击**Open**，将在[ArkUI Inspector](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arkui-inspector)中打开相应的.arkli文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/ejAy9AaBRSyhpKzSLtR6zg/zh-cn_image_0000002821822623.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DCE48CCF96E68DBFDE9B963C995A2E40621E2787CBBC478C02913217105A086)
2. 当前打开的.arkli文件作为base文件，在Component Tree下拉框选择的.arkli文件作为Target文件，查看两个.arkli文件的比较结果，从比较结果可查看：新增组件（绿色，如Column）、删除组件（红色，如NavBar）、游离组件（灰色，如JsView），及其子组件新增（绿色，如+1576）和删除个数（红色，如-8）。点击异常增多的组件，在右侧属性面板展示组件所在代码文件，点击可跳转至具体代码。
  Target文件需要先点击**Open**按钮在ArkUI Inspector中打开，否则在下拉框中选不到。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/909f2AH0T8Or_RSXoGazsw/zh-cn_image_0000002792862710.png?HW-CC-KV=V1&HW-CC-Date=20261205T121129Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC20DDAD17666D094BA86088CB1949842410D5DA6B6E768946D3EA250E5E7BC7)
