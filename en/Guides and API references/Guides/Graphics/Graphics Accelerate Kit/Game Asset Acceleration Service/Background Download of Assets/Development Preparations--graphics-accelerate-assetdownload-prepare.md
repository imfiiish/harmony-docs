---
title: "Development Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-prepare
fileName: graphics-accelerate-assetdownload-prepare
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Asset Acceleration Service > Background Download of Assets"
updated: "2026-12-02 11:47:14"
---
# Development Preparations

Complete the basic preparations by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview), and then proceed with the following development preparations.

#### Configuring the Network Permission

Add the network permission under **requestPermissions** in the **src/main/module.json5** file.

```
"requestPermissions": [
  {
    "name": "ohos.permission.INTERNET",
    "usedScene": {
      "abilities": [
        "EntryAbility"
      ],
      "when": "inuse"
    }
  },
  // ...
]
```
