---
title: "Network Diagnosis: Network"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-network
fileName: ide-profiler-network
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization"
updated: "2026-12-03 06:50:24"
---
# Network Diagnosis: Network

#### Function Description

DevEco Profiler provides the Network template to help you inspect the HTTP stack-related network and network traffic information at app runtime, facilitating troubleshooting and optimization for network issues. The request duration is divided into the following five phases: DNS resolution, TCP connection, TLS connection, request waiting, and response receiving. The duration in each phase is displayed, allowing for targeted optimization of latency issues. In addition, the **Details** pane displays the information carried in each request, including data from the request side and response side, as well as their respective header, body, and cookie information, facilitating network issue location.

The Network template supports the following lanes: Network Traffic, Network Request, User Trace, ArkTS Callstack, and Callstack. This section describes the Network Traffic and Network Request lanes. For details about other lanes, see the corresponding template.

- For details about the User Trace, ArkTS Callstack, and Callstack lanes, see Basic Time Analysis: Time.

- Before analysis, create a Network analysis task and capture related data. For details, see In-depth Capture for Problem Locating. Alternatively, click Open File in the session area and import historical data.
- The network analysis task only supports the recording and optimization for request-type interfaces in Network Kit.
- Due to privacy and security policies, network analysis is not available for apps that have been released on AppGallery.

#### Viewing Network Traffic Consumption

Click the Network Traffic lane to display the network traffic consumption during the capture. In the data area below the lane, click the **Summary** and **Details** tabs to inspect the respective statistics.

- On the Summary tab, check the aggregated traffic statistics for each network interface, including the average downlink traffic, total downlink traffic, number of downlink data packets, network interface, average uplink traffic, total uplink traffic, and number of uplink data packets.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/G3m9-JaTSHqDg36QyoHx_Q/en-us_image_0000002792862662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E79C1F4154EC2DC84B6DA07EC6EF04CD99B3578EB0AD86F6D226EC20EE0FE78)
- Switch to the Details tab to view periodically reported network data records sorted by timestamp. Each record includes the reporting timestamp, duration, downlink traffic, number of downlink traffic packets, network interface, uplink traffic, and number of uplink traffic packets. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/sY3vGa9RSEGUngH4AODZYg/en-us_image_0000002793022626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=07F47CCE9633233361EE9F05100E9E111E72CBCE46B99B0E36009F187DDD3B51)

#### Viewing Network Request Durations by Phase

Click the Network Request lane. Inspect changes in network request count that occur during the capture in the data area below the lane.

- The Summary panel displays network request duration statistics by domain. The information includes the domain name, thread name, count, average duration, maximum duration, average duration for DNS resolution/TCP connection/TLS connection/waiting for response/receiving data, and maximum duration for DNS resolution/TCP connection/TLS connection/waiting for response/receiving data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/TfsBNaXlQ3alpOGzKWWrng/en-us_image_0000002821822565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE762CA0AE11746D3DC0EA32441B92514FBA43225319A5CDCE00F7B016F850B6)
- Select a domain. The Details panel displays the durations of all network requests for that domain, including the request ID, thread name, request URL, redirect URL, IP address, total duration, DNS resolution duration, TCP connection duration, TLS connection duration, response waiting duration, response receiving duration, request type, status code, and version used.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/_veEqikPSPKaT1_s-grvkg/en-us_image_0000002821822563.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7489F5AEFAB0BB4DA25FE6B2F1EA43E0488E4A23C466A7B53EAED023BC14B79D)
  Select an entry in **Details**. The lane area highlights its duration block with a dashed box. The **More** area on the right displays **Request Headers**, **Response Headers**, and **Response Body** of the request.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/9LZPQ9wORZi4qemjv3bbbw/en-us_image_0000002821822567.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6BF0371939EF0B0CCC4BA318EA648D62CBEE2B0E3B28D6D50EFF0569FE659C7)
  Locate network requests that may cause network stuttering, and select its duration block to view the duration of each phase of the request.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/q0icehL3Tw68kj39uV1vNQ/en-us_image_0000002793022634.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8F365F62489B694C390B9E4654C7B1F05BF9EB5864A77F8627A88CBC43D2CC2)

#### Analyzing Network-related Issues During Startup

You can use network analysis tasks in DevEco Profiler to identify and resolve network-related issues that occur during app startup.

The way DevEco Profiler handles an analysis task depends on whether the app is already running:

- If you select an app that is not started yet, DevEco Profiler automatically starts the app to capture data when the task starts. After the capture is complete, the task enters the parsing phase.
- If the app is running, DevEco Profiler stops it first when the analysis task starts, and then starts it again to capture data. Once data capture is complete, the task enters the parsing phase.

To start an analysis task, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/dQyKg6zQR1WYujBODKXmYQ/en-us_image_0000002821822573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EE2A7CA3FB5F283A83DF7D5648FC44832006A2A94C568D917ACBE628F98A64F) next to the desired task in the task list.

After the analysis is complete, the data types displayed and processing methods used are consistent, regardless of the app's initial state (running or not).
