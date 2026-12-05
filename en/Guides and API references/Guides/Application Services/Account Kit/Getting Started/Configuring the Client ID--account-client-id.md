---
title: "Configuring the Client ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id
fileName: account-client-id
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Getting Started"
updated: "2026-12-02 11:48:48"
---
# Configuring the Client ID

#### Obtaining the Client ID and App ID

Sign in to AppGallery Connect, go to [Development and services](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myProject), select the desired project and app, and find the client ID and app ID of the app in the **App information** area on the **General information** tab page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/2PUZ5y9XQRqenWV0BjsYTA/en-us_image_0000002800110258.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED971B56767280FD39FC1ECA73F18AD37869E2736F94F369AE7C56D612DC570F)

#### Checking the Necessity of Client ID Configuration

If the client ID and app ID obtained in the previous section are the same, it is unnecessary to configure the client ID. Otherwise, you need to configure the client ID as instructed in the next section.

#### Configuring the Client ID

In the **module.json5** file of the **entry** module in the project, add the **metadata** section. Set **name** to **client_id** and **value** to the client ID obtained in the previous section.

1. If the project has multiple modules, configure the client ID of your app in the **module.json5** file in the module whose **type** is **entry**.
2. Ensure that the obtained client ID is the client ID of your **app**. Using the project's client ID by mistake will result in API call errors.

```
"module": {
  "name": "entry",
  "type": "entry",
  "description": "<description>",
  "mainElement": "<mainElement>",
  "deviceTypes": [
  ],
  // ...
  "pages": "$profile:main_pages",
  // ...
  "metadata": [
    // The configuration is as follows:
    // ...
    {
      "name": "client_id",
      // Assign the client ID obtained in the previous section to the value field. Make sure not to set value using any other method.
      "value": "xxxxx"
    }
  ]
}
```
