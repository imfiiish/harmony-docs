---
title: "How do I set automatic wrapping for log messages in DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-development-environment-15
fileName: faqs-development-environment-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Environment Setup"
updated: "2026-05-15 01:46:28"
---
# How do I set automatic wrapping for log messages in DevEco Studio?

Simply enable the Soft-Wrap feature.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/464hEEwOR0qaFxOFMWy9zw/en-us_image_0000002194158840.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=19F986AEB3B714C11DBEC888CD41475538E229B92D5C830B8BA3B4AE62F1CC65)

The maximum length of a single log entry is 4096 characters. It is recommended that the length of printed log entries be checked in the application log framework. If an entry exceeds a certain length, print it in segments to avoid log loss.
