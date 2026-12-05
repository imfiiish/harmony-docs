---
title: "How do I resolve the 'Duplicate 'routerMap' object names detected.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-161
fileName: faqs-compiling-and-building-161
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "Duplicate 'routerMap' object names detected." error?

**Symptom**

The "Duplicate 'routerMap' object names detected." error is reported during compilation.

**Possible Causes**

The **router_map.json** file of the current module contains **routerMap** configurations with duplicate names, either within the current module or between the current module and its dependent modules.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/Q0bp-_WBRO-cHOLX4bFzGQ/en-us_image_0000002229603813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC0F1009EBA6C3938E7F6CF2E3BA57C6F24505FC219C4F4A2F60D0B002935FB7)

**Solution**

Make sure all **routerMap** configurations in the **router_map.json** file have unique names.
