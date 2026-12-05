---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/development-preparation
fileName: development-preparation
lang: en
section: "Guides and API references > Guides > Application Services > Ads Kit"
updated: "2026-12-02 11:48:16"
---
# Preparations

#### Requesting Permissions

Before using capabilities of Ads Kit, check whether your app has obtained corresponding permissions. If not, you need to declare these permissions.

Specifically, Ads Kit requires the following permissions:

- **ohos.permission.INTERNET**: used to request and display ads, and report bidding results.
- **ohos.permission.APP_TRACKING_CONSENT**: used to obtain the OAID.

Configure the required permissions in the **module.json5** file of the module. The activity tracking permission [ohos.permission.APP_TRACKING_CONSENT](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionapp_tracking_consent) is a **user_grant** permission, and **reason** and **abilities** are mandatory. For details about the configuration method, please refer to the [requestPermissions description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions#declaring-permissions-in-the-configuration-file).

The sample code is as follows:

```
{
  "module": {
    "requestPermissions": [
      {
        "name": "ohos.permission.APP_TRACKING_CONSENT",
        "reason": "$string:reason",
        "usedScene": {
          "abilities": [
            "EntryAbility"
          ],
          "when": "inuse"
        }
      },
      {
        "name": "ohos.permission.INTERNET"
      }
    ]
  }
}
```
