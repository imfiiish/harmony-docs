---
title: "What should I do if the Profiler window fails to load?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-6
fileName: faqs-profiler-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:24"
---
# What should I do if the Profiler window fails to load?

**Symptom**

The Profiler window displays the "There is already a Profiler running." message.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/Fo_2VEltRw2l3xz62IYVBg/en-us_image_0000002273437384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBE35A6864C8D7412A420604170CB21A61CB749BF468ABA26038463F9977DCC2)

**Possible Causes**

Profiler operates in singleton mode. Only one Profiler instance can run across multiple DevEco Studio sessions.

**Solution**

- Close the current DevEco Studio session and use Profiler in the DevEco Studio session where the Profiler window loads correctly.
- Close all other DevEco Studio sessions. Click the "There is already a Profiler running." message in the active DevEco Studio session, and wait for the Profiler window to refresh.
