---
title: "Session Area"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-session
fileName: ide-profiler-session
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Introduction to DevEco Profiler"
updated: "2026-12-03 06:50:51"
---
# Session Area

Located on the left of DevEco Profiler, the session area can be divided into three parts.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/hADhhADnShiejYLuFhlRXQ/en-us_image_0000002821823619.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=22E8995395CDD29E19579516103388879A24B6D8972F32686C9FE02F6696DFA5)

① Target selection area, where you can select a device, an app, and a process as the analysis target.

② Session list area.

- This area records all created profiling sessions, which can be reordered via drag-and-drop. Realtime Monitor tasks are displayed by default. Each session consists of the session name (Launch in the figure), current status (Recorded in the figure), and recording duration (7s 605ms in the figure). Click a session entry in the list to display its detailed data in the right-side data panel.
- Recording/Deleting a session: Hover over ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/1s5F9RnhRhihP-qXqv9a2Q/en-us_image_0000002793023686.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=689C1244E7275918670857879B338C457D025101628BCB9093507D429D684471) to check basic information of the profiling target in a tooltip. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/45tB2xqMQwWHon2zDbaVnQ/en-us_image_0000002821823625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=60A25951E9F28B681A629B8C6988984D14B9B2D7A3A3F7743B1EE7951D8D9CD4) or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/RtSfIHD7Qhm3Gk-FhMxx0g/en-us_image_0000002793023676.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=98E0903BEDCEDA77E7A2EE793FC2F8960DBDA30574307442BA8B1B1B69F168ED) on the right to start or stop recording when manipulating the target app to reproduce performance degradation scenarios. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/xmPvrYaoRvqFede4dfd5rA/en-us_image_0000002793023684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7D9D48E791E514CFBD0F24EE30D677A343EAB4012B68C480A9869452F81D84D) appears upon recording completion, indicating ongoing data parsing. Wait for parsing to finish. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/pN5ZohNfTT2x58ZQ8hT3Tw/en-us_image_0000002793023692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DB9537A15D4AAA623D1F1F5202D24D2EF53C6418908DC7F56354346F0E91975) to delete the session.

- Only sessions that are successfully imported or have data successfully captured can be put in the session list. Sessions that fail to start or fail to have data captured are automatically deleted from the list after you change the device or app for analysis.

- Exporting data: After data parsing is complete, the session enters the data display state and data is displayed in the data area on the right. You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/hlXT6u5RTv2r9nU1Oavx1Q/en-us_image_0000002792863718.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=912CD71389E3012DFEF64F99A6F2A3F16B30CB1B64C80D1A66C0D8168B80804D) on the session panel to export the data to the local host. Data export facilitates data sharing and prevents the loss of collected performance data.
- Viewing sessions: The session list contains active and historical sessions. Active sessions are displayed directly on screen, while historical sessions become visible only after you click View Successful Sessions. The total number of the two types of sessions cannot exceed 15. After you select a new profiling target, all existing active sessions are moved to the historical session list. Historical sessions support session deletion and data export.

③ Scenario-based template selection area.

- Creating a session: DevEco Profiler provides scenario-based analysis templates such as Frame, Launch, Snapshot, Allocation, ArkUI, ComMemory, Energy, ArkWeb, Network, Concurrency, Time, CPU, and FileSystem. These templates provide targeted data analysis solutions for various performance issues. Select a template icon and click Create Session below to create a session.
- Importing data: Click Open File to select data to be imported. Currently, .insight, .htrace, .ftrace, .heapsnapshot, .rawheap, .sys, .perfdata, .data, .nas (files containing native allocation data), .txt (files containing native allocation data), .acm, and .zip files can be imported. The .zip file can contain .htrace, .rawheap, and .binpb files, or only .htrace files. Importing .zip files is supported since version 26.0.1.

- Configuring the Profiler cache path: Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/wkpDRMowR4W8HwcaMww3Bg/en-us_image_0000002792863726.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B37328A08ADEB4BF9723C107A3623C27B7B9E6C73F386FF3ED0CE8D4BE9E9B0F) in the upper-left corner to set the path for storing Profiler cache files.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/tV-uMnfiQWOSLZZ1gnO57g/en-us_image_0000002821743621.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EB9E967BAE507A36DAF7863D0A6CC90F87A36B2A37A6506B5B30D5E81B61FEA)
