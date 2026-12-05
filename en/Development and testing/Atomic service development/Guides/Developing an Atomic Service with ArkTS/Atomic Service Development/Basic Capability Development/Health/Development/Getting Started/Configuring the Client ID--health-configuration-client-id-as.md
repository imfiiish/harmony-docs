---
title: "Configuring the Client ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-configuration-client-id-as
fileName: health-configuration-client-id-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health > Development > Getting Started"
updated: "2026-11-19 02:50:32"
---
# Configuring the Client ID

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, find your desired app, and click it to access the **Project settings** page. On the **General information** tab page, find the client ID under **App information**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/_XTXsXYXTceT4WpfTg9Rhg/en-us_image_0000002787027438.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=40D419B3E59B8B3D91754F9849E00428B09C8D8747176BF5C681AF97F4E86EC1)
2. In the module.json5 file of the **entry** module in the project, add the **metadata** section, in which you should set **name** to **client_id** and **value** to the client ID obtained in the previous step.
  ```
  "module": {
    "name": "xxxx",
    "type": "entry",
    "description": "xxxx",
    "mainElement": "xxxx",
    "deviceTypes": [],
    "pages": "xxxx",
    "abilities": [],
    "metadata": [ // Configure the following information:
      {
        "name": "client_id",
        "value": "xxxxxx"
      }
    ]
  }
  ```
