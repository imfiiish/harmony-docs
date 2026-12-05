---
title: "How do I resolve the 'Declaration merging is not supported (arkts-no-decl-merging)' or 'Cannot redeclare block-scoped variable 'xxx'' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-127
fileName: faqs-compiling-and-building-127
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "Declaration merging is not supported (arkts-no-decl-merging)" or "Cannot redeclare block-scoped variable 'xxx'" error?

**Symptom**

When the same variable, interface, or enum is declared in different files, DevEco Studio does not flag an issue. However, an error occurs during compilation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/6Y8VWgiPSuK2OugZW7zsaA/en-us_image_0000002229604153.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=849E2FC2A9E8D2D1278E9D763C6257477E562849C9D45E7E588911103198A4B5)

**Solution**

If a file does not contain the **export** keyword, it is considered part of the global namespace.
