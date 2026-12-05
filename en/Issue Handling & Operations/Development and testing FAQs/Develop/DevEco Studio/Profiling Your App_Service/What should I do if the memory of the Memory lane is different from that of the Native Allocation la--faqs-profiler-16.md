---
title: "What should I do if the memory of the Memory lane is different from that of the Native Allocation lane when recording the Allocation template?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-16
fileName: faqs-profiler-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:31"
---
# What should I do if the memory of the Memory lane is different from that of the Native Allocation lane when recording the Allocation template?

**Symptom**

The memory of the Memory lane is different from that of the Native Allocation lane when recording the Allocation template.

**Possible Causes**

The Memory lane displays the actual physical memory usage (Proportional Set Size, PSS) of the selected application, while the Native Allocation lane shows the virtual memory dynamically requested by the application from the operating system during runtime, which does not represent the actual physical memory usage.

**Solution**

Before starting recording, click on the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ezZgjhRRT1mUJHpdaQriuA/en-us_image_0000002513253146.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4E7741450EA65529BB7E9F442983FC95287EE0415ABC82CBCB18DB517A32DE0) button on the toolbar to set Native Allocation Filter Size to **0** or the minimum value, so that more or even all virtual memory allocation events can be collected. In this way, the data changes in the Native Allocation lane are similar to those in the Memory lane.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/ekyc6Hm8RNSWgkrQrMQMQA/en-us_image_0000002544733119.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAF075BCB816F6766A6C67219E072E11629B7DB116400AE9FE51181C8AA0C5F0)
