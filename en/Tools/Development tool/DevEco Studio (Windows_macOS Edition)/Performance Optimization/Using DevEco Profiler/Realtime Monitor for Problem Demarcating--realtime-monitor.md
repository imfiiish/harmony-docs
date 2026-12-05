---
title: "Realtime Monitor for Problem Demarcating"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/realtime-monitor
fileName: realtime-monitor
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Using DevEco Profiler"
updated: "2026-12-03 06:50:51"
---
# Realtime Monitor for Problem Demarcating

#### Function Description

To resolve performance issues, first monitor the app's runtime status and device resource consumption to preliminarily identify potential performance issues and their locations. DevEco Profiler provides the Realtime Monitor, which can collect multidimensional data in real time, including system events, anomaly events, CPU usage, memory usage, real-time frame rate, GPU usage, temperature, current, power consumption, and network traffic consumption. This helps you check the actual runtime performance of the app and locate hotspots prone to performance issues.

#### Realtime Monitor Panel and Lanes

The left panel is the real-time data display area. This area displays the instantaneous value of each monitored metric, with usage proportions and specific values visualized in pie charts or dashboards for intuitive observation. The right panel displays the change trend of each monitored item over time, using different chart types (such as histograms, bar charts, and line graphs). It helps you quickly identify performance hotspots.

Lanes on the Realtime Monitor page, from top to bottom, include System Events, Anomaly, and CPU, displaying system events, anomaly events, and CPU usage data, respectively, helping you identify performance hotspots of your app from multiple dimensions. The following describes the data of each lane.

1. System Events lane: displays the start, end, and other state statistics of system events within the time window. Three marker shapes are used in this lane:
  - Diamond: indicates the start of an event.
  - Square: indicates the end of an event.
  - Circle: indicates an instantaneous event with no duration.
2. Anomaly lane: displays abnormal events reported by the device.

1. Foreground Ability lane: displays the ability status of the app/atomic service. When the ability is running in the foreground, the ability name is displayed. If no ability is running in the foreground, Background is displayed.
2. CPU lane: The pie chart on the left displays the CPU usage of the current app/atomic service, CPU usage of other processes, and idle CPU usage in the time window. The lane on the right displays the overall CPU usage in the time window. The blue part indicates the CPU usage of the current app/atomic service, and the gray part indicates the CPU usage of other processes.

1. Memory lane: The pie chart on the left displays the memory usage of the current app/atomic service, memory usage of other processes, and unused memory in the time window. The lane on the right displays the overall memory usage in the time window. The blue part indicates the memory usage of the current app/atomic service, and the gray part indicates the memory usage of other processes.
  - Current Process: memory usage of the app/atomic service at the current moment.
  - Other Processes: memory usage of other processes. For versions earlier than 5.1 Release, the cached memory (which is automatically reclaimed by the system) is counted under Other Processes memory.
  - Free: unused memory. Since version 5.1 Release, the cached memory is categorized under Free memory.
    The memory usage shown for the current app reflects its proportional set size (PSS) value. For details, see [Overview](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations-memory). The PSS value shown here is slightly higher than that reported by HiDumper, because HiDumper rounds down its calculations.
2. FPS lane: The dashboard on the left displays the instantaneous frames per second (FPS) of the current device screen. The red, yellow, and green areas indicate whether the frame rate of the screen meets the expected value. The bar chart on the right displays the FPS of the device during each capture. This lane supports data collection only on devices equipped with a hardware screen.

1. GPU lane: The dashboard on the left displays the instantaneous GPU usage of the current device, and the lane on the right displays the overall GPU usage in the time window.
2. Temperature lane: The thermometer on the left displays the current device temperature information, and the lane on the right displays the device temperature information and temperature level within the time window, with data being collected every 3 seconds. Currently, this lane cannot be used for app performance analysis on TVs, 2-in-1 devices, or telematics devices.

