---
title: "What should I do if 'Only one default card can be configured in the form_config.json file' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-39
fileName: faqs-compiling-and-building-39
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:35"
---
# What should I do if "Only one default card can be configured in the form_config.json file" is reported during compilation?

**Symptom**

DevEco Studio compilation fails. The error "Only one default card can be configured in the form_config.json file" is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/qFWaueo7T7CJ6IZzSAbLSQ/en-us_image_0000002229758657.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=E12E01EA4184219FADBA0470EF92FB8503D1EBC8FF9F71A4391D9D4DC35574CF)

**Possible Causes**

In DevEco Studio NEXT Developer Preview2 and later versions, the following rule is added: In the widget configuration file, **isDefault** cannot be left empty. Each UIAbility has only one default widget.

**Solution**

Go to the **module.json5** file and select the only default widget. Set **isDefault** of other widgets to **false**.
