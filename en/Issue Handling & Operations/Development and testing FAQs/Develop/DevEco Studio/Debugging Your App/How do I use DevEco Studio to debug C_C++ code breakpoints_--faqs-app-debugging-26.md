---
title: "How do I use DevEco Studio to debug C/C++ code breakpoints?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-26
fileName: faqs-app-debugging-26
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:32"
---
# How do I use DevEco Studio to debug C/C++ code breakpoints?

**Symptom**

After a breakpoint is added to the C/C++ code in DevEco Studio, it does not work during debugging.

**Possible Causes**

The debug type is not set to **Dual (ArkTS/JS + Native)**.

**Solution**

Choose **Run/Debug Configurations** > **Debugger**, and set **Debug type** to **Dual (ArkTS/JS + Native)**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/Lvmtis6YQoWnJcX01a4_ig/en-us_image_0000002229604041.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=79604C0F50C31B37A243B336BEDB31CAECA68ED6779C08EC3531F086FF3B12E5)
