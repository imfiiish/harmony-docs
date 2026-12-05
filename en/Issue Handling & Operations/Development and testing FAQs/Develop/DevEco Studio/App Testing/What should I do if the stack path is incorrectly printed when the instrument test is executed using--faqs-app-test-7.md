---
title: "What should I do if the stack path is incorrectly printed when the instrument test is executed using a command?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-test-7
fileName: faqs-app-test-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > App Testing"
updated: "2026-05-15 01:46:24"
---
# What should I do if the stack path is incorrectly printed when the instrument test is executed using a command?

**Symptom**

In DevEco Studio 5.0.3.400, when an instrument test is performed using the command, the file path and location in the stack information is incorrect ("|" instead of "/"). The problem persists after the DevEco Studio version is upgraded to 5.0.3.401 or later.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/F0YN0PhoRN6WDf5Dk78ZVQ/en-us_image_0000002194158620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC29F2975912F693EEA8D801CEE1D90B8893DB03A60CE3519B327F7562A7A448)

**Possible Causes**

The **.test** and the **build** folders generated in DevEco Studio 5.0.3.400 are not deleted.

**Solution**

Delete the **.test** and **build** folders and execute the test case again.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/PkeT-TdlR5GffkKVnYqcYQ/en-us_image_0000002194318232.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2CAFD5E90F03E02EE177DDA0514A4A303C9DB9544C53597AF81811CCCB440C4)
