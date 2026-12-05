---
title: "Speeding Up Native Debugging Startup"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-lldb-client-alive
fileName: ide-lldb-client-alive
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:50"
---
# Speeding Up Native Debugging Startup

Large projects usually take a long time to start native debugging. To boost development and debugging efficiency, the native debugging startup acceleration feature is introduced since version 26.0.0. After this feature is enabled, the debugging server stays alive after the first debugging session, which significantly reduces the connection time for subsequent startups.

#### Constraints

- This feature is configured at the project level and must be enabled separately for each project.
- If multiple native debugging sessions are created simultaneously within one project, this acceleration feature only applies to the first session.

#### Procedure

Choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Build, Execution, Deployment** > **Debugger** > **C++ Debugger**, then select **Keep LLDB client alive** to enable native debugging startup acceleration.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/Kh3v4xXwR5Ojld4utn3pcA/en-us_image_0000002793215788.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=503E9FB3687B8EA337D395565E271C041575BE6886C600846736415A6C6C1826)

Alternatively, navigate to this setting via hyperlinks in the debugging console.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/KUfp5OCNT7qepMCIxUHWYQ/en-us_image_0000002793023190.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=234C1FE34C82EE32D74AE62A9083B293542C1D3037128E4789725EB7C3D84843)

After this feature is enabled and debugging is started, a debugging server icon appears at the bottom of DevEco Studio. Do not stop the server during debugging.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/0J6fooBNTmG9wRYXkdTM3A/en-us_image_0000002793023192.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E8252CE8817944388FB3FAD4F6EA4C9CB484C17692C4D2D6DDB8217E02BD950)

Enabling this feature consumes memory and disk space. You can manually release resources when debugging is not in progress:

- Releasing memory: Click the debugging server icon at the bottom of DevEco Studio to stop the debugging server and release memory.
- Releasing disk space: Choose File > Invalidate Caches, select Clear LLDB caches, and click Invalidate and Restart to restart DevEco Studio and clear cached data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/ZtExWqtWTD-cLVH0idRPnA/en-us_image_0000002793023194.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E3D3F2668259408EAC25098CFFB542754B8B72373C6A50232E1AE7E9B3E622B)
