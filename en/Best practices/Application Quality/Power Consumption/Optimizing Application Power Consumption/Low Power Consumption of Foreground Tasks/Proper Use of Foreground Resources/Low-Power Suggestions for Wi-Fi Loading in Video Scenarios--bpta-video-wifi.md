---
title: "Low-Power Suggestions for Wi-Fi Loading in Video Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-video-wifi
fileName: bpta-video-wifi
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:28"
---
# Low-Power Suggestions for Wi-Fi Loading in Video Scenarios

#### Suggestions

For video data caching, it is recommended the data be downloaded every 20 seconds for 3 to 5 seconds each time to avoid increased Wi-Fi power consumption due to continuous low-traffic downloads.

#### How to Develop

Call **setHandoverCb()** of the system to cache videos in aggregation mode as follows:

1. To listen for the system takeover status, register the system handover start callback, with parameters **HandoverStartCb startCb** and **HandoverCompleteCb completeCb**, to receive change notifications.

setHandoverCb(HandoverStartCb startCb, HandoverCompleteCb completeCb);

2. When an application needs to use a network link for a short period of time, the expected earliest begin time and the tolerable latest time need to be provided. The system aligns the time of multiple applications and restores the network within a period of time. **transDesc** contains the expected earliest time and the tolerable latest time.

setTransDesc(transDesc);

3. If an application has a low-priority service that does not affect basic functions, for example, uploading logs, the application can identify the request in the data sending request. The system then schedules the request in a unified manner. The flag bit for the system to control delegation is transferred in **out**.

send(out);

#### Debugging and Verification

For file downloads of the same size, two methods are available: aggregated downloading and continuous low-traffic downloading. The relationship between data packages and time is as follows:

1. Aggregated downloading
  - Pattern: downloading every 20 seconds for 3 to 5 seconds each time.
  - Wi-Fi component behavior: remaining in idle state for most of the time.
  - Measured power consumption: 35 mA.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/r6D-qpdgTJeDzZ1w7TjZLw/en-us_image_0000002824005097.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=8497C040C984CFA9F9F47730758E0D703521669E68D3F3BBD78BB7FB64125E1D)
2. Continuous low-traffic downloading
  - Pattern: downloading every 1 second.
  - Wi-Fi component behavior: reduced idle time.
  - Measured power consumption: 55 mA.
  To avoid high Wi-Fi power consumption caused by continuous low-traffic downloading, applications should adopt aggregated downloading.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/Aha3VgCVQaqxjEwGFkHnkw/en-us_image_0000002795405124.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=76F9B0E27E4F3FE81375A33D855EB0FC6559950CACCA7CB9B6BBA82942C375B1)
