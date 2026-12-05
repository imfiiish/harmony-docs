---
title: "What should I do if DevEco Studio crashes when multiple large HAP/HSP modules are compiled concurrently?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-193
fileName: faqs-compiling-and-building-193
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:46"
---
# What should I do if DevEco Studio crashes when multiple large HAP/HSP modules are compiled concurrently?

**Symptom**

When an application contains multiple HAP/HSP modules and the code volume of each module is at the level of 1 million lines, DevEco Studio crashes unexpectedly after directly clicking the build option (click **Build** > **Build Hap(s)/APP(s)**) in the tool.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/RjhJgOG_Txi_fKYFq4J-mw/en-us_image_0000002515675178.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=760C77C12C39756DFBDDDA69838064A9B0CBBEC8EC1E0D048067F21D8B720CE3)

**Possible Causes**

When the code volume of a single module exceeds 1 million lines, compiling that single module consumes more than 5 GB of memory. Parallel compilation of 4 or more modules will result in memory usage reaching 20 GB, leading to insufficient system memory.

**Solution**

Change parallel compilation to serial compilation for execution. In DevEco Studio, select each module one by one and then click to compile it (select the module on the left side, click **Build**, and then click the first button: **Make Module 'xxx'**).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/0zaITcKEQAaep5eVJHGNog/en-us_image_0000002515835104.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C042B040E403299AA6D3424B6F7657527C6023103F5AD44CFDD40E3991D7CCF)
