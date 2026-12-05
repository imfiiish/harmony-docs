---
title: "Configuring the Client ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-configuration-client-id
fileName: health-configuration-client-id
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > Getting Started"
updated: "2026-12-02 11:48:50"
---
# Configuring the Client ID

1. Sign in to AppGallery Connect, choose **Development and services**, find your desired app, and click it to access the **Project settings** page. On the **General information** tab page, find the client ID under **App information**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/fkWdGOEJTjeTbw6zwhqy_w/en-us_image_0000002800110388.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=B317E8524822792186E030AFED862CE414382C682097A4E0769E8798B37A5592)
2. In the **module.json5** file of the **entry** module in the project, add the **metadata** section, in which you should set **name** to **client_id** and **value** to the client ID obtained in the previous step.
  ```
  "module": {
    "name": "xxxx",
    "type": "entry",
    "description": "xxxx",
    "mainElement": "xxxx",
    "deviceTypes": [],
    "pages": "xxxx",
    "abilities": [],
    "metadata": [
      {
        "name": "client_id",
        "value": "xxxxxx"
      }
    ]
  }
  ```
