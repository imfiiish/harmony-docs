---
title: "What should I do if an error is reported when the signature is generating?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-80
fileName: faqs-compiling-and-building-80
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# What should I do if an error is reported when the signature is generating?

**Symptom**

An error is reported when the signature is generating.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/hljC6P4OQqmpXbzMd1jbwg/en-us_image_0000002229604377.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=94D0958E18E2339D971B143379D7BF4DD734E93BD51C381EC6902797B6824AA0)**Solution**

You can delete the local **material** directory from the signature file path corresponding to the **profile** file (*.p7b) or **Certpath** file (*.cer) provided on the signing page and restart DevEco Studio for signing.
