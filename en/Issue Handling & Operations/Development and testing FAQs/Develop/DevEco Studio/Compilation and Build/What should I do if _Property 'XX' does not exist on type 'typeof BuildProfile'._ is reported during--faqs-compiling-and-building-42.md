---
title: "What should I do if 'Property 'XX' does not exist on type 'typeof BuildProfile'.' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-42
fileName: faqs-compiling-and-building-42
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:36"
---
# What should I do if "Property 'XX' does not exist on type 'typeof BuildProfile'." is reported during compilation?

**Symptom**

The custom parameter **BuildProfileFields** that is not defined in the HAP is used in the APIs externally provided by the local HSP module. HAP references the API in the HSP module. As a result, the compilation fails, and the error "Property 'XX' does not exist on type 'typeof BuildProfile'" is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/tDDkWbY4RPKYO9mN_qnNag/en-us_image_0000002194158808.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F5FB5C3C8ADC78041F53B3955CF547125DA9438060FDCCB0E2A78E54F616832)

**Solution**

You can resolve this issue using two methods:

- Configure the same custom parameter BuildProfileFields in the HAP as in the HSP.
- In the project-level build-profile.json5 file, configure the custom parameter BuildProfileFields to match that of the HSP. This applies the HSP module configuration globally across the project.
