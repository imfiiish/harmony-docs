---
title: "What should I do if 'container is not running' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-test-4
fileName: faqs-app-test-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > App Testing"
updated: "2026-05-15 01:46:20"
---
# What should I do if "container is not running" is displayed?

**Symptom**

When the **hdc -n shell param set persist.ace.testmode.enabled 1** command is executed on a HarmonyOS device, the error message "container is not running" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/5vFRARkwTf2rPrYM7FzLvg/en-us_image_0000002194318268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B3C1EE593E966DDA4267AF47381A380503F741844F0462EBA527E8E1825FDDE)

**Solution**

Run a test case in DevEco Studio. Push the package to the device. Then, run the **hdc -n shell param set persist.ace.testmode.enabled 1** command.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/fm2hQKIwRc6TW7qhBZ4_MA/en-us_image_0000002194158644.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A17357AFC5824D70BC50C46746E5A6D7DD247BF9209F913AD0C544D35209E75)
