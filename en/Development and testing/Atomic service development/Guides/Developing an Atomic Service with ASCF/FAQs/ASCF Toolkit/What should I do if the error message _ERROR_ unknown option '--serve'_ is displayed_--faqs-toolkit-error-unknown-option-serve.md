---
title: "What should I do if the error message 'ERROR: unknown option '--serve'' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-toolkit-error-unknown-option-serve
fileName: faqs-toolkit-error-unknown-option-serve
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:16"
---
# What should I do if the error message "ERROR: unknown option '--serve'" is displayed?

**Symptom**

1. After the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/YqAuDgI_QW-Bz89uy4SkXA/en-us_image_0000002818195123.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEBCCF403D08385D0CEDC38EFCDC5DE3493A7740ED9734C8FE8021ADA19C332E) button is clicked, the atomic service does not respond for a long time and fails to launch.
2. When a CLI tool is used to enable hot reload, an error message is displayed: error: unknown option '--serve'.

**Possible causes**

The ASCF ToolKit version is outdated and fails to satisfy the minimum dependency version requirement.

**Solution**

Upgrade the ASCF ToolKit to 1.0.4 or later. For details, see [Upgrading the ASCF Toolkit of an Existing Project](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/ascf-plugin#upgrading-the-ascf-toolkit-of-an-existing-project).
