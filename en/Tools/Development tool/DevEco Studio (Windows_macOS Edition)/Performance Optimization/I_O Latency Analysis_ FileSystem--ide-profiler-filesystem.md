---
title: "I/O Latency Analysis: FileSystem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-filesystem
fileName: ide-profiler-filesystem
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization"
updated: "2026-12-03 06:50:27"
---
# I/O Latency Analysis: FileSystem

#### Function Description

During app development, file-system I/O latency may increase due to frequent thread switching or high disk load. Since version 26.0.0, DevEco Profiler introduces the FileSystem template. You can use it to locate I/O latency issues based on the read/write latency of logical and physical I/Os of the app and the entire device (all apps on the device).

The FileSystem template supports the following lanes: APP Name IO, FileSystem IO, Callstack, and Frame. This section describes the APP Name IO and File System IO lanes. For details about other lanes, see the corresponding template.

- For details about the Callstack lane, see Basic Time Analysis: Time.
- For details about the Frame lane, see Frame Analysis.

- Before analysis, create a FileSystem analysis task and capture related data. For details, see In-depth Capture for Problem Locating. Alternatively, click Open File in the session area and import historical data.
- The Callstack lane collects data only when the app triggers logical I/O reads and writes.

#### Constraints

Only 2-in-1 devices are supported.

#### Viewing App-Level I/O Latency Statistics

The App Name I/O lane displays the cumulative operation counts and corresponding number of bytes for each of the following operations of the debugged app: logical reads, logical writes, and physical read-write operations. The specific statistical items are as follows. All statistical items are displayed by default. To hide an item, clear the corresponding checkbox in the upper-right corner of the APP Name IO lane.

- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/5lPh7TZORK-7IO1jZHRBTQ/en-us_image_0000002821742793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=145E39AEA419AE06F7353DDD8B346CABACBFD95752084E20807A6EF7B83CA2E7) Logical Write Bytes: cumulative operation count and total number of bytes for logical writes.
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/JRkX107cRNO6aA5z0bgeag/en-us_image_0000002821822787.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B77DDEBDF1081BC25F826A340762FDC1CCE7177866A6F5CBEADFBF471BB46C0) Logical Read Bytes: cumulative operation count and total number of bytes for logical reads.
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/rI3CkCgZSvmyC2GJ9inOOQ/en-us_image_0000002821822781.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F62DD1B99DCD81DB333431E9E29E8041D41A0DCF2027CB81B26C1E2FAFC8ECBF) Physical Write/Read Bytes: cumulative operation count and total number of bytes for physical read-write operations.

Select the main lane APP Name IO and view the statistics for the selected time period in the

Statistics

and

Details

panes.

- Statistics: displays I/O statistics grouped by process for the selected time period, including the process information, I/O type, cumulative operation count, total number of bytes, minimum latency, maximum latency, average latency, and latency variance.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/CVIWleoOSZqMC2umFFeYOQ/en-us_image_0000002792862882.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E519F1668C85FE081D76D21350EE3F36C43F140C464708C6127C154FFBDEBA1)
- Details: displays detailed I/O data, including the start time, process information, thread information, I/O type, single-operation latency, and number of bytes involved in a single operation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/2HYri1DrTG-LooXHcSbSQw/en-us_image_0000002821742773.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D47777F40951DF4A30DDBC9A6C97833154CCB2AA2A8A19731F6B1583C0B5B07)

The main lane consists of three sub-lanes: Logical Writes, Logical Reads, and Physical Writes/Reads. Logical Writes displays detailed data of app-level logical writes, Logical Reads displays detailed data of app-level logical reads, and Physical Writes/Reads displays detailed data of app-level physical read-write operations. You can click a bar within a sub-lane or drag to select a sub-lane to view specific statistics.

- Click a bar within a sub-lane. The Slice Detail pane displays detailed data, including the I/O start time, associated process, associated thread, I/O type, single-operation latency, and number of bytes involved in a single operation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/fJHX9IalRI6NReQ8FjQGEw/en-us_image_0000002793022844.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BE9EC248A1D8DD7E249C63CE9C2CBD82A9CFD2B363F00028F68238093A963A1)

- Drag to select a sub-lane. The Details pane displays detailed data within the selected time period, including the I/O start time, process information, thread information, I/O type, single-operation latency, and number of bytes involved in a single operation.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/sIuvEZ0WQX6HTM8IsJeMJw/en-us_image_0000002821742785.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C51B0016F330202797C36FBEBDC172B4D316B9CDD22D8F386B0D34BB3751A18)

#### Viewing Device-Level I/O Latency Statistics

The File System I/O lane displays the cumulative operation counts and corresponding number of bytes for each of the following device-level operations: logical reads, logical writes, and physical read-write operations. The specific statistical items are as follows. All statistical items are displayed by default. To hide an item, clear the corresponding checkbox in the upper-right corner of the File System IO lane.

- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/HkydZHMISLS-L0BCc_eKRA/en-us_image_0000002821742789.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A253343FB8CABCA9A73A32C9DBBE4BE03ED5B51308BE2CA810DB91CEDC3CBE57) Logical Write Bytes: cumulative operation count and total number of bytes for logical writes.
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/gWr-m4YbR3GqUGcjS0noRw/en-us_image_0000002821742795.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1B6F033741531C037149DF047CEE2D5F4FD49C835BE201A7B88D5B5A2341398) Logical Read Bytes: cumulative operation count and total number of bytes for logical reads.
- ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/acVt_KNqSPabZRDTWPpBmQ/en-us_image_0000002792862876.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A35838213F6682C8A4A9568572FDF7342083BA1833FD48B0F0A3F249191D949B) Physical Write/Read Bytes: cumulative operation count and total number of bytes for physical read-write operations.

The main lane consists of three sub-lanes: Logical Writes, Logical Reads, and Physical Writes/Reads. Logical Writes displays detailed data of device-level logical writes, Logical Reads displays detailed data of device-level logical reads, and Physical Writes/Reads displays detailed data of device-level physical read-write operations.

Drag to select the main lane File System I/O or a sub-lane. The **Statistics** pane displays I/O statistics grouped by process for the selected time period, including the process information, I/O type, cumulative operation count, total number of bytes, minimum latency, maximum latency, average latency, and latency variance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/scQBVFvwSiq-Ewo5Q7q5wQ/en-us_image_0000002821742779.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4FFE6E56D47FE1901659DB0BFEA0452F89D33616296C9194DDF895BB7E5850A)

Click any row in the **Statistics** pane of the main lane or a sub-lane. The **More** pane on the right displays detailed data, including the I/O start time, thread information, single-operation latency, and number of bytes involved in a single operation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/MAlpLwPXT52uToc1jPCKmQ/en-us_image_0000002793022850.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C782B754635E9099DB9FF024CDF73BF2BD94A6E044E7D63A2DD848CB3C4CC92)

Click a bar in a sub-lane to display the aggregated I/O data of the entire device within the corresponding time period.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/Y8Jq4WhvSrye3a5_WQN8PA/en-us_image_0000002821742777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB6CCCD8FADAC67C9C14046D2A2397F038C44FD4B9585FE57460B06E2F34FA36)
