---
title: "FAQs About Performance Optimization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-faq
fileName: ide-profiler-faq
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Appendixes"
updated: "2026-12-03 06:50:59"
---
# FAQs About Performance Optimization

#### Reduced or Missing Leak Data Captured in the Native Leaks Lane

**Symptom**

After recording the ArkTS Snapshot lane with the Allocation template in the current session, if you record the Native Leaks lane in a subsequent session without restarting the app, the captured leak data may be incomplete or lost.

**Solution**

After recording the ArkTS Snapshot lane, restart the app before recording the Native Leaks lane.

#### Only Memory Lane Data Captured and PID Unchanged After Restart During Allocation Template Capture

**Symptom**

When capturing data with the Allocation template, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/O9Qv45FCSRuojCMS6IV3Ag/en-us_image_0000002824684387.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F2DA9C42F70C9FF1E8DF0000D6C6BF0C8DA3A4EC1C7089D6820BB90649792C7) to enable the launch mode, then click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/RFO-SahQTFO374FMWUMhsg/en-us_image_0000002796204356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=E365AE8078F0E5A5C1D3AA5F4F065416DFD86A5F2EE367DA32805BEA13E58AF7) in the upper-left corner of the task window or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/eejrZY7pR2CuTDL7F5CQcw/en-us_image_0000002796044412.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=39D309CB7E0F2FED5A50B777CF4F318A23C1AE158A9D83D462507379365A1AD3) in the task list on the left to start capturing. Only Memory lane data is captured; data from other lanes is not. In addition, the app's PID remains unchanged after the app is restarted.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/2oVcJyjFRMiW2r6osZsIdA/en-us_image_0000002824564397.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=256AB6FD4CF84C5D4BE65B8E65FD6BEC30CF484A107A5C4E66306E5F1F0DFFAF)

**Possible Causes**

When capturing starts, the app should first exit the [quick launch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-hypersnapmanager) mode and then launch in the normal way, so that data can be captured properly. In the current scenario, however, the app fails to exit the quick launch mode when capturing starts, which causes data capture to fail.

**Solution**

Restart the phone, or uninstall and reinstall the app.

After doing so, DevEco Profiler can recognize the current data capture scenario, and the app will exit the quick launch mode when capturing starts (indicated by the PID changing each time the app starts). Data can then be captured properly.
