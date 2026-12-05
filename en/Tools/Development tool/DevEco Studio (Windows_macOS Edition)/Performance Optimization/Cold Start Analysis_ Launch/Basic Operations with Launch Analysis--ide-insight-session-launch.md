---
title: "Basic Operations with Launch Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-launch
fileName: ide-insight-session-launch
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Cold Start Analysis: Launch"
updated: "2026-12-03 06:50:39"
---
# Basic Operations with Launch Analysis

#### Function Description

Startup speed is an important indicator during app/atomic service development. To identify bottlenecks in app startup time and speed up cold start, you can use the launch analysis provided by DevEco Profiler to capture and analyze key data during the startup and identify the cause of slow startup.

The Launch analysis template supports the following lanes: Launch, Frame, ArkTS Callstack, Callstack, Network Traffic, Network Request, CPU Core, and Process. This section describes the Launch lane. For details about other lanes, see the corresponding template.

- For details about the Frame lane, see Frame Analysis.
- For details about the ArkTS Callstack and Callstack lanes, see Basic Time Analysis: Time.
- For details about the Network Traffic and Network Request lanes, see Network Diagnosis: Network.
- For details about the CPU Core and Process lanes, see CPU Activity Analysis.

- Before analysis, create a Launch analysis task and capture related data. For details, see In-depth Capture for Problem Locating. Alternatively, click Open File in the session area and import historical data.
- Launch analysis cannot be performed for release apps that cannot be started by commands.
- Recording for the launch analysis can be performed when the device screen is locked.
- The app preloading and app quick start mechanisms are not supported.
  - These mechanisms enable the system to pre-create the app process and initialize basic resources in advance, bypassing the full cold start process. As a result, the Launch lane cannot capture end-to-end startup milestones from process creation to first-frame rendering, nor can it output complete startup lifecycle analysis data.
  - To ensure that the recorded app undergoes a cold start, restart the system or clear the system cache after reinstalling the app.

#### Launch Modes

Before recording, the app launch mode can be either ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/2wPOf9aiQaKXnAzhJpiNtQ/en-us_image_0000002792862870.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB37BE59589079E0B9D9B598B5DD41FBF2FB3BFB14972CD4100C01FB72A392B2) automatic or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/i7Mh_msKQPa19IbEsOWVNw/en-us_image_0000002793022840.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=02A04DFE8A081A4CDFEB0FA8FE275E75D7CF2229EC283CB0A65173EA8C43174F) manual. You can toggle between these modes by simply clicking the corresponding icon.

- In automatic launch mode, when you use the Launch template and start recording, the selected app will be restarted automatically.
- In manual launch mode, starting the recording will only terminate the selected app. You will then need to manually start the app when prompted.

#### Checking the Duration of Each Startup Phase

1. Select one or more stages in the Launch lane chart. The **Details** area below displays the duration statistics for the selected stages.
  Expand the collapsible statistics table for each stage to view the detailed duration of individual tasks. Click the redirection button to navigate directly to the relevant thread trace task.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/5hZGUhJFQBmewSOQhKbqnw/en-us_image_0000002793022830.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=63F2578307C6236F778B46E32063BF62DCE5E1C8ACE50E26947592B958E09202)
2. In DevEco Studio 6.0.0 Beta1, the **Load ETS Files** area is available to display the loading status of .ets files during cold startup. The fields are described as follows:
  - Category: whether the .ets file is used during app launch.
  - Weight: total time taken by the .ets file to load its child node files (excluding itself).
  - Self: time taken to load the .ets file.
  - Import Count: number of times that the .ets file is imported by other files.
  - File Name: name of the .ets file.
  - Path: path to the build product of the .ets file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/uju_N7nJQJewTdQUM5LH2w/en-us_image_0000002792862866.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9897475239B696FF2106998038C2760724B853B79AABA4A6946A292C26B83EE5)
3. Click the **TOP Redundant** tab to view the information about the top 100 redundant ETS files loaded during the cold start. If a file name in the **File Name** column is displayed in blue, double-clicking it quickly navigates to the corresponding source file in the project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/1rqRi_lTR8uarV3B6_rSsA/en-us_image_0000002793022832.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=F898641348C1D3E784CC6BAF009F4075F391A8C3DD10416130760B1482755614)

For apps that have been released on AppGallery, you cannot view the .ets file loading information during cold start on the **Load ETS Files** or **TOP Redundant** tab.

#### Checking the Time Used to Load a Static Resource Library

1. Expand the Launch lane. The Static Initialization sub-lane displays the duration required for loading each static resource library during the startup.
2. Click a colored block for a static resource library, or drag to select multiple colored blocks for static resource libraries. The **Details** area below shows duration statistics for the selected objects.
  For a task that fails to complete loading within the expected time, you can click the redirection button to switch to the thread trace task for in-depth analysis.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/030DiXX9Qa-HnvAFDt8fmA/en-us_image_0000002793022836.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=72271D6B8CDCC25A2C9E36D382F6A4393FBAA14954CA2B58F0615DF80E842DBB)

#### Checking the Main Thread Running Status on a CPU Core

1. Expand the Launch lane. The Running CPU Cores sub-lane displays the CPU core on which the main thread runs during the startup.
2. Click a colored block for a single process, or drag to select multiple process blocks. The **Details** area below shows runtime statistics for the selected objects. Click the redirection button in the **CPU** column to navigate to the CPU Core lane for detailed scheduling information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/aR95KhUEQ0iRGJAa5a-YQQ/en-us_image_0000002792862874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=12C560EB742F05BF6A14DC4644B7269B3D83C89B6032EEB55650F7FB1A9DDEF7)

#### Checking the Thread Trace Data During the Startup

1. Expand the Launch lane. In addition to the Static Initialization and Running CPU Cores sub-lanes, the status and trace data of key threads during the startup are also displayed.
2. Click a slice block, or drag to select multiple slice blocks, to view details of the selected objects.
  - Details: displays the selected objects in a tree, including the task name, start time, and duration.
  - Thread States: displays thread state statistics.
  - Thread Usage: displays the thread usage.
  - Slice List: displays slice statistics of the selected objects.
  - Load Statistics: displays medium-load and heavy-load information of the selected objects.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/G3cKzPO8R6yVQ8A6aRyVYQ/en-us_image_0000002821822777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C87C93F7E06C0AB665B7CD36C20EE4C3CBF1A442BBD94323AB74244C0A58A880)
