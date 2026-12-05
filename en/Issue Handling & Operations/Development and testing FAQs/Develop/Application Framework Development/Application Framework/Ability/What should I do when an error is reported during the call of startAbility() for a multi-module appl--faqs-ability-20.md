---
title: "What should I do when an error is reported during the call of startAbility() for a multi-module application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-20
fileName: faqs-ability-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:51"
---
# What should I do when an error is reported during the call of startAbility() for a multi-module application?

**Possible Causes**

A device in the project has multiple modules with mutual calls, but not all HAPs of the modules are installed to the device.

**Solution**

Choose **Run** > **Edit Configurations** and set the installation method for the HAP file of a specified module. Selecting **Keep Application Data** will install the application or service in overwrite mode, which retains the application or service cached data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/7_DchJdbRTqkdBV0rXw1nA/en-us_image_0000002194318612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130703Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D38DE5D50079BA086247A494001124FB07F02471E7B26E185FA5BF4927AF4ED)

**Reference**

[Setting the HAP Installation Mode](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-debug-configurations#section531811771410)

[module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file)
