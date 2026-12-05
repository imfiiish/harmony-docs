---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/aodnavigation-preparations
fileName: aodnavigation-preparations
lang: en
section: "Guides and API references > Guides > System > Hardware > AOD Navigation Kit"
updated: "2026-12-02 11:52:43"
---
# Preparations

#### Basic Preparations

Complete basic preparations by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview) before proceeding with subsequent development activities.

#### Enabling AOD Navigation Service

To use the AOD navigation feature, you need to enable the AOD Navigation Service first. Detailed steps are described as follows:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/kJiHZ3ocTHes6SXSVDdODg/en-us_image_0000002800269874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=372B6603C9A13EE65C16457B28ABA81A6D622F01BD376645402AEB164060DEFC)
2. Click the project for which you want to enable the AOD Navigation Service.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/XuGL94p-QUq32jkOCh1HLg/en-us_image_0000002800109938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=28B4450CDB3EF51A13DD47C8B06225419EBC26EFCD58044B110675FA573ECC8E)
3. Go to the **Manage open capabilities** tab page, find the **AOD Navigation Service** item, and click **Request**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/QUS1PST6QvWfhUpZ5TjFOQ/en-us_image_0000002828549833.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DE20E95915D36ABC141848575B77C559FB16471EE735DCEA071E779DFB5E85C)
4. Click **Next** after confirming that you meet all the conditions for enabling the AOD Navigation Service.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/-Vo6gxDNQRuIHq5an9g4Hw/en-us_image_0000002828669761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=2767E203AA099A92570374B8BDC3D0421152A7581987546D5ABF0224A8BA2DEA)
5. Set the parameters related to the AOD Navigation Service request.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/kj9NMDeaQ0m3HCHGfmzFtg/en-us_image_0000002800269876.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB81CBBABC4D30570A80C8FB849717739B8ECBF8C5C6368CCFCF1AD40CD0CC07)
  The requirements for completing the **Request reason** text box are as follows:
  - App introduction: Describe the app type. Example: XXX is a [type] app.
  - Usage scenario: Describe when this permission is used. Example: In [scenario], the app requires access to [capability].
  - Request purpose: Describe the purpose of requesting this permission. Example: After using [feature], users perform [action] to receive [service].
  - **Commitment**: Add the following commitment: "We commit to using this feature solely for approved scenarios. If this feature is used beyond the permitted scope, Huawei reserves the right to revoke access to this feature."
6. After the system sends a message to the **Interaction center** module, wait for the review. The review result will be sent to the [Interaction center](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/interactive) module through an internal message within three working days. Once the request is approved, the AOD Navigation Service is selected by default.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/-aexTWfZTSa_cezMY3CLaw/en-us_image_0000002800109940.png?HW-CC-KV=V1&HW-CC-Date=20261205T130443Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD849224D237D4CC1079E84F267CD218139E8768EC82D960A24D98E29A19F51C)
