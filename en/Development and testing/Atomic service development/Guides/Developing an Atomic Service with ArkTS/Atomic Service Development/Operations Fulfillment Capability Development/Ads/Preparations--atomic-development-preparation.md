---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-development-preparation
fileName: atomic-development-preparation
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Ads"
updated: "2026-11-19 02:50:19"
---
# Preparations

#### Requesting Permissions

Before using capabilities of Ads Kit, check whether your atomic service has obtained corresponding permissions. If not, you need to declare these permissions.

Specifically, Ads Kit requires the following permissions:

- ohos.permission.INTERNET: used to request and display ads, and report bidding results.

Add the required permission to **module.json5** of the module. The sample code is as follows:

```
{
  "module": {
    "requestPermissions": [
      {
        "name": "ohos.permission.INTERNET"
      }
    ]
  }
}
```
