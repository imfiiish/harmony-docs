---
title: "Energy Consumption Diagnosis: Energy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-energy
fileName: ide-profiler-energy
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization"
updated: "2026-12-03 06:50:23"
---
# Energy Consumption Diagnosis: Energy

#### Function Description

Since DevEco Studio 5.1.0 Release, DevEco Profiler provides the Energy template that helps diagnose and optimize energy usage during app runtime. This template offers insights into the following: energy consumption of different components, device temperature, and abnormal energy consumption frames.

The Energy template supports the following lanes: Energy Anomaly, Temperature, Energy, Frame, ArkTS Callstack, Callstack, CPU Core, and Process. This section describes the Energy Anomaly, Temperature, and Energy lanes. For details about other lanes, see the corresponding template.

- For details about the Frame lane, see Frame Analysis.
- For details about the ArkTS Callstack and Callstack lanes, see Basic Time Analysis: Time.
- For details about the CPU Core and Process lanes, see CPU Activity Analysis.

- Currently, the Energy template cannot be used to analyze app performance on TVs.
- Before analysis, create an Energy analysis task and capture related data. For details, see In-depth Capture for Problem Locating. Alternatively, click Open File in the session area and import historical data.

#### Locating Energy Consumption Issues

After the capture ends, wait for data processing to complete. By default, three energy consumption lanes will be displayed: Energy Anomaly, Temperature, and Energy.

**Energy Anomaly lane**

Highlights abnormal frames related to energy consumption. Currently, this lane cannot be used for app performance analysis on wearables or 2-in-1 devices. 2-in-1 devices have been unsupported since version 26.0.0.

- Hover over the lane to view the counts of idle rendering frames (RS Empty Run), frames where DSS is bypassed for direct GPU rendering, causing higher power usage (GPU Consumption), UI idle runs (UI Empty Run), and abnormal high CPU load events (High CPU Load). The Details panel below displays the energy anomaly details within the selected range, including anomaly type, start time, end time, description, cause, and count.

- Click the corresponding anomaly type (RS Empty Run, UI Empty Run, or GPU Consumption), and the More panel on the right displays information of such anomaly frames, including VSyncId and frame duration. Click the redirection button in the RS Empty Run or GPU Consumption row to go to the corresponding frame in the Frame lane. You can view the page layout of components and identify components with energy consumption issues by referring to Viewing the Page Layout of a Specified Frame. Click the redirection button in the UI Empty Run row to go to the Callstack lane.
- Click the anomaly type High CPU Load, and the More panel on the right displays information of such anomaly frames, including the process ID, thread ID, and load value. You can click the redirection button to go to the call stack of the corresponding thread.

**Temperature lane**

Displays the temperature of the entire system. Currently, this lane cannot be used for app performance analysis on 2-in-1 devices.

- Hover over the lane to view the temperature and temperature level within the corresponding time range. This helps you determine whether the temperature increases significantly and further locate the energy consumption issues. The Detail panel below displays the maximum, minimum, and average temperatures within the selected time range.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/zfSmCg-uQOKi0fE1vjwxLw/en-us_image_0000002793022814.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0066465805540FC59ED8DE8D3F54DED040824CEA8E4693B8AB0EEDBB519CFC64)

**Energy lane**

Displays the energy consumption of each component and the current of the entire system.

- The Energy lane allows you to view the power consumption of specific components within the capture range, including CPU, *Display (screen display), GPU, Location (location module), Camera (camera module), Bluetooth (Bluetooth module), Flashlight (flashlight module), Audio (audio module), Wifi (Wi-Fi), and Modem (signal module). *Device indicates the current consumption of the entire system.
- Select the data in the Energy lane. The details within the selected time range are displayed in Energy Detail. You can further analyze the data based on the call stack information in the Callstack lane and the energy consumption of different components.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/_BvQeglASDKcZo4vYM9YGg/en-us_image_0000002793022810.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB1DE198E16D064F2ACC705ACAFD8B74DACA8E25BC849EDE885E85F8D0DDC534)
