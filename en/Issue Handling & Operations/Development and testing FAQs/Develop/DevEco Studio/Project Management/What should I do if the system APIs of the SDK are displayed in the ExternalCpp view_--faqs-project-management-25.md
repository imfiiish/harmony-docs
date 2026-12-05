---
title: "What should I do if the system APIs of the SDK are displayed in the ExternalCpp view?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-25
fileName: faqs-project-management-25
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:32"
---
# What should I do if the system APIs of the SDK are displayed in the ExternalCpp view?

**Symptom**

The ExternalCpp view displays the system APIs of the SDK.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/fOWEGt9xSLmaVoinM6U-Lw/en-us_image_0000002194158908.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=C59804F013442DD8768BD9D9F8F75E136F23CFF17FE9AF0E138688EE665A3B1B)

**Possible Causes**

The same project is opened in multiple DevEco Studio (including Command Line Tools) processes on the local PC and is built in daemon mode.

**Solution**

Close unnecessary DevEco Studio (including Command Line Tools) processes or use the **--no-daemon** mode to build the project.

**Reference**

[Using the Daemon Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-daemon)
