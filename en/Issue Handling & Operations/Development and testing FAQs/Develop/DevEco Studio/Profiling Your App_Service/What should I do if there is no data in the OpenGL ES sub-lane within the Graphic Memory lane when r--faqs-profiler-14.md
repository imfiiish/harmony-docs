---
title: "What should I do if there is no data in the OpenGL ES sub-lane within the Graphic Memory lane when recording the Allocation template on a PC device?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-14
fileName: faqs-profiler-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:29"
---
# What should I do if there is no data in the OpenGL ES sub-lane within the Graphic Memory lane when recording the Allocation template on a PC device?

**Symptom**

When using a PC device, the OpenGL ES sub-lane in the Graphic Memory lane shows no data when recording the Allocation template in FP back-stack mode.

**Possible Causes**

The GPU underlying library does not support the FP back-stack mode.

**Solution**

Before starting recording, click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/nbVEG7E-T7SE_Etw3hKZOw/en-us_image_0000002538356035.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=46E09D15462CA1DD3666BB41E06756DA565FE8B56B4D5428B99153341B8539CC) button in the tool's control bar and set the memory allocation stack backtrace mode to DWARF. When collecting data in DWARF backtrace mode, the performance overhead is relatively high. Therefore, it is recommended not to record the Native Allocation lane at the same time when recording the Graphic Memory lane.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/ZzS5sSlKS3K8fgc--R6ziQ/en-us_image_0000002506636162.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=9276287701EBB542C956298EFEA99A62CDA4DB42A5BBA6A040D15228946427C6)
