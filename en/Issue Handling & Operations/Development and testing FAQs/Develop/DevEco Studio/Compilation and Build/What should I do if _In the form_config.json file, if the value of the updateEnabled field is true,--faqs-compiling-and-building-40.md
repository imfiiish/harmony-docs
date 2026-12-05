---
title: "What should I do if 'In the form_config.json file, if the value of the updateEnabled field is true, the updateDuration and scheduleUpdateTime fields cannot be both empty' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-40
fileName: faqs-compiling-and-building-40
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:36"
---
# What should I do if "In the form_config.json file, if the value of the updateEnabled field is true, the updateDuration and scheduleUpdateTime fields cannot be both empty" is reported during compilation?

**Symptom**

If the value of **updateEnabled** is **true** in the **form_config.json** file, the **updateDuration** and **scheduleUpdateTime** fields cannot be empty at the same time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/70zNfSlERE6qlwbT3dayZg/en-us_image_0000002229758573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=09B0D45F43A4EBC2C8225F33516A845F0713F40AEC4A156FEFB3713B5A4B4C3B)

**Possible Causes**

In DevEco Studio NEXT Developer Preview2 and later versions, the following rule applies: The widget configuration file must contain **updateEnabled**. If **updateEnabled** is set to **true**, you can choose to update the widget at a specified interval (**updateDuration**) or at the scheduled time (**scheduledUpdateTime**). If both of them are set, **updateDuration** takes precedence.

**Solution**

Go to the **module.json5** file and set **updateEnabled** to **false**, or set **updateDuration** and **scheduledUpdateTime** as required.
