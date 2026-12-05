---
title: "Enabling Payment Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-config-agc
fileName: payment-config-agc
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Preparations"
updated: "2026-12-02 11:48:53"
---
# Enabling Payment Kit

Complete basic preparations and fingerprint configuration by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview) before proceeding with subsequent development activities.

1. Subsequent integration involves app ID binding and is available only to enterprise developers. After registering as a developer, [verify the developer identity as an enterprise developer](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489) and prepare necessary materials such as the business license of your enterprise.
2. You can add a maximum of four signing certificate fingerprints for each app or atomic service.
3. **Select manual signing when [configure signing information](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#configuring-signing-information).**

#### Deployment Procedure

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/BB9dpXpCSsG9Hg-Ch0uyKg/en-us_image_0000002828550445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AA6662CC3499056F39A6DEE539D2F640CC56BE85A11D4C09A25E02974CFD695)
2. Find your project from the project list (or create one if you have not created any project yet), and click the app for which you need to enable Payment Kit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/9MJNBb47SvuvjGrBuXWdCQ/en-us_image_0000002828670377.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1072D0329B9A000EE58EF24CDE829CC32F22EEB7A352D7BE47808561AE8BAEE)
3. Enable the kit. The operation path is as follows:
  - Atomic service: **Earn** > **Payment Kit** (You can search for **Payment Kit** in **Customize menu bar** and pin it to the navigation tree.) > **PetalPayMerchant** (non-virtual category) > **Activate now**.
  - HarmonyOS app: **Earn** > **Payment Kit** (You can search for **Payment Kit** in **Customize menu bar** and pin it to the navigation tree.) > **PetalPayMerchant** (non-virtual category) > **Activate now**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/1iart4ibSaCTDbrzN8QFfg/en-us_image_0000002800270488.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=348C1662DA918D9F0EBE955EE3DCD328325F85B95045DEC54F1C8B6AA6619C82)
4. If merchant registration is required, request to bind the merchant ID to an app ID after the service is enabled. For details, please refer to [Binding a Merchant ID to an App ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-binding-appid-to-merc). (If the merchant is not registered, you can request a payment merchant ID to register the merchant first. For details, please refer to the section for [registering a merchant](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-merc-regist-apply).)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/kO-QJ2duSCOMuu60x1beFA/en-us_image_0000002800110552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=1841A620FEFB931256A1C556EA47390BEDC9125692B70D3DC9E3B126CDA35C13)
