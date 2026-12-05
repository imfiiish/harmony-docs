---
title: "How do I resolve the issue of Alignment.Bottom not taking effect in the Stack layout?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-160
fileName: faqs-arkui-160
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I resolve the issue of Alignment.Bottom not taking effect in the Stack layout?

**Symptom**

In the **build()** function, **Stack** is used as a container, with the **alignContent** parameter set to **Alignment.Bottom**, and the **align** attribute set to **Alignment.Center**. However, the **Alignment.Bottom** settings do not take effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/qEvf-lJ1S6Wj9OcnRANABw/en-us_image_0000002229604149.png?HW-CC-KV=V1&HW-CC-Date=20261205T130709Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6733148E1907E8D4214A9307B978800712DE250BF374BD1DAB7303DBEB77EEA)

**Solution**

By default, the Stack layout uses a single alignment policy. When both **alignContent** and **align** are set, whichever is set last takes effect.
