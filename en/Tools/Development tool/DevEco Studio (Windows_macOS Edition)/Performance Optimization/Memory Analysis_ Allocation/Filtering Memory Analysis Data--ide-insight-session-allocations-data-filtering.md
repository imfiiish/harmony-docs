---
title: "Filtering Memory Analysis Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations-data-filtering
fileName: ide-insight-session-allocations-data-filtering
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Memory Analysis: Allocation"
updated: "2026-12-03 06:50:54"
---
# Filtering Memory Analysis Data

Multiple data filtering methods are provided during allocation task analysis, helping you narrow down the analysis scope and accurately locate performance problems.

#### Filtering by Memory Status

Since DevEco Studio 6.0.2 Beta1, filtering of memory status information is supported for the Native Allocation and Graphic Memory lanes.

Since DevEco Studio 6.1.0 Beta1, filtering of memory status information is supported for the All Heap & Anonymous VM, All Heap, All Anonymous VM, System Resources, and Graphic Memory lanes.

In the drop-down list in the lower-left corner of the details panel, you can select a memory status filter:

- All Allocations: The details panel displays all memory allocation information within the selected period.
- Created & Existing (default): The details panel displays memory that was allocated but not released within the selected period.
- Created & Released: The details panel displays memory that has been released within the selected time range.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/LmcIbCyXQlq544J2Otf9FA/en-us_image_0000002821823829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B25364E627DDF3EE159C57A0054572A712A48169C327D311DC8ECF0D6781B9D0)

#### Filtering by Statistics Mode

On the **Statistics** tab of the All Heap & Anonymous VM, All Heap, All Anonymous VM, System Resources, or Graphic Memory lane, you can select **Native Size** to choose a statistics mode for filtering data.

- Native Size: The details are displayed based on the object memory.
- Native Library: The details are displayed based on the .so library of the object.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/v9-h-dAcQRmDSmAilt-Z8A/en-us_image_0000002792863918.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=344BCEDF2B38D77870DBA2CF32169B0A28E15DA9B6FB28D4A8A0D328F09A7863)

#### Filtering by .so Library

In non-statistics mode, on the **Allocations List** tab of the All Heap & Anonymous VM, All Heap, All Anonymous VM, System Resources, or Graphic Memory lane, click **Click to choose** to select the target .so library. This filters the data to display only information related to the selected library.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/NXukZVWSSy-5H8bDYUiZpw/en-us_image_0000002793023870.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=20BC4983869D6726E9F4DCF33BECCEF660C808BA6B232AED95301D4F305ED8BB)

#### Filtering by Search

On any tab of the All Heap & Anonymous VM, All Heap, All Anonymous VM, System Resources, or Graphic Memory lane, enter the item to search as prompted to navigate to the relevant content. Click **<** or **>** in the search box to display the details of each search result in sequence.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/2ns89iIeQB-LhfzO1VGgZA/en-us_image_0000002792863922.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBABD7985E8787084CE33610BD9484314180E8B49D540DE56F5233CC1DB667B3)

#### Filtering by Stack

On the **Call Trees** tab of the All Heap & Anonymous VM, All Heap, All Anonymous VM, System Resources, or Graphic Memory lane, you can filter memory allocation stacks using the **Call Trees** and **Constraints** drop-down lists at the bottom.

The **Call Trees** drop-down list provides the following filter criteria:

- Separate by Allocated Size: separates identical memory allocation stacks by their individual allocation sizes. This criterion is not available in the System Resources lane.
- Hide System Libraries: hides system stacks in memory allocation stacks.

The **Category** field indicates the function call type. The call stack types are classified as follows:

- ArkTS: ArkTS code calls
- Node-API: Node-API code calls
- Native: native code calls
- Native(G): native-allocated Global Handle calls (added in DevEco Studio 6.1.0 Beta2)
- Native(L): native-allocated Local Handle calls (added in DevEco Studio 6.1.0 Release)
  For each type, the bright color indicates developer-customized code, while gray indicates system-provided code.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/pr1uqUUWTw-sDr3DgAbw9w/en-us_image_0000002821823821.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=616792D0408CA4FDD4A8D83A697D2CB6817241B01CF8218F9F2E43F75EFCB540)

The **Constraints** selection box provides the following filter criteria:

- Count: filters the stack information based on the number of memory allocation times.
- Bytes: filters the stack information based on the specified memory size requested.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/Q1ZtHlcuRlKHuuWaPyF5uw/en-us_image_0000002821743825.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=35E6174E5F7D8ABF491DDA71E756CEC423281DA2CAFB96BB8BD10A79D36F6199)

In the **More** area on the **Call Trees** tab, you can click the hide button next to **Heaviest Stack** to determine whether to display the system stack in the maximum memory allocation stack. The System Resources lane does not contain the **Bytes** field.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/xm6Rb1Q5TPGoctqYG9W4Iw/en-us_image_0000002821743819.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5C35ACD1544CBC231C06E11FFFC56D03B072984252534E9E16CF97D4A97E79A)

On the **Call Trees** tab, you can click **Flame Chart** at the bottom to switch to the flame chart view.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/D00OXfDPRT249rxc5z9isQ/en-us_image_0000002821743817.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B77D23CA39A9DA8BD30F0C3C820756756305B6ACF950F4D19653101C4B396A0C)
