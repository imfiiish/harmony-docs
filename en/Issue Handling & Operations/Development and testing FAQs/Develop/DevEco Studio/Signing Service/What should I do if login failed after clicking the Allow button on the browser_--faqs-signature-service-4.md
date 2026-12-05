---
title: "What should I do if login failed after clicking the Allow button on the browser?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-4
fileName: faqs-signature-service-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:20"
---
# What should I do if login failed after clicking the Allow button on the browser?

**Symptom**

After you log in with a HUAWEI ID that has passed real-name authentication and click **Allow** to grant required permissions, the error message shown below is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/3omP9fjAT7a8v4aR7ei45w/en-us_image_0000002229604393.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B5DFD432B9D07C46A3B5BA6C96D23DF4025B017F6DE6A9238236D10E88B0885)

**Solution**

This issue may be caused by the HTTP proxy settings of DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/5V3JCoR0Que-aVpsfC2jVg/en-us_image_0000002194318608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3E6FE0E12D30FDC19EF3F5F128725EB5EAA0D2F3E1DCD4841916D48A0E2E5C3)

1. Check the HTTP proxy settings.
  - If the network can access the Internet without a proxy, setting a proxy will affect the login authorization of the Emulator. In this case, set HTTP Proxy to No proxy.
  - If your network requires a proxy to access the Internet, set HTTP Proxy to Manual proxy configuration. For details, see Setting Up the Proxy.
2. On the DevEco Studio page, click **Cancel** and perform login authorization again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/WvlhZJgCTy-M_tJu3kVMrA/en-us_image_0000002229758881.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD3341D062DAC1F99B4023115F19050548C358E178CBB47D4859307CF6E00EB4)
