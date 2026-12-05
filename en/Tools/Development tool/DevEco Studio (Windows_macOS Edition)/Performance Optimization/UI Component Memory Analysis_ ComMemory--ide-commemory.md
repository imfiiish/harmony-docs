---
title: "UI Component Memory Analysis: ComMemory"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-commemory
fileName: ide-commemory
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization"
updated: "2026-12-03 06:50:22"
---
# UI Component Memory Analysis: ComMemory

#### Function Description

Since DevEco Studio 6.1.1 Beta1, the ComMemory template has been added to DevEco Profiler for analyzing memory allocation of UI components, helping locate UI component memory leaks.

The ComMemory template supports the following lanes: Memory, ArkUI Snapshot, ArkTS Snapshot, All Heap & Anonymous VM, All Heap, All Anonymous VM, System Resources, and Graphic Memory. This section describes the ArkUI Snapshot lane. For details about other lanes, see the corresponding template.

- For details about the Memory, All Heap & Anonymous VM, All Heap, All Anonymous VM, System Resources, and Graphic Memory lanes, see Memory Analysis: Allocation.
- For details about the ArkTS Snapshot lane, see Memory Leak Analysis: Snapshot.

Before analysis, create a ComMemory analysis task and capture related data. For details, see [In-depth Capture for Problem Locating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording). Alternatively, click **Open File** in the [session area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-session) and import historical data.

#### Viewing the Component Tree and Component Information

1. After the capture starts, observe the memory usage in the Memory lane. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/nFB6hNyfTb-Deol75tSKqQ/en-us_image_0000002821822607.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=5367E6E8F723BF419A7442DC1FEA9658CC92E73AA82F50D8EA7787AB27DBBF0C) in the upper-left corner of the task to start a snapshot when necessary. Once the snapshot is complete, a purple block appears in the ArkUI Snapshot lane.
  The **Details** panel displays the details of the current snapshot. Click **Open** to open the corresponding .arkli file in [ArkUI Inspector](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-inspector).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/bXBBgnutTOaW_7pBZtGdNA/en-us_image_0000002821742611.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B98010D713AFDF4AFE3C729719BE03165C90A28502B421ABFD20AAD86D02706)
2. View the component tree in ArkUI Inspector. **Show Free-Node Components** is available since version 26.0.0.
  **Show Component Size** and **Show Free-Node Components** are selected by default. **Show Component Size** displays the memory usage of each component. **Show Free-Node Components** displays free-node components (components not in the component tree). Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/XImuGk1vThGCYZdJLPffjg/en-us_image_0000002821822611.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1EA2D6B86A5CC5EEBD1298DA4F7BFC334767213262AC8232FF2BB6952647723) and select **Show Recursive Size** to display the memory usage of subtrees rooted at each component.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/tJuUZKERRvaiynekpv1S2Q/en-us_image_0000002821742623.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6666808FD802A727D6D699C9490291CF03798C7DD295B04934A708DFFA826AE8)
3. View component information in ArkUI Inspector.
  - In ArkUI Inspector, choose Memory > Statistics to view the memory statistics of components.
    - Current: ArkTS memory and native memory usage of the current component.
    - ArkTS: retained size of the ArkTS heap snapshot object corresponding to the current component.
    - Native: native memory usage of the current component.
    - Subtree: total current memory usage of the current component and its child components.
    - nativeCount: number of currently alive native memory allocations for the current component.
    - arktsCount: number of ArkTS heap snapshot objects for the current component.
    - recursive: recursive statistics.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/BSOZqXrmS9mN6kEwLYFslA/en-us_image_0000002793022680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E9DC277089DB8B4949B3DF2EABBB17A5CB47716E1CF28B1139D75EF10B9B0E6)
  - In ArkUI Inspector, choose Memory > Details. Click any item in Details to open DevEco Profiler and view the component details.
    - ShowAllocationDetail: displays the allocation details for the current component.
    - ShowSnapshotDetail: displays the snapshot details for the current component. This option is not available for system components.
    - ShowRecursiveAllocationDetail: displays the allocation details for the current component and its child components.
    - ShowRecursiveSnapshotDetail: displays the snapshot details for the current component and its child components.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/_mAyJMNTRfCB9vcB9rasuw/en-us_image_0000002821742615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FD7C4FDCD772CF65813F0C462870F1097ED6F73E05A7CD7584D78C42524B7F2)
  - In ArkUI Inspector, choose Memory > States to view the state variable memory of UI components.
    The **memory** field indicates the retained size of the state variable in the ArkTS heap snapshot of the corresponding component. For details, see [Viewing State Variables of UI Components](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-inspector#section19923158103412).
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/v9oqqELTToKxOoOoU8jiTQ/en-us_image_0000002793022672.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=16C32BB9B7084E4C9CDBCC13B38AC7850AFAF1050BB7112668D72D0CA0FDD13F)
4. In the middle pane, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/yUtVdVxMR-mB2mkCishlkg/en-us_image_0000002792862702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EEBF1B7BB73FE5970DEE0E8D6906A82F283751BAE39A1B2BD9161548C6313F1) to export the component tree snapshot containing memory information to local storage.

#### Comparing .arkli Files

Since version 26.0.0, .arkli files can be compared to quickly identify components with an abnormal increase in count.

1. After the capture starts, observe the memory usage in the Memory lane. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/jP3yrQAWTGK9Ij1xx-qAYg/en-us_image_0000002821822619.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F235F9EF30129F62125FF8970A83298F7CA032F4C96520101BF3D24E9A5DC8E) in the upper-left corner of the task to start a snapshot when necessary. Once the snapshot is complete, a purple block appears in the ArkUI Snapshot lane.
  The **Details** panel displays the details of the current snapshot. Click **Open** to open the corresponding .arkli file in [ArkUI Inspector](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-inspector).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/HS8M0NomROiE54FqNGszPQ/en-us_image_0000002821822623.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD8BA98F49DA55183AE72F70F915648537A530F1CEE86ECE5D260BAB3F34F230)
2. The currently opened .arkli file serves as the base file. Select another .arkli file from the **Component Tree** drop-down list as the target file for comparison. The comparison results include added components (in green, for example, **Column**), deleted components (in red, for example, **NavBar**), free-node components (in gray, for example, **JsView**), the count of added child components (in green, for example, **+1576**), and the count of deleted child components (in red, for example, **-8**). Click a component with an abnormal increase in count. The right-side **Attributes** panel shows the code file where the component resides; click to jump to the specific code.
  The target file must first be opened in ArkUI Inspector by clicking **Open**. Otherwise, it will not appear in the drop-down list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/wLOAdS1WQ5CpuofvSonojA/en-us_image_0000002792862710.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8215141C323BB5B9FD9CB48A85789F3ED3B06E53AA4BD85ECDF5BB39D68434B)
