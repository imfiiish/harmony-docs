---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-nearbytransfer-config-agc
fileName: gameservice-nearbytransfer-config-agc
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Optional) Game Nearby Transfer"
updated: "2026-12-02 11:48:40"
---
# Preparations

#### Creating a Game

To release a game on HUAWEI AppGallery or use services provided by AppGallery Connect, you need to create a game app in AppGallery Connect. For details, please refer to [Creating a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506). Relevant parameters need to be set as follows:

- **App type**: Select **HarmonyOS app**.
- **Level-1 app category**: Select **Game**.

#### Generating a Signing Certificate

The signing information, including the digital certificate and profile, can ensure the integrity of your game. Configure it by referring to [Configuring Signing Information](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#configuring-signing-information).

#### Configuring the App ID and Required Permissions

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, find your desired app, and click it to access the **Project settings** page. On the **General information** tab page, find the app ID under **App information**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/3P0e7F8mRUSRcw2JyTT1Mw/en-us_image_0000002800270312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=00D00D6BB76F2C5885CADF9DD6BD013CF82AD4875A0F8D370D36E14E54580103)
2. In the **module.json5** file of the **entry** module in the project, add **metadata**, configure **app_id**, add **requestPermissions**, and configure the following permissions:
  ```
  "module": {
    "name": "entry",
    "type": "entry",
    "description": "xxxx",
    "mainElement": "xxxx",
    "deviceTypes": [
      "phone"
    ],
    "deliveryWithInstall": true,
    "pages": "$profile:main_pages",
    "abilities": [],
    "metadata": [ // Configure the following information:
      {
        "name": "app_id",
        "value": "xxxxxx" // Set it to the app ID obtained in the preceding step.
      }
    ],
     "requestPermissions": [ // Configure permissions.
       {
         "name": "ohos.permission.INTERNET" // Permission to access the Internet.
       },
       {
         "name": "ohos.permission.GET_NETWORK_INFO"  // Permission that allows the app to obtain network information.
       },
       {
         "name": "ohos.permission.SET_NETWORK_INFO" // Permission that allows the app to configure network information.
       },
       {
         "name": "ohos.permission.DISTRIBUTED_DATASYNC", // Permission that allows data exchange among devices.
         "reason": "$string:distributed_permission",
         "usedScene": {
           "abilities": [
             "EntryAbility"
           ],
           "when": "inuse"
         }
       }
     ]
  }
  ```
