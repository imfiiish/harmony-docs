---
title: "What should I do if attach and incremental debuggings fail on 2-in-1 devices?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-63
fileName: faqs-app-debugging-63
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:36"
---
# What should I do if attach and incremental debuggings fail on 2-in-1 devices?

**Symptom**

1. Application debugging fails on a 2-in-1 device, and the error message shown in the following figure is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/GITgWhC3RUOx336MnbQLZQ/en-us_image_0000002557414329.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E67E2389E86394936B9EF2CE6E78E5D04775A5648D39BC20CB6FDC412878A50)

1. Application incremental debugging fails on a 2-in-1 device, and the error message shown in the following figure is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/lF2hyjQwReyQT-2nDlUkHQ/en-us_image_0000002526214500.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=63AFDD438B68B1BDCA503F0621748AB5C70D719E8BB9A00D5E8718FFEC3DCB87)

**Solution**

The possible cause of the preceding errors on a 2-in-1 device is that the application acceleration service is enabled. To resolve these errors, go to **Settings** > **App acceleration** on the device, check whether the application acceleration service is enabled. If the service is enabled, disable it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/yYlO9lMPQQKOwlNGmk9i8A/en-us_image_0000002557334361.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=096D4941F3AD082B994F8DACC5198249C0FC28A8A4F2BA4FE83C0E87828CFA2E)
