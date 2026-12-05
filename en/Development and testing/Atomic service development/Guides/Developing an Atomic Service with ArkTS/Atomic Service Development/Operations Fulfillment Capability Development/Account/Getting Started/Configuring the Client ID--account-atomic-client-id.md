---
title: "Configuring the Client ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id
fileName: account-atomic-client-id
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Getting Started"
updated: "2026-11-19 02:50:28"
---
# Configuring the Client ID

#### Obtaining the Client ID and App ID

In AppGallery Connect, go to [Apps and atomic services](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myApp), and select the atomic service for which you want to request a scope. In the navigation pane on the left, choose **Basic services > Project settings**. On the displayed **General information** tab page, obtain the client ID and app ID of the atomic service in the **App information** area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/kuNFI10SQzy5SBVHoTYK6Q/en-us_image_0000002816146929.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=828D758C04E683C6F7BDDA3AC5B11C2250CF17CFEBDFB05255F05DE32B036CA8)

#### Checking the Necessity of Client ID Configuration

If the client ID and app ID obtained in the previous section are the same, it is unnecessary to configure the client ID. Otherwise, you need to configure the client ID as instructed in the next section.

#### Configuring the Client ID

In the **module.json5** file of the **entry** module in the project, add the **metadata** section. Set **name** to **client_id** and **value** to the client ID obtained in the previous section.

1. If the project has multiple modules, configure the client ID of your atomic service in the **module.json5** file in the module whose **type** is **entry**.
2. Ensure that the obtained client ID is the client ID of your **atomic service**. Using the project's client ID by mistake will result in API call errors.

```
"module": {
  "name": "<name>",
  "type": "entry",
  "description": "<description>",
  "mainElement": "<mainElement>",
  "deviceTypes": [],
  "pages": "<pages>",
  "abilities": [],
  "metadata": [ // The configuration is as follows.
    {
      "name": "client_id",
      "value": "xxxxx" // Assign the previously obtained client ID to the value field. Make sure not to set value using any other method.
    }
  ]
 }
```
