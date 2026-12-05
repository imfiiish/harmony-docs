---
title: "Does it support #include <memory_resource> and std::pmr::vector?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-149
fileName: faqs-arkts-149
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:58"
---
# Does it support #include <memory_resource> and std::pmr::vector?

Currently not supported.

Polymorphic memory resource containers such as **<memory_resource>** and **std::pmr::vector** are supported since C++17. You can find that the current LLVM version is 15.0.4 in the SDK. Some advanced features of C++17 are not supported.

Windows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/XPsjkSp8Q7m1UQDi-4qdNA/en-us_image_0000002335841501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130706Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E8979098D038881D2B01983F5131CFCF4564BA2B8BCC85BCA13CCF995119D0C)

Mac:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/wDuyCn0CTl6wNPsQPSNJiw/en-us_image_0000002301915320.png?HW-CC-KV=V1&HW-CC-Date=20261205T130706Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA0D230E3C47154F0FBB64497D0370388D37FBDE262BDC17B8083C8F5B83DAEA)
