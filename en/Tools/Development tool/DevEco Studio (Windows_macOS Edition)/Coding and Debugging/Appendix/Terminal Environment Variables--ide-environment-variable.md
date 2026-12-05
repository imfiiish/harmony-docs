---
title: "Terminal Environment Variables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-environment-variable
fileName: ide-environment-variable
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Appendix"
updated: "2026-12-03 06:50:47"
---
# Terminal Environment Variables

During the execution of commands such as **hvigor** and **ohpm** within the terminal in DevEco Studio, the built-in environment variables are used by default, eliminating the need for additional configuration.

Configure the built-in environment variables in DevEco Studio as follows:

Choose **File** > **Settings** (**DevEco Studio** > **Preferences**/**Settings** on macOS) > **Tools** > **Terminal** and select the following options to enable the built-in environment variables. The configuration takes effect after DevEco Studio restarts.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/kHwhLAg3QoiV99kMNejdsg/en-us_image_0000002792863284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130405Z&HW-CC-Expire=31536000000&HW-CC-Sign=E44B6D1953235862E41DF5FD3DBFB7C568CE58C057FD3BBFB11DE180BDC1E41B)

In addition to the built-in environment variables, you can configure the **PATH** environment variable in the local system. If both are configured, the following priority rule applies:

- DevEco Studio 6.0.2 Release (6.0.2.650) and later versions: The built-in environment variables take effect.
- Versions earlier than DevEco Studio 6.0.2 Release (6.0.2.650):
  - Windows: The built-in environment variables take effect.
  - macOS: The local system environment variables take effect.
