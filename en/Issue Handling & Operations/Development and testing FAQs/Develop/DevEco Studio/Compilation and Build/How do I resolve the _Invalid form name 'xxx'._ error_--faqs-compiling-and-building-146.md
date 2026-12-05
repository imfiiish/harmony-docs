---
title: "How do I resolve the 'Invalid form name 'xxx'.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-146
fileName: faqs-compiling-and-building-146
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "Invalid form name 'xxx'." error?

**Symptom**

The widget name is invalid.

**Possible Causes**

When the intent framework is configured in the **insight_intent.json** file, **formName** must be one of the **forms** section configured in the **form_config.json** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/P_P6z4Y2QimE6jJui1vdFQ/en-us_image_0000002194158436.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EB7B66C914D4C75E4DE85BDFD863ED38B8827420CA4117E2B0296FF1ADD3487)

**Solution**

Make sure the value of **formName** in the **insight_intent.json** file is listed under the **forms** section in the **form_config.json** file.
