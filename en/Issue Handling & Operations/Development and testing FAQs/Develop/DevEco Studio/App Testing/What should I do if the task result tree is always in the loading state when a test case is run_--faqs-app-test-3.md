---
title: "What should I do if the task result tree is always in the loading state when a test case is run?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-test-3
fileName: faqs-app-test-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > App Testing"
updated: "2026-05-15 01:46:19"
---
# What should I do if the task result tree is always in the loading state when a test case is run?

**Symptom**

If multiple modules (for example, the entry and feature modules) depend on the HSP module, the task result tree remains stuck in the loading state after you run the entry and HSP modules on the device, followed by running the test cases of the feature module.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/5Hc7R78TSpGo_V6J1UD1jA/en-us_image_0000002229758525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C61595EB01CAB9BAB2C40D91E386051FC022C82B5EB088AFC5F7480DC9C1259)

**Solution**

1. Open the **ohosTest/ets/testrunner/OpenHarmonyTestRunner.ts** file in a non-entry module.
2. Add the **moduleName** field to **lMonitor** and **want** respectively. This field is used to specify the name of the current module, that is, the value of **name** for the **module** field in the **module.json5** file. The sample code snippet is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/XE_kl4b2SIiDEIeG3cgbew/en-us_image_0000002194158652.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=087312F2738F51962E322FD36BE682D8E2FBDC20FFDADE1E8B18365413D1DCC0)
