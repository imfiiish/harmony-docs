---
title: "What should I do if test cases fail to be executed when the original project is opened using the new DevEco Studio version?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-test-6
fileName: faqs-app-test-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > App Testing"
updated: "2026-05-15 01:46:23"
---
# What should I do if test cases fail to be executed when the original project is opened using the new DevEco Studio version?

**Symptom**

If a project is created in a version earlier than DevEco Studio 3.1.0.400, after DevEco Studio is upgraded to 3.1.0.400 or later, the project fails to run test cases and the error message "A page configured in 'test_pages.json' must have one and only one '@Entry' decorator" is displayed.

**Figure 1** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/Cl2byKuTQUKFyUSsI8rGtw/en-us_image_0000002229604113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=865B67BA800B00E1100E0374BDE5D3E0B346B7C8C1BA07B8EAD57E035CE66382)

**Solution**

Rename the **TestRunner** and **TestAbility** directories **testrunner** and **testability**, which are in lowercase, and run the test cases again.

**Figure 2** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/k1fSvG5nT_OeIMWDhL4qFQ/en-us_image_0000002194158732.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2184EF6DD75380B1A72AE562508A98C128505C4609FE8FE4070AE01D1CEA283)
