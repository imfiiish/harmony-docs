---
title: "Previewing Your App/Atomic Service on Multiple Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-multi-profile
fileName: ide-previewer-multi-profile
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Previewing the UI"
updated: "2026-12-03 06:51:09"
---
# Previewing Your App/Atomic Service on Multiple Devices

If your app/atomic service is designed to run on multiple types of devices, you can see how it behaves on different devices while you are building it. This helps you make sure that your app/atomic service will run properly on devices with varying screen resolutions, shapes, and sizes.

A maximum of four devices is allowed at a time for multi-device preview.

With the Previewer, you can put apps/atomic services written in ArkTS or JS side-by-side, and compare how they run on different devices. However, this multi-device preview feature does not work when the devices used support different programming languages.

Below, an app/atomic service written in ArkTS is used to show how the multi-device previewer works. The procedure is the same for apps/atomic services written in JS.

1. In the project directory, open any .ets file (.hml/.css/.js file for apps/atomic services developed in JS).
2. To open the Previewer, do either of the following:
  - On the menu bar, choose View > Tool Windows > Previewer.
  - On the toolbar in the upper right corner of the editing window, click Previewer.
3. In the **Previewer** window, enable **Multi-profile preview** in **Profile Manager** and view how your app/atomic service runs on multiple devices.
  Multi-profile preview does not support animations. To preview animations, disable this feature and view animations on a single device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/F84iHXjJRT65xuGcUDcdJA/en-us_image_0000002793023114.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=860C01602A17547F8CFD48EA293B50ABA9CA7FBBA4CF2E3855B62534A0B7B626)
  Below you can see how the multi-device preview works.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/6qp-0F3QREG5yFdtnHwrew/en-us_image_0000002793023116.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=972D10BF46442FEAE03AB2A7F6066F26CBB535F1A3CC87397376C7AFD423BE37)
