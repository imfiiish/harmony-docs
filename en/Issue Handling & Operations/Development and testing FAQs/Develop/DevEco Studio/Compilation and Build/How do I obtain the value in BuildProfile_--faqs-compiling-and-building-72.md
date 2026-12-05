---
title: "How do I obtain the value in BuildProfile?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-72
fileName: faqs-compiling-and-building-72
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# How do I obtain the value in BuildProfile?

After the **BuildProfile** file is generated, you can import the file to the code through the relative path. For example, use this file in the **Index.ets** file of the HAR module as follows:

```
import BuildProfile from './BuildProfile';
```

Obtain the value in the **BuildProfile** class as follows:

```
const HAR_VERSION: string = BuildProfile.HAR_VERSION;
const BUILD_MODE_NAME: string = BuildProfile.BUILD_MODE_NAME;
const DEBUG: boolean = BuildProfile.DEBUG;
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/bMPeWGIaSkiM3kYRXTdLnw/en-us_image_0000002229604169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABEDA0E671E826C372E4F70D7CABFFB1F9F1CB1E93B01853106D8F42025A4E83)

**Reference**

[Obtaining Build Parameters During HAR Running](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para-guide#section68146594553)
