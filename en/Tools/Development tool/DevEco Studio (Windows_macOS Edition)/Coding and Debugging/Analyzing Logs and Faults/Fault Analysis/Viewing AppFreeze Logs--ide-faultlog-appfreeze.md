---
title: "Viewing AppFreeze Logs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-faultlog-appfreeze
fileName: ide-faultlog-appfreeze
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:24"
---
# Viewing AppFreeze Logs

Since DevEco Studio 6.0.0 Beta2, AppFreeze fault logs can be displayed in a structured manner and filtered. For details about the detection principles and log specifications of AppFreeze logs, see [Application Freeze Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines).

1. Open FaultLog and double-click an AppFreeze log. The Fault Analysis tab is displayed on the right of the Fault Info tab.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/3_jlrMNuTXSFX6hIyygOrw/en-us_image_0000002821823903.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FDD48437D2ADCEC85C9A69249F6214820F00583DA04A1838FF9D909CD4F19A8)
2. Click the Fault Analysis tab to view structured log information.
  - The fields in the upper part of the page map to the fields in the fault log. For details on their mapping relationships, see Fields.
  - The following tabs are available at the bottom of the page:
    - Stacks: displays thread stack information. For details, see Viewing Stack Information.
    - Logs: displays HiLog logs in FaultLog. For details, see Viewing HiLog Logs.
    - Binder Communication: displays inter-process communication (IPC) call information and Binder resource information for each process, corresponding to the peer information (information about the process communicating with the faulty process) in AppFreeze logs. For details, see Viewing Binder Communication Information. This tab has been available since DevEco Studio 6.1.1 Beta1.
    - System: displays device CPU and memory logs in high-load scenarios. For details, see Viewing High-Load CPU/Memory Logs. This tab has been available since DevEco Studio 6.0.0 Beta3.
    - Sampling Stack: displays sampling stack data and marks suspicious stacks. For details, see Viewing Sampling Stack Data. This tab has been available since DevEco Studio 6.1.1 Beta1 and corresponds to the stack information in enhanced AppFreeze logs.
    - 3s/6s Compare: displays the main thread stack logs at the 3s and 6s marks for THREAD_BLOCK_6S AppFreeze issues. For details, see Viewing 3s/6s Stack Logs. This tab has been available since DevEco Studio 6.0.2 Beta1.
    - Main Thread Task Queue: displays the main thread task queue, including historical tasks and tasks to be scheduled. For details, see Viewing Main Thread Task Queue Information. This tab has been available since DevEco Studio 6.1.1 Beta1 and corresponds to the EventHandler information in AppFreeze logs.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/_PiOfeaBQsWOZep8zgqznA/en-us_image_0000002821743899.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BE79B75B77E449AFEC1ADCB4F186E9BF73A81ED9D2560EC6C3D1B8306EC653B)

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
| Freeze type | Freeze type, which corresponds to the **Reason** field in the fault log. |
| Note | In DevEco Studio 6.1.1 Beta1 and later versions, this field appears for AppFreeze incidents triggered by high system load, which corresponds to the **NOTE** field in the fault log. |

#### Viewing Stack Information

The **Stacks** tab displays the stack information in AppFreeze incidents, grouped and collapsed by thread. You can click the expand button to unfold the corresponding thread.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/IBaAxxLUQjq7HyeQI2XQKw/en-us_image_0000002821743901.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=78F25CBCE208D5F7C2CAE136843925EA125E5291593BAB361F31D5AAA86A17E2)

In the figure, the checkbox marked with **1** is for expanding app stacks, and the checkbox marked with **2** is for expanding system stacks. These two checkboxes together form four states, as detailed in the following table.

| Checkbox State | Description |
| --- | --- |
| Neither 1 nor 2 is checked | All threads are displayed, in a collapsed state. |
| Both 1 and 2 are checked | All threads are displayed, in an expanded state. |
| Only 1 is checked | Only app threads are displayed, in an expanded state. |
| Only 2 is checked | Only system threads are displayed, in an expanded state. |

#### Viewing HiLog Logs

The **Logs** tab displays HiLog logs from **AppFreeze** and supports log filtering and searching by log level.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/OBenPTLTRSSVzCbStDtApw/en-us_image_0000002793023956.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C312F577BAD39918FD279BFA894D558C4752DFA65F0F058ECACCE9472F08331)

#### Viewing Binder Communication Information

The **Binder Communication** tab has been available since DevEco Studio 6.1.1 Beta1. It corresponds to [peer information (information about the process that communicates with the faulty process)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#peer-information-information-about-the-process-that-communicates-with-the-faulty-process) in AppFreeze logs.

The tab contains the following content:

①: Displays IPC call information and waiting time, including Binder communication mode, initiating process/thread, and receiving process/thread.

②: Displays Binder resource information for each process, including process ID/name, current IPC request count, started IPC thread count, and maximum IPC thread count. Information is highlighted when process resources are constrained.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/ZEQbdkv9SByJEC5xV_qtDQ/en-us_image_0000002821743895.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B45DF1C0DAD01939A29578AD4ED6B3DC80AC79BED2039DA4FD3BBCA07FB0A14)

