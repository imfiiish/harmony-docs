---
title: "Debugging Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-device
fileName: ide-debug-device
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:50:31"
---
# Debugging Overview

DevEco Studio provides a variety of debug features. You can debug your app/atomic service written in a single programming language like JS, ArkTS, or C/C++, or multiple languages, and debug third-party library source code.

You can debug your app/atomic service on a real device or the Emulator or Previewer provided by DevEco Studio. The following figure shows the process of debugging an app/atomic service on a real device. For details about debugging on the Emulator or Previewer, see [Running Your App on the Emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-emulator) and [Debugging Your App Using the Previewer](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-debug).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/3UK03a6eRmah-B_HRNlFWQ/en-us_image_0000002792863092.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=61A40E77993F015BCB55366CA955901FAEFD09348B02E7C445CF8C57C2B9286A)

1. Set signing configuration: If you are debugging on a real device, you must first sign the HAP.
2. Set the debug type: The default type is Detect Automatically.
3. Set the HAP installation mode: You can uninstall the app/atomic service and then reinstall it, or install the app/atomic service in overwrite mode.
4. Start debugging: You can start your app/atomic service and debug it or debug an app/atomic service that is already running.
