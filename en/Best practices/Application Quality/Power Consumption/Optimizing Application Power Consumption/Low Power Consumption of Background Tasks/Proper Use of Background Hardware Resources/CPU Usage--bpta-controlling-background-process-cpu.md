---
title: "CPU Usage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-controlling-background-process-cpu
fileName: bpta-controlling-background-process-cpu
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks > Proper Use of Background Hardware Resources"
updated: "2026-11-23 13:53:26"
---
# CPU Usage

CPU usage refers to the percentage of the running time of a process on the CPU to the total time, that is, CPU usage = running time/total time. The maximum usage of a single-core CPU is 100%, and that of a multi-core CPU is the number of cores multiplied by 100%. For example, the maximum usage of an 8-core CPU is 800%.

The system schedules tasks of a process to multiple CPU cores. The CPU usage of the process is the total running time of the process on all cores divided by the total time. For example, if the total running time of a process on all cores in one second is 1.1 seconds, the CPU usage of the process is 110%.

#### Constraints

The single-core CPU usage of a background process cannot exceed 80% for 10 consecutive minutes.

For a transient task, the single-core CPU usage of a background process cannot be higher than 80% during the task execution.

#### Debugging and Verification

1. Connect to the device, open the CLI, and type hdc shell to access the device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/CCd4Tr2VSBaMV3PsJZob2w/en-us_image_0000002824004631.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F42009E764032BB61B0DF4649DB1BF30C5485426CE1DB698CE407FD6143F390)
2. Type ps –ef | grep bundleName to query the process ID of the application usage.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/lwWx-B18SNSGC0tpNN_l4A/en-us_image_0000002823964643.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=08DED8C0CF290B69F930A7EC967B43531C6805A1A27691464C523874D3D9DDEF)
3. Run the top -p xxx command to check the usage of the corresponding process. In the query result, the CPU column shows the real-time process usage. xxx indicates a process ID (PID).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/xt3we8RCQoa9u9_-ocuueQ/en-us_image_0000002824004633.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=F460EA445E13072B74A0D5DAF3CE05309A8612C406A13B87F184F7492015F511)
