---
title: "Getting Started"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/weather-service-preparations
fileName: weather-service-preparations
lang: en
section: "Guides and API references > Guides > Application Services > Weather Service Kit"
updated: "2026-12-02 11:48:16"
---
# Getting Started

Before reading this section, complete the basic preparations and fingerprint configuration by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview).

#### Enabling Weather Service Kit

Weather Service Kit is currently available only to system apps and cannot be accessed by external apps.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/).
2. Click **Development and services**, find your project, and click the HarmonyOS app you created.
3. Select Weather Service Kit on the **Manage open capabilities** tab page, and click **Save**.

#### Requesting Permissions

Before using Weather Service Kit capabilities, declare the required permission in the **module.json5** configuration file of your app. Specifically, Weather Service Kit requires the following permission:

- ohos.permission.INTERNET: used to request weather data.

```
{
  "module": {
    // ...
    "requestPermissions": [
      {
        "name": "ohos.permission.INTERNET",
        // ...
      },
      // ...
    ]
  }
}
```

#### Configuring the Profile

During API calling, Weather Service Kit will authenticate your profile. Therefore, after enabling Weather Service Kit, you need to apply for and configure the signing information in accordance with the instructions in [Configuring Signing Information](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#configuring-signing-information).

#### (Optional) Applying for Location Permissions

To obtain the weather data based on a user's current location, you need to call Location Kit to get the latitude and longitude information first. For details, please refer to [Applying for Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#applying-for-permissions).
