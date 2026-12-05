---
title: "How do I resolve the 'arkts-no-any-unknown' and 'Cannot find module 'xx' or its corresponding type declarations' errors?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-129
fileName: faqs-compiling-and-building-129
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "arkts-no-any-unknown" and "Cannot find module 'xx' or its corresponding type declarations" errors?

**Symptom**

The error messages "arkts-no-any-unknown" and "Cannot find module 'xx' or its corresponding type declarations" are displayed during compilation.

**Possible Causes**

The module could not be found due to case sensitivity. This issue often occurs when both types of errors appear in images. It only occurs on Linux, not on Windows or macOS.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/LqCOcSZ1TE2dQPvDisZU8w/en-us_image_0000002194158772.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=BABBDE180572B3F6E9436B7CA6F815CC789F9A96D237247D58101536EF7DECAD)

**Solution**

Resolve the case sensitivity issue in the references.
