---
title: "Configuring the Client ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/configuration_client_id
fileName: configuration_client_id
lang: en
section: "Guides and API references > Guides > System > Hardware > Wear Engine Kit > Phone-Side App Development > Getting Started"
updated: "2026-12-02 11:53:27"
---
# Configuring the Client ID

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, find your desired app, and click it to access the **Project settings** page. On the **General information** tab page, find the client ID under **App information**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/cwhwAHBuRoedW-x6QcwoHg/en-us_image_0000002800269868.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A331D3D8EF0C4295598FE02170FB163E969CD93CF080022FFCD6C0C8F47FB6C)
2. In the **module.json5** file of the **entry** module in the project, add the **metadata** section, in which you should set **name** to **client_id** and **value** to the client ID obtained in the previous step.
  ```
  {
    "module": {
      "name": "xxxx",
      "type": "entry",
      "description": "xxxx",
      "mainElement": "xxxx",
      "deviceTypes": [],
      "pages": "xxxx",
      "abilities": [],
      "metadata": [
        // Configure the following information:
        {
          "name": "client_id",
          "value": "xxxxxx"
        }
      ]
    }
  }
  ```
