---
title: "GPU Activity Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-gpu
fileName: ide-profiler-gpu
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization"
updated: "2026-12-03 06:50:25"
---
# GPU Activity Analysis

#### Function Description

Since DevEco Studio 6.0.0 Beta3, DevEco Profiler provides a GPU template to display detailed information about the usage of GPU hardware modules. This information helps identify the root causes of low GPU utilization and performance bottlenecks in executing graphical and computational workloads.

The GPU template supports the following lanes: Counters, ArkTS Callstack, Callstack, CPU Core, and Process. This section describes the Counters lane. For details about other lanes, see the corresponding template.

- For details about the ArkTS Callstack and Callstack lanes, see Basic Time Analysis: Time.
- For details about the CPU Core and Process lanes, see CPU Activity Analysis.

#### Constraints

- Currently, this feature is available only in the Chinese mainland.
- Only phones are supported.

#### Procedure

1. Create a GPU analysis task and capture related data. For details, see [In-depth Capture for Problem Locating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording).
  For the GPU analysis task, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/3enUHXN6RL2Jqo8nEMY77Q/en-us_image_0000002792862856.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=E309DB87ED9604BD3ABA6C96576AA319200BAB725F41B951BCCBE9E05DC30F3C) to select the lane to capture before starting the capture. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/cwk6o5O8ROKsSC1OUI9-3w/en-us_image_0000002821742765.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C742DAA359DF6A159DBE2A84343EA50DFF524C8D471EA0ABBBCE303E9284060F) on the toolbar to set the sampling interval, ranging from 1 ms to 1000 ms. The default interval is 10 ms.
2. The Counters lane displays the GPU usage of the current device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/dgSQBIDATAC-3TLw0_kvmA/en-us_image_0000002821822767.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7BEC2674D6C14FCD6A51DFC5F5B73ADDB198FDAC1418EB72088AA4A19A638DC)
3. Expand the Counters lane. The sub-lanes display GPU activity information, including counters_gather, the frequency of executing commands on the GPU, and the duration of command execution. For details about the sub-lanes except counters_gather, see [GPU Counters](https://developer.huawei.com/consumer/en/doc/Tools-Guides/gpu-counters-0000001886127538).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/YissIzcLRy2oyHT3JVr9aw/en-us_image_0000002821742767.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=04ADC2B57BC65334850D02B4A0D115ECB3A5E5EE6E79AF007E6237940A165DF1)
4. The counters_gather sub-lane displays the usage of each CPU core by the thread. Click a time slice in the running status. The running details of the thread in the time slice are displayed, including the start time, duration, running status, frequency, thread priority, process to which the thread belongs, thread to which the thread belongs, thread's previous runtime status, and thread's next runtime status. You can navigate to the thread's previous or next runtime status.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/6KWo1EFaSdOacW9mv-_WFA/en-us_image_0000002792862860.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD65C1827A55256BCE2A1F88BD4D810790FBBE269202E1BF6373212AB1B1BDC0)
5. Drag to select the counters_gather sub-lane to view the statistics for the selected time range, including thread status statistics, CPU single-thread usage, and thread load data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/ZrO2KiWgRj2Wxjix6-fg1g/en-us_image_0000002792862862.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1199DB14A70FA629A38F2BD762FDAF049F93ED32ED5D72F9B3F135CDCA1063D4)
