---
title: "What should I do if the error message 'hap path error' is displayed during application running?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-55
fileName: faqs-app-debugging-55
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:35"
---
# What should I do if the error message "hap path error" is displayed during application running?

**Symptom**

When an application is run or debugged, it crashes and the error message "errorMsg:hap path error" is displayed.

**Solution**

The dependency package may not be installed. Choose **Run/Debug Configurations** > **Deploy Multi Hap****/Hsp**, select **Deploy Multi Hap/Hsp Packages**, select the dependency package, and run the application again.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/BE7xu4sWToSsSoXRBiZoXw/en-us_image_0000002487797922.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C500ABAABDECECC7B58E549EAF496C5DD1A7407073258656F1228C0D2ACB2CC)
