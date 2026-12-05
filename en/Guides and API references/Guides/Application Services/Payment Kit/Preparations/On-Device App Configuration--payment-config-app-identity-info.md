---
title: "On-Device App Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-config-app-identity-info
fileName: payment-config-app-identity-info
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Preparations"
updated: "2026-12-02 11:49:16"
---
# On-Device App Configuration

You can download and refer to the [sample code for the client](https://gitcode.com/HarmonyOS_Samples/payment-kit-sample-code-clientdemo-arkts) to quickly set up the environment for developing the merchant on-device app.

After downloading the sample code or creating an on-device app, you need to complete the following configurations:

- Configuring bundleName
- Configuring app attributes

#### Configuring bundleName

The value of **bundleName** in the **AppScope/app.json5** file of the HarmonyOS app or atomic service must be the same as the package name set when you [create an app](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).

Here is a configuration example:

```
{
  "app": {
    "bundleName": "com.huawei.******.******.demo",
  }
}
```

#### Configuring app attributes

Add **client_id** and **app_id** configurations to the **metadata** node under **module** in the **entry/src/main/module.json5** file of the HarmonyOS app or atomic service.

Here is a configuration example:

```
{
    "module": {
        "metadata": [
            {
                "name": "app_id",
                "value": "..."
            },
            {
                "name": "client_id",
                "value": "..."
            },
        ]
    }
}
```

- The value of **app_id** is the app ID, as shown in mark 1 in the following figure. (To obtain the app ID, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, find the desired project in the project list, and obtain the app ID in the **App information** area on the **Project settings** > **General information** page.)
- The value of **client_id** is the OAuth 2.0 client ID, as shown in mark 2 in the following figure. (To obtain the client ID, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, find the desired project in the project list, and obtain the **OAuth 2.0 client ID** > **Client ID** in the **App information** area on the **Project settings** > **General information** page.)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/oo_65agwQauI1iBfJtOReQ/en-us_image_0000002800270492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DC7380ACD657971E6262F8EF73290214274A10784C78DCA49D21C570DB2FFAE)
