---
title: "Configuring an App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-config-app
fileName: store-iap-config-app
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service > Enabling the Digital Product Service"
updated: "2026-12-02 11:49:28"
---
# Configuring an App

Before integrating the digital product service, you need to configure **bundleName** and the identity information of your app.

#### Configuring bundleName

The value of **bundleName** in the **AppScope/app.json5** file of your project must be the same as the package name specified during [app creation](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#creating-an-application) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).

Here is a configuration example:

```
{
  "app": {
    // Set bundleName to the package name specified during app creation in AppGallery Connect.
    "bundleName": "com.example.appgallery.kit.demo",
    // ...
  }
}
```

#### Configuring App Identity Information

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, locate your target project, and click the name of the app to access the **Project settings** page. On the **General information** tab page, find the client ID under **App information**.
  - The app ID in the following figure can be used for server-side API calls.
  - If **compatibleSdkVersion** of your app is 14 or later, the tasks of [adding a public key fingerprint](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#conditionally-mandatory-adding-a-public-key-fingerprint) and configuring app identity information are not required for IAP Kit integration.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/19piApocTs-kbDRQnHNkGA/en-us_image_0000002828550179.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CDAD9BA74D65B1C8AA4D0C4F105D169C0C291238D53DC172DFC2252DB67DEE8)
2. Add the **client_id** attribute to the **module** block in the **entry/src/main/module.json5** file of the project to authenticate the app identity for APIs of the digital product service.
  ```
  {
    "module": {
      "name": "entry",
      "type": "entry",
      "description": "$string:module_desc",
      "mainElement": "EntryAbility",
      "deviceTypes": [
        "phone",
        "tablet",
        "2in1",
        "tv",
        "car"
      ],
      // ...
      "metadata": [
        // ...
        {
          "name": "client_id",
          "value": "***"
        }
      ]
    }
  }
  ```
