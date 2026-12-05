---
title: "What should I do if 'LABEL_VALUE_ERROR' is reported?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-15
fileName: faqs-compiling-and-building-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:27"
---
# What should I do if "LABEL_VALUE_ERROR" is reported?

**Symptom**

**LABEL_VALUE_ERROR** is reported during project synchronization, compilation, or build.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/GEOnbO_pRVCaNXrnwqqRrQ/en-us_image_0000002229758717.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=06AE9B7765A28860F24DC72E07E3EAB95765E847C01A805BC97245AE3033F778)

**Solution**

The resource reference rules of the **config.json** file have changed. Change the value of the **label** field to the resource reference mode.

1. Choose **resources** > **base** > **element** and add the corresponding string to the **string.json** file.
2. Reference the string resource again in the **config.json** file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/eCI5i_PhQXCpPj_o8p0AjQ/en-us_image_0000002194158844.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA8A65AC027394D0775272CCF5F5FBD66574C2A351B9A3033805B1760644A99D)
