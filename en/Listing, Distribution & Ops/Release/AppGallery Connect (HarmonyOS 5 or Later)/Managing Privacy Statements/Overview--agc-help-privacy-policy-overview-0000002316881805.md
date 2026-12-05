---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-privacy-policy-overview-0000002316881805
fileName: agc-help-privacy-policy-overview-0000002316881805
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Privacy Statements"
updated: "2025-07-28 08:10:06"
---
# Overview

When releasing an app or atomic service, you must provide a privacy policy to inform users about how their data is collected and used.

- HarmonyOS apps: You can customize a privacy policy or use the privacy statement hosting service to generate a privacy statement.
  - If you already have a dedicated website that describes your privacy policy and user rights, you can simply provide the URL during app release. In this case, you do not need to use the privacy statement hosting service described in this section.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250728161005.18408387016744994083849009618454:50001231000000:2800:F269D3D00D4BD54904FADEFB685A161DE48833FF836F0C8C0DC30D857CB477F6.png)
  - If you do not have such a website, and your app will be released in the Chinese mainland for distribution on phones, tablets, or PCs/2-in-1 devices, you can use the privacy statement hosting service provided by AppGallery Connect. This service allows you to generate a privacy statement based on a standardized template. Then select the created content during release. For details, please refer to Configuring a Privacy Statement (for a HarmonyOS App) and Configuring a User Agreement.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250728161006.42281596547650227827593585350090:50001231000000:2800:59A0E8D8DC379A48F5A4DB2AB8D3F1EBE47BE8A7A1D49C91EE7B9FA0D521DC61.png)
- Atomic services: You must use the privacy statement hosting service of AppGallery Connect to generate your privacy statement based on the standardized template. Then select the created content during release. For details, please refer to Configuring a Privacy Statement (for an Atomic Service) and Configuring a User Agreement.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250728161006.35068235291583596625639045990302:50001231000000:2800:5C4804A13471AA6F8A2C093AAB7C27B3B1F5F622149422F964400D06EAB55147.png)
  Apply to Huawei if some atomic services under your account do not need to use the privacy statement hosting service. After receiving your email, Huawei will arrange a support specialist for you within 1 to 3 working days. Send a request email according the following requirements:
  - Email address: agconnect@huawei.com
  - Email subject: [List of apps not using the privacy statement hosting service]-[App type]-[App name]-[App package name]-[App ID]-[Developer ID]. For details about how to query information such as the app package name, please refer to Viewing App Information.
  - Email body: Please specify the reason of your request.

If your app or atomic service uses the privacy statement hosting service, the standardized privacy agreement pop-up will be displayed by default when users launch your app or atomic service for the first time. Do not implement such a pop-up yourself in your app or atomic service. Otherwise, your release request will be rejected.

| Privacy Agreement Pop-up in Apps | Privacy Agreement Pop-up in Atomic Services |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250728161006.64891387332200570263134238788699:50001231000000:2800:DB8C3F90D21DB0C3DEA1132FCAAD7F0BB734F1F5CB41C0C36A1757B43B91742B.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20250728161006.69909190002718298393935499231308:50001231000000:2800:DC1EFB3C466C3C3314661DDA0027B2E9CA193339EE1AC91A3AED8C937071B4FF.png) |

After configuring a privacy statement using the privacy statement hosting service, you can integrate the [privacy agreement management service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-privacy) of AppGallery Kit into your app or atomic service to implement functions such as querying the privacy agreement URL, querying the privacy signing status, terminating a privacy agreement, and launching the standardized privacy agreement pop-up.
