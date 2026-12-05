---
title: "What should I do if 'Signing material error' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-44
fileName: faqs-compiling-and-building-44
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:36"
---
# What should I do if "Signing material error" is reported during compilation?

**Symptom**

DevEco Studio compilation fails and the error is reported as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/JnHXk8NxTN6qQ3YV9h46jg/en-us_image_0000002229604197.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=E509C9325FBC0FC6CBD7436799304903C59ACAED430C9520C5388A93E28BF9C7)

**Solution**

Delete the metafile in the **.hvigor** directory in drive C, and then sign and compile the file again.
