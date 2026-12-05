---
title: "What should I do if the website cannot be reached after I click Allow?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-5
fileName: faqs-signature-service-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:22"
---
# What should I do if the website cannot be reached after I click Allow?

**Symptom**

After you log in with a HUAWEI ID on the browser and click **Allow**, the browser redirects to **http://localhost:10101/xxx**, and the error message "This site can't be reached" is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/xqzUcX9XQxKwehj5ZEe-HQ/en-us_image_0000002194318008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=E177E54AE898126F05FE11752A30632E0F189B268BEAF75AEFB1FF4A6D42C1F6)

**Solution**

There may be an issue with the login channel between DevEco Studio and HUAWEI ID during login authorization. This may occur if you click Cancel or if DevEco Studio is closed unexpectedly during login.

Try to log in again. Do not perform other operations during the process. If the issue persists, check and configure the HTTP proxy of DevEco Studio. For details, see [What should I do if login failed after clicking the Allow button on the browser?](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-4)
