---
title: "Viewing App Killed Logs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-faultlog-appkilled
fileName: ide-faultlog-appkilled
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Analyzing Logs and Faults > Fault Analysis"
updated: "2026-12-03 06:51:27"
---
# Viewing App Killed Logs

Since DevEco Studio 6.0.2 Beta1, the **AppKilled** window has been provided to view information related to app termination on the target device. This includes the time of abnormal exit, process name, whether the app was running in the foreground, and the cause. Clicking a record ID in the **recordId** column opens the corresponding detailed fault log.

Refer to [Application Killed Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appkilled-guidelines) if troubleshooting is required.

For 2-in-1 devices and tablets, data of the APP_INPUT_BLOCK and THREAD_BLOCK_6S types cannot be viewed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/hmGcJL-wSF2_LtwzVmtcCg/en-us_image_0000002821743511.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFAC10AEBCCDD948908950FB0AC8B22C5B27FF211371B708054481C706513EB7)

You can filter information by device, app, and abnormal termination reason. Since version 26.0.1, batch filtering by type and filtering by time range are supported. The abnormal termination reasons are classified into three categories: **User-Initiated Actions**, **System Management**, and **App Exception/Crash**. You can click a category name to select all types under it. By default, **System Management** and **App Exception/Crash** are selected.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/wiiGVYBzSb2qcka-iNPyrw/en-us_image_0000002792863608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DFCA094CFEA4A6620FE4DCB34000039DCE3A4A04597A6D0FE087AA261D534EF)

When a new abnormal termination record is generated on the device, DevEco Studio pops up a notification. Click **Jump to Log** to open the **AppKilled** window and view the details.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/DxxkkbKwTZydW43AnKI-dA/en-us_image_0000002821743515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=B74A0F609B9C7FE2B3388D01225D22FEA4561A98937F4004CD45343494F52230)