#### Viewing High-Load CPU/Memory Logs

The **System** tab has been available since DevEco Studio 6.0.0 Beta3. It displays device CPU and memory logs in high-load scenarios, helping analyze the correlation between high system load and AppFreeze events.

The following figure shows CPU-related logs.

①: The bar chart indicates CPU usage (as a percentage) at corresponding time points.

②: Hovering over the bar chart displays the total CPU usage, the top 5 PIDs sorted by CPU usage, and their respective CPU usage.

③: Selecting a bar in the chart displays the relevant logs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/oCbst4MHRHWBmM8zPw_WRA/en-us_image_0000002793023958.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=34EC9DB58D202D3EAF8AB7603DFBEB2D11E48195249A08F4B6932DDF39B397F8)

The following figure shows memory-related logs.

①: The bar chart indicates memory usage (as a percentage) at corresponding time points.

②: Hovering over the bar chart displays the total memory usage, the top 5 PIDs sorted by memory usage, and their respective memory usage.

③: Selecting a bar in the chart displays the relevant logs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/hnZ0_XbVS0mL3xjzNnKkag/en-us_image_0000002793023950.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=C977DD897E15907B2E2C81CD93280A09E42174EB708F2AA8AE513CABD2FE7BF5)

#### Viewing Sampling Stack Data

The **Sampling Stack** tab has been available since DevEco Studio 6.1.1 Beta1. It displays sampling stack data and marks suspicious stacks, corresponding to the [stack information in enhanced AppFreeze logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#appfreeze-enhanced-log-information-sampling-stack).

For devices with an API version earlier than 26.0.0, configure the following environment variables in the **AppScope/app.json5** file before viewing sampling stack data to obtain enhanced AppFreeze logs. For devices with API 26.0.0 or later, you do not need to configure environment variables.

```
"appEnvironments": [
  {
    "name": "DFX_APPFREEZE_LOG_OPTIONS",
    "value": "mainthread_sampling:enable"
  }
]
```

The **Sampling Stack** tab displays a horizontal bar chart by default, sorted by stack occurrence frequency in descending order. Numbers at the end of each bar indicate occurrence counts, with different colors identifying app and system stacks. Select the corresponding stacks using checkboxes in the upper-left corner.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/dbqbt6vXQHCyB_Hrwl79KQ/en-us_image_0000002792864000.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC9A931AA29DB7AF59FFB2EB4993C23D5041E10F4EAE363458717E2ECA6BBD5F)

Click the button for switching chart types to switch to the stack flame chart, where stack types are color-coded; red indicates abnormal stacks.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/0sgNvC27R8irhfDeAnELZQ/en-us_image_0000002792863992.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=086144DE98CF9EA2C538E352911286C2534AF2F125766365AB420471E4EF7840)

#### Viewing 3s/6s Stack Logs

Since DevEco Studio 6.0.2 Beta1, the **3s/6s Compare** tab has been available. For AppFreeze issues of the [THREAD_BLOCK_6S](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#thread_block_6s-app-main-thread-freeze-timeout) type, this tab displays the main thread stack logs captured at the 3s and 6s time points and highlights potential problematic stack frames.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/csD32vDgSk-mC2LbJPnT9g/en-us_image_0000002792863994.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BF878F4BCA80FF81A285BF88B7185F08C9EAE962E05EE535ECF6E2464F43BB4)

If the AppFreeze issue is not of the THREAD_BLOCK_6S type, the **3s/6s Compare** tab will not be displayed.

#### Viewing Main Thread Task Queue Information

The **Main Thread Task Queue** tab has been available since DevEco Studio 6.1.1 Beta1. It corresponds to [EventHandler information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#general-information-in-the-log-body) in AppFreeze logs and displays the main thread task queue, including historical tasks and tasks pending scheduling.

① **Historical Task Overview**: displays the name, duration, and priority of each task. Normal-duration tasks, long-duration tasks, and currently scheduled tasks are differentiated by color, with unresponsive tasks displayed by default.

② **Scheduled Task Overview**: displays the proportion of tasks across five levels. Clicking the pie chart navigates to the corresponding task details.

③ **Task Details**: supports switching between tabs to view detailed information for historical and pending tasks, with sorting and search capabilities.

④ Time point switching: supports switching between task information at the 3s and 6s marks.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/5GqhkAGkRYaKLEsf1pCQZQ/en-us_image_0000002821823897.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAF5CD92F77BABE2D02C3407955E9ED5601BB2B5A63D8E95B95C210ECF4F693F)
