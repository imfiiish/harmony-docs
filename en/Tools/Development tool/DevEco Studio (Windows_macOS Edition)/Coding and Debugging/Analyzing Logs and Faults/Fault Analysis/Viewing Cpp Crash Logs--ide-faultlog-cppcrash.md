---
title: "Viewing Cpp Crash Logs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-faultlog-cppcrash
fileName: ide-faultlog-cppcrash
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:21"
---
# Viewing Cpp Crash Logs

Since DevEco Studio 6.0.0 Beta1, Cpp Crash fault logs can be displayed in a structured manner and filtered.

1. Open FaultLog and double-click a Cpp Crash log. The Fault Analysis tab is displayed on the right of the Fault Info tab.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/JqI-aZp9RN61-UiUDei69w/en-us_image_0000002792862836.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAE9351C8EFAB524469199AFFC769C65617DC9029695F1CDB1B1BD270A5A1075)
2. Click the Fault Analysis tab to view structured log information.
  - The fields in the upper part of the page map to the fields in the fault log. For details on their mapping relationships, see Fields.
  - In the lower part of the page, there are:
    - Stacks: displays thread stack information. For details, see Viewing Stack Information.
    - Logs: displays HiLog logs in FaultLog. For details, see Viewing HiLog Logs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/uEQzxQ6AT0ONjVofx351gg/en-us_image_0000002792862832.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A98F684C5BCE862FB4920AE11193EE0681861CF99090B8144AA9257BC733104)

#### Fields

The following table describes the fields on the **Fault Analysis** tab and their corresponding fields in the fault log (**FaultLog**).

| Fields on Fault Analysis | Description |
| --- | --- |
| Occurrence time | Time when the fault log is generated, which corresponds to the **Timestamp** field in the fault log. |
| Analysis time | Time when structured log display is triggered, that is, the time when the log file is double-clicked. |
| Frontend | Whether the app is a foreground app, which corresponds to the **Foreground** field in the fault log. |
| Bundle name | Bundle name, which corresponds to the **Module name** field in the fault log. |
| Device type | Device type. |
| App build number | App build number, which corresponds to the **VersionCode** field in the fault log. |
| App version | App version, which corresponds to the **Version** field in the fault log. |
| Device model | Device information, which corresponds to the **Device info** field in the fault log. |
| System version | System image version, which corresponds to the **Build info** field in the fault log. |
| Abnormal signal | Exception signal, which corresponds to the **Reason** field in the fault log. |

#### Viewing Stack Information

The **Stacks** tab displays the stack information in the fault log, grouped and collapsed by thread. You can click the expand button to unfold the corresponding thread.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/DRmOkZaoS8i9heL0HPpetg/en-us_image_0000002821822739.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=139C67AA19BC3792D4E65BF42D43A557320832B4E547826C66EB1D62DFCA6800)

In the figure, the checkbox marked with **1** is for expanding app stacks, and the checkbox marked with **2** is for expanding system stacks. These two checkboxes together form four states, as detailed in the following table.

| Checkbox State | Description |
| --- | --- |
| Neither 1 nor 2 is checked | All threads are displayed, in a collapsed state. |
| Both 1 and 2 are checked | All threads are displayed, in an expanded state. |
| Only 1 is checked | Only app threads are displayed, in an expanded state. |
| Only 2 is checked | Only system threads are displayed, in an expanded state. |

#### Viewing HiLog Logs

The **Logs** tab displays HiLog logs in **FaultLog** and supports log filtering and searching by log level.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/1wZmnvcVRNu_Xqcst77Yag/en-us_image_0000002821742743.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C49060F08116EA138FE8D254B73843F621D7C936F22B19CC6660F85A4D42B7DB)
