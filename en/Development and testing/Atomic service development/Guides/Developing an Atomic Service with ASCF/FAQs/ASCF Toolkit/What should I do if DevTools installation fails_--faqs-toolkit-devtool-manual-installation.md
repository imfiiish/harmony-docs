---
title: "What should I do if DevTools installation fails?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-toolkit-devtool-manual-installation
fileName: faqs-toolkit-devtool-manual-installation
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:16"
---
# What should I do if DevTools installation fails?

**Symptom**

DevTools fails to be installed, with example errors shown in the figures below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/d6Zbr1POSba8mLUji6xb1A/en-us_image_0000002789195660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7A96F2E0406E3DCD2C0F40A74D1D8DD8A94A84C34A55BCAA8A53044C8A7EC9A)

Or

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/FGIs3PqqTRuesDOtxGyfwg/en-us_image_0000002818195125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8AAA973E903F1A435437F28EA089E1DDFB7D0C6F092E3C6101A4883F750304E)

**Solution**

Manually install DevTools to the specified cache directory. Examples of ASCF cache directories are as follows:

Windows: C:\Users*Username\AppData\Local\ascf-cache\Cache*

macOS: **/Users/Username/Library/caches/ascf-cache**

Taking Windows as an example, create a folder and install DevTools under the current folder with the following command:

```
npm install chrome-devtools-built@1.20253003.0
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/4pGSWMfAS4-2sTvTw6b3zQ/en-us_image_0000002789035724.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE1554426D3E9E3923198F5D7BE81B1D2763BF9125A3F9856EB6CA94A2979436)

Enter the **node_modules** directory, rename the **chrome-devtools-built** folder to **chrome-devtools**, and copy it to the cache directory.