1. *Device Current lane: The dashboard on the left displays the maximum current, average current, and latest current of the device (maximum and average currents are calculated based on data within the current time window), and the lane on the right displays the device current information in the time window. The current measured by this lane may not accurately reflect the actual consumption due to charging and discharging processes. To indicate this limitation, the lane name is prefixed with an asterisk (*). To obtain accurate current consumption data, disable charging on the device under Settings > System > Developer options. Currently, this lane cannot be used for app performance analysis on TVs.
2. Energy lane: This lane includes the device's average power consumption percentage of various components (such as CPU, *display, GPU, location, camera, Bluetooth, flashlight, audio, Wi-Fi, and modem) over a period.
  You can select multiple apps from the drop-down list box above the legend, and the total power consumption of these apps is displayed in the lane. The bar chart on the right displays the real-time usage of various components within the time window, and the bar color represents the power consumption percentage of each type of component. The display metric measures the screen current under different brightness levels, but it cannot accurately measure the display current for different color intensities. To indicate this limitation, the metric name is marked with an asterisk (*). Currently, this lane cannot be used for app performance analysis on TVs. The GPU, Location, Camera, and Flashlight power consumption data is not available for wearables. The Location power consumption data is not available for 2-in-1 devices.

1. Network Traffic lane: The dashboard on the left displays the instantaneous uplink and downlink rates of the current device, and the dashboard on the right displays the total uplink and downlink traffic in the time window. The bar chart on the right displays the real-time network traffic consumption in the time window.

FPS, GPU, Temperature, and *Device Current lanes display real-time information about the device in use, rather than information about the app/atomic service.

#### Basic Realtime Monitor Operations

In addition to displaying instantaneous values of metrics across dimensions and their variation trends within the time window, the **Realtime Monitor** page provides multiple interaction modes to help you analyze the data more conveniently, quickly, and granularly.

- Starting or stopping capture
  Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/uSb24Y1cQvOTs19H6G5lSw/en-us_image_0000002792863820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F96B3BD6F3D5752B5080B871AB776611BA202EF8518FBD33ACA9E24BF8E6DB03) or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/bdFv4bMfTIGTKxJakAVZxw/en-us_image_0000002792863818.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=6614E669FA0DFFCABD612E12993B468B8BF17FE762A86BDC8A4540DECDFEF753) on the **Realtime Monitor** tab in the session area or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/bV_hKgLpQkOZjtG0A-Ez4g/en-us_image_0000002821743723.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FF9338CE47DBE909FE0D39752EEBA7938A7371246841C120D9C1ED298D6DB30) or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/RV_tRiTKQRaw5MPKrchyig/en-us_image_0000002793023778.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=39AAFBF4CB8F78EC428CFD16CB6361F5AE608A8CF7289442029124F3A1B3D289) on the toolbar to control the session capture status.
- Filtering lanes
  Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/4Uwjh9vjRwyZtMcw3_UDqw/en-us_image_0000002792863816.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D7F8529D37E0264244C31EBDBF59210AD4F7152A22D27B3A43CE42560869A4A) on the toolbar to filter lanes. Filtering out the lanes excluded from recording reduces the overhead of data collection, but also reduces data analysis dimensions.
- Displaying detailed data
  When you hover over a lane, a time indicator line appears, along with a tooltip showing detailed data for that lane at the current time point. When you hover over the timeline, tooltips display data for all lanes at that moment across the entire **Realtime Monitor** page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/E-d3gwntSXaLMAJBpRzstg/en-us_image_0000002821823729.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7612D628C85B9561D20A704DDF7C1F8A1B3D10F9BC0E3F582466F1E6C2C9AAA)

- Selecting legends
  On the **Realtime Monitor** page, you can select or deselect legends in certain lanes to add or remove data displayed in the lanes. In this way, you can focus on concerned data.

#### Starting Real-time Monitoring and Recording

Connect the device to your PC using a USB cable or via wireless debugging and install your app on the device using DevEco Studio. Then, perform the following steps to check the real-time resource usage of the app:

1. Connect the real device to your PC via [USB](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device#section171436512424) or [wireless debugging](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device#section9315596477). The wireless connection mode is supported since DevEco Studio 6.1.0 Beta1.
2. [Open DevEco Profiler](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-layout).
3. Start the app on your device.
4. In the upper-left corner of DevEco Profiler, select your target device, app, and process. If your app has multiple processes (for example, Extension or Render processes in addition to the main process), manually select the process that you want to monitor.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/SDBhqsrcTUCV9Cl2USRz3A/en-us_image_0000002821743721.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=51FCD1BD1B433D2636FC76A989FD93259F9623FF2830A59AAAC2A2373E4ABE05)
