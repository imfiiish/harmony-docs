---
title: "FaultLog"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-fault-log
fileName: ide-fault-log
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:16"
---
# FaultLog

When an app process is terminated due to an error, the app throws a fault log to report the cause of the crash. You can analyze the fault log to locate the cause and the code that causes the crash.

Fault logs are automatically collected by the system from devices. They are classified as follows:

- AppFreeze
- CPP Crash
- JS Crash
- System Freeze
- ASan
- HWASan
- TSan
- UBSan

In debugging mode (debug or attach), DevEco Studio shields the timeout detections such as App Freeze and System Freeze of the project to prevent the debugging from being affected by timeout detections.

Currently, the following types of App Freeze faults can be shielded:

- THREAD_BLOCK_3S/THREAD_BLOCK_6S: The main thread of an app is suspended for 3s or 6s.
- APP_INPUT_BLOCK: The input response times out.

The following types of App Freeze faults can be shielded:

- LIFECYCLE_TIMEOUT: The lifecycle switchover of an app or ability times out.

#### Viewing Fault Logs

#### Viewing Historical Fault Logs of a Device

Open the **FaultLog** window. All the fault logs thrown by the selected device are displayed.

The fault logs displayed in the left pane are organized in the app/atomic service bundle name > fault type > fault occurrence time structure. After you select a fault occurrence time, the detailed fault information is displayed in the right pane.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/O0OTSc4VRuaUfSQu8asR9Q/en-us_image_0000002792863822.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DEF4B9373728152A1D1EFCBC70ED2E5755C61DA92876440DE6EF37C5470430C)

#### Viewing Real-Time Fault Logs of a Device

When a fault is thrown by a device, DevEco Studio displays a message. You can click **Jump to Log** to view the log information in the **FaultLog** window.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/tq5uVXK5R52teXG2byH8Jg/en-us_image_0000002821743729.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=F80A8AE8E6D5085B8E316450024E3D7DDB3C51CF35A4B55ABC101C01ACC65F99)

#### Locating the Error Code

If the link or offset address in the stack trace information in the thrown fault log points to a line of code of the current project, a hyperlink is provided. You can click the hyperlink to go to the code line.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/QI6WnP7RTGSBVs7nhy9oFg/en-us_image_0000002792863824.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ABFFF80917521FB6D984F4AD82E6A52035930560A8AE56DD6CC18B8C7972820)

#### Exporting Fault Logs

You can export fault logs locally for further analysis. Export fault logs of the selected node or all fault logs as required.

- To export logs of a fault type:
  - Right-click the selected node and choose Export FaultLog from the shortcut menu.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/g0sS8JnzRjW17FV0jjXXRA/en-us_image_0000002821743733.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA07F5C960DD3F766C24D93717CA05120679FC3BD2FE6F8C3DD6912650A72DBA)
  - Click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/EKqsr-bcTMCkAtPA6eRtVA/en-us_image_0000002793023786.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E5EF9F58880842A208A6EB8652475B9C9A292FB08A21607110447D5D75828ED) Export FaultLog button and select Export Selected FaultLog.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/BFVruNCeQMyz7jpxwBi3BA/en-us_image_0000002821823735.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FE3F6B9542D92584594C58F3E2A199A6531D9B502F187FC2399FF424A2BC568)
- To export all fault logs, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/04XAF8TPTdensuTXv1wgoQ/en-us_image_0000002821743727.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6B80C3D52C4F5C65834077FDDC8E045D1AAE7F5BB02AC25974EB905B4346C22) Export FaultLog and select Export All FaultLog.
