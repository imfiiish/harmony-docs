---
title: "Configuring App Identity Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-config-app-identity-info
fileName: iap-config-app-identity-info
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Preparations"
updated: "2026-12-02 11:48:58"
---
# Configuring App Identity Information

#### bundleName Setting

The value of **bundleName** in the **AppScope/app.json5** file of the project must be the same as the package name specified during [app creation](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#creating-an-application).

Here is a configuration example:

```
{
  "app": {
    "bundleName": "com.huawei.***.***.demo",
  }
}
```

#### Configuring App Identity Information

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, locate your target project, and click the name of the app to access the **Project settings** page. On the **General information** tab page, find the client ID under **App information**.
  - The app ID in the following figure will be used in the request to call APIs of the IAP server.
  - If your app uses compatibleSdkVersion>=14, you do not need to [add a public key fingerprint](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#conditionally-mandatory-adding-a-public-key-fingerprint) or configure app identity information when integrating IAP.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/vUjrAKhwQcqfoAF3UXJtbg/en-us_image_0000002800270332.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=D644875AD0090F6AEB4D18D01E840BF3E35318DB94E030A6BE0AC80609F808AD)
2. Add the **client_id** attribute configuration to the **module** block in the **entry/src/main/module.json5** file under the project to authenticate the app identity for IAP Kit API calls.
  ```
  {
    "module":{
      "type": "***",
      "name": "***",
      "description": "***",
      "mainElement": "***",
      "deviceTypes": [***],
      "metadata": [
        {
          "name": "client_id",
          "value": "***"
        }
      ]
    }
  }
  ```
