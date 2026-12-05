---
title: "How do I resolve the 'The 'tag' keyword is not allowed for 'version' at 'xxx/oh-package.json5'.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-149
fileName: faqs-compiling-and-building-149
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "The 'tag' keyword is not allowed for 'version' at 'xxx/oh-package.json5'." error?

**Symptom**

The **tag** keyword is not allowed for the **version** field in the **oh-package.json5** file.

**Possible Causes**

When the value of the **version** field in the **oh-package.json5** file is configured using **parameterFile**, the relevant parameter in the **parameterFile** configuration file incorrectly contains the **tag** keyword.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/Flzs1m_VRiSmhyvi2yHnHg/en-us_image_0000002229604173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8CDB14BF4F020CC3452F0E49217B75F466F045DCC899D2F70113C5AF628057A)

**Solution**

Identify the parameter referenced in the value of the **version** field in the **oh-package.json5** file, and update its value in the corresponding **parameterFile** configuration file to a valid value that does not contain the **tag** keyword.
