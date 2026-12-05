---
title: "What should I do if DevEco Studio cannot run properly due to high memory usage?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-3
fileName: faqs-profiler-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:20"
---
# What should I do if DevEco Studio cannot run properly due to high memory usage?

**Symptom 1**

During Profiler data analysis, DevEco Studio freezes or stops responding, and "Low Memory" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/DrCrS5WJQBiz7uoH-eshIw/en-us_image_0000002229758565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B0958082C22B0BAD2062596364E92F1E9D5C5FF57D0F4574D7579D47857CC72)

**Symptom 2**

During Profiler data analysis, Profiler cannot be used, and "The IDE is running low on memory" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/gWJkpECKT3yhztlPAqmfeA/en-us_image_0000002418335854.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECF7B625B7AFA3094A8077AD8BB67F4A2147FCDCA81BE81DFFB5B007BADDB1B5)

**Solution**

Modify the maximum memory that can be used by the VM in the DevEco Studio configuration file.

1. On the DevEco Studio toolbar, choose **Help** > **Edit Custom VM Options** to open the configuration file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/mJUF_N6PQ-6k0bny3BEClw/en-us_image_0000002229604085.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E066EF610CCBF84ACA175EA8F0EB359B1ED6FD0E93D2F7FAD2A3F9CF5BC0C14)
2. Adjust the value after the **-Xmx** parameter according to your actual needs. If the **-Xmx** parameter is not present in the configuration file, add it manually. For example: **-Xmx2048m**. **2048m** represents the amount of memory the virtual machine can use. You can increase this value as needed.
