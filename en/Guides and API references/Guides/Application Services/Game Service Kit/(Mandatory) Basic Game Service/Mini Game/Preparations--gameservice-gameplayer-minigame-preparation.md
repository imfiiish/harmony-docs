---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-minigame-preparation
fileName: gameservice-gameplayer-minigame-preparation
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Mandatory) Basic Game Service > Mini Game"
updated: "2026-12-02 11:49:30"
---
# Preparations

#### Creating a Mini Game

To release a mini game on AppGallery, you need to create an atomic service of the mini game type in AppGallery Connect. Relevant parameters need to be set as follows:

- **App type**: Select **Atomic service**.
- **Level-1 app category**: Select **Mini game**.

It is recommended that the name of the game package for official release not contain words such as **test** and **dev**.

#### Applying for Identity Verification by the National Press and Publication Administration

According to the Notice on Carrying Out the Interface Integration Work for the Online Game Anti-addiction Identity Verification System issued by the National Press and Publication Administration, all game publishing and operating enterprises were required to complete interconnection with the [online game anti-addiction identity verification system](https://wlc.nppa.gov.cn/fcm_company/index.html#/login?redirect=/) before June 1, 2021, with **bizID** (game filing identification code) obtained. A game's **bizID** needs to be configured in AppGallery Connect for Huawei to connect to the National Press and Publication Administration's identity verification system and enable mandatory identity verification. No additional development is required from developers. For details, please refer to [Applying for NPPA Identity Verification](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-identification-applyfor-0000002660208647).

#### Applying for Filing

Refer to the [app filing guide](https://developer.huawei.com/consumer/cn/doc/App/50130), [quick game filing guide](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-filing-guide-0000002318138840), and [filing preparations for mini games developed within China](https://developer.huawei.com/consumer/cn/doc/doccenter-games/quickgame-filing-chinese-preparation-0000001979934858) to complete the mini game filing, and ensure that the filing information is stored properly.

#### Applying for the JSVM Permission and Storage Space Management Open Capability

To release a mini game, you must apply for the JSVM permission and storage space management open capability.

#### Generating a Signing Certificate

The signing information, including the digital certificate and profile, can ensure the integrity of your mini game.

- For details about how to configure the signing information during debugging, please refer to [Signing Your App/Atomic Service Manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
- For details about how to configure the signing information during release, please refer to [Release](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app).

#### Configuring a Signing Certificate Fingerprint

AppGallery Connect automatically generates a public key for the certificate and calculates the SHA-256 fingerprint. You need to obtain and configure the SHA-256 fingerprint in AppGallery Connect. Each game can add a maximum of four signing certificate fingerprints. For details, please refer to [Configuring a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933).

Add the fingerprint of the debug certificate in the debugging phase and add the fingerprint of the release certificate in the release phase.

#### Configuring the App ID, Client ID, and Permissions

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, select your project and mini game, and obtain the app ID and client ID under **App information**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/wUAloKoYSwaSZVxdZ5AEYA/en-us_image_0000002828550267.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=211E3809EF3DB6E128E020B6397E95DFBEDF12CD3C19BD2963598919C1008A29)
2. In the **module.json5** file of the **entry** module in the project, add **metadata**, configure **client_id** and **app_id** in **metadata**, and add **requestPermissions** to configure ACL permissions and open capabilities. The sample code is as follows:
  ```
  {
    "module": {
      "name": "entry",
      "type": "entry",
      "description": "$string:module_desc",
      "mainElement": "EntryAbility",
      "deviceTypes": [
        // ...
      ],
      // ...
      "pages": "$profile:main_pages",
      "abilities": [
        // ...
      ],
      "requestPermissions": [
        {
          "name": "ohos.permission.INTERNET" // Configure the network permission.
        },
        {
          "name": "ohos.permission.kernel.ALLOW_EXECUTABLE_FORT_MEMORY"
        },
        {
          "name": "ohos.permission.atomicService.MANAGE_STORAGE"
        }
      ],
      "metadata": [ // Configure the following information:
        {
          "name": "client_id",
          "value": "xxx" // Set it to the client ID obtained in the preceding step.
        },
        {
          "name": "app_id",
          "value": "xxx" // Set it to the app ID obtained in the preceding step.
        }
      ]
    }
  }
  ```

#### Configuring the App ID Mapping

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, select your project and mini game, choose **Build** > **Game Service** from the navigation pane on the left, and click **New Configuration**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/bOb8os_bRguxIEcWP3utUw/en-us_image_0000002828670197.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=52F05F5A6B29EC60E65387DEBA776214AE78DA322D3433335F36C803E2D12906)
2. In the **Adding configuration information** window, set the parameters and click **Next step**.
  Ensure that the mapping between the mini game (in HAP format) and the quick game (in RPK format) is correctly configured. If you select a game of an incorrect type, you will be prompted to reselect a correct game.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/zX_9C-AySYCBTSvdZpCEOQ/en-us_image_0000002800270306.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=77B63518C4799649E44814265BFB882DFFA0D790C75A3AAA69792114190156EB)
  | Parameter | Description |
  | --- | --- |
  | HarmonyOS 5.0 and above game | Select the mini game (in HAP format) to be released. |
  | HarmonyOS 4 and below game | Select the corresponding quick game (in RPK format) that has been released or is in draft state. |
3. (Optional) Enter the callback address of your server and click **OK** to submit the app ID mapping for approval.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/nyHmSF9YRYe6I4VlqGzCbw/en-us_image_0000002800110374.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=50B923AD94FDD00D12BE9DAB98A8D62DE63BF8CDEE3CCDCCEB3189B104D6F6E2)
4. Any exceptions (for example, the release status does not meet the requirements) will be indicated in red text in the dialog box shown below. You are advised to click **Cancel** and reconfigure the app ID mapping. If you ignore the exceptions and click **OK** to continue submitting, your app ID mapping configuration may be rejected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/B_fwO4D-TBOjFJen9W2NqA/en-us_image_0000002828550269.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EB9D12EDAA92DA0055CC266264D8FF789ADC7ECA3461B6111AE10CE81018258)
5. After you submit your request, it will take 1–3 working days for Huawei staff to complete the review. If you want to reconfigure the app ID mapping after it has taken effect, submit a request for deleting the mapping first.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/C1f_m2RfQ_Gvwck4Cm3zxw/en-us_image_0000002828670199.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=23AA4F6AC993429659E2C511E3F7D9D56FB800ABAB785EB94879ADA3D54612BF)
  The review result of the app ID mapping configuration or deletion request will be sent to you through the interaction center or email.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/NaNk7afuQcGeA2X8ME92TQ/en-us_image_0000002800270308.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A99A5A80DD02E2E67A040F40D79865E5EBA52B6D8228ABEED3AFB06A27640EC)
