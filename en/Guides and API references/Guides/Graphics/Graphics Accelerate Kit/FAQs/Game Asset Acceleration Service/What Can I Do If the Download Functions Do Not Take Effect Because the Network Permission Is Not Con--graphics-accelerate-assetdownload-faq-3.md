---
title: "What Can I Do If the Download Functions Do Not Take Effect Because the Network Permission Is Not Configured for the Integrated Game Asset Acceleration ExtensionAbility?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-3
fileName: graphics-accelerate-assetdownload-faq-3
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Asset Acceleration Service"
updated: "2026-12-02 11:47:16"
---
# What Can I Do If the Download Functions Do Not Take Effect Because the Network Permission Is Not Configured for the Integrated Game Asset Acceleration ExtensionAbility?

The following error is recorded in logs if the network permission is not configured:

```
ohos.permission.INTERNET check failed
```

You can add the network permission under **requestPermissions** in the **src/main/module.json5** file.

```
{
  "module": {
    // ...
    "requestPermissions": [
      {
        "name": "ohos.permission.INTERNET"
      }
    ]
  }
}
```
