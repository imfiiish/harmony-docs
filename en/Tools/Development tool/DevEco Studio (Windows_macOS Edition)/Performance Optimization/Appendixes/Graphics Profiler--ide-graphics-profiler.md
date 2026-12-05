---
title: "Graphics Profiler"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-graphics-profiler
fileName: ide-graphics-profiler
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Appendixes"
updated: "2026-12-03 06:50:45"
---
# Graphics Profiler

Graphics Profiler is a debugging and analysis solution dedicated to GPU analysis and optimization. It helps boost the performance of OpenGL ES or Vulkan games and diagnose rendering and compute issues. Since DevEco Studio 6.0.0 Beta1, the entry for Graphics Profiler is provided. This tool is used to debug HarmonyOS phone devices and requires a debug certificate.

#### Constraints

This feature is available only in the Chinese mainland.

#### Procedure

1. Push the app developed using OpenGL ES or Vulkan APIs to the device and confirm successful installation.
2. On the top menu bar of DevEco Studio, choose **View** > **Tool Windows** > **Graphics Profiler**.
3. On the **Graphics Profiler** page, configure the **Ref All Resources** and **Verify Buffer Access** parameters. After the configuration is complete, click **Launch APP**.
  - Ref All Resources: disabled by default. When it is enabled, all active resources are captured and saved in the trace, regardless of whether they are used by the captured frame.
  - Verify Buffer Access: disabled by default. Selecting this option enables buffer access verification.
  This configuration is optional. You can directly click **Launch APP** without configuring it.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/ZZJx16agT7mF6bga1U0fZw/en-us_image_0000002821823837.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1DBA55B16848AE2373E575F403B80B1BFABF60334F162595E7BECDDDFB7F4BC)
4. Launch the app on the frame capture interface. After the connection is established successfully, the **Capture** button is available. Set the number of frames to be captured, click **Capture**, and wait until the frame capture is complete.
  - Scope: non-editable, fixed to Frame.
  - Count: number of frames to be captured. The value ranges from 1 to 10.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/UZojoKjrR0eU_AzTkydJgw/en-us_image_0000002792863928.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=10B61C5052A3DC2260620E206B29242EB95E8E3A185EA9406735A40F5C4F6231)
5. After the frame capture is complete, select a captured frame from the display panel below and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/GA2iWJGVRTy850dtzm-8nA/en-us_image_0000002792863926.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BF78726EF93B99400504C75FCE270FA7BA329D419ACC562B946A638A737644A) to automatically open Graphics Profiler for parsing the frame information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/1zcWhB6JQTK8JdcCDMhIBg/en-us_image_0000002821743831.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A95AE8520D01BFB736DB454B94291E22B72C8E053DB00D4DB88803523D55E29D)
  - The naming format of captured frame files is [App bundle name] _ [Frame capture time] _frame [Frame number].rdc.
  - Graphics Profiler can parse only one .rdc file at a time.
6. For first-time use, download the Graphics Profiler executable as prompted, choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Tools** > **Graphics Profiler**, and configure the tool path. The default path is **Tool installation path*/frame_profiler/FrameProfiler.exe** (or **Tool installation path*/Contents/MacOS/FrameProfiler** on macOS).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/ADF7caklQZyL6-6XeS3s0g/en-us_image_0000002821743829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAA9D83F9778BB2EDD7185920DDE2CE7738DD8D1700654F5642D7ED45BCE6DF6)
