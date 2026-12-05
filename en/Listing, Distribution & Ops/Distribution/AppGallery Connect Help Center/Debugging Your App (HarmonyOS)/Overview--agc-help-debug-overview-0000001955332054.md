---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-debug-overview-0000001955332054
fileName: agc-help-debug-overview-0000001955332054
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Debugging Your App (HarmonyOS)"
updated: "2024-11-14 07:56:33"
---
# Overview

After developing a HarmonyOS app or atomic service, you are advised to debug it locally to view and verify its running effect.

Apps and atomic services can be debugged using real devices, simulators, and previewers. The following figure shows the debugging process.

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20241114152604.90548721735693513844432704767968:50001231000000:2800:0894EC9A7E6C843A718FB77C5997F3BD82FDEC09B55F37595A97004BD941A596.jpg?needInitFileName=true?needInitFileName=true)

1. Configure the signing information: If a simulator or previewer is used for debugging, no signing is required. If a real device is used for debugging, the HAP needs to be signed. Huawei provides two signing modes. Select one based on your needs.
  - Automatic signing: If only one debugging device is required, you are advised to use automatic signing provided by DevEco Studio.
  - Manual signing: If you use multiple debugging devices or perform debugging when the network is disconnected, you need to request a debug certificate, register the debugging devices, and request a debug profile in AppGallery Connect, and then perform manual signing.
2. Set the debug type: The default debug type is Detect Automatically.
3. Set the HAP installation mode: Uninstall the app or atomic service and then reinstall it, or install the app or atomic service in overwrite mode.
4. Start debugging: Start debugging in debug or attach mode.
