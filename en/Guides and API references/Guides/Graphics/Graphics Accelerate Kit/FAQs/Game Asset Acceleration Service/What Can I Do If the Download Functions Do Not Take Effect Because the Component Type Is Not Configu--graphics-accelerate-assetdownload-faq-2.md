---
title: "What Can I Do If the Download Functions Do Not Take Effect Because the Component Type Is Not Configured for the Integrated Game Asset Acceleration ExtensionAbility?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-2
fileName: graphics-accelerate-assetdownload-faq-2
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Asset Acceleration Service"
updated: "2026-12-02 11:47:15"
---
# What Can I Do If the Download Functions Do Not Take Effect Because the Component Type Is Not Configured for the Integrated Game Asset Acceleration ExtensionAbility?

The following error is recorded in logs if the component type is not configured for the game asset acceleration ExtensionAbility:

```
bundle[xxx] do not have Asset Acceleration Extension Ability.
```

You can add information about the asset acceleration ExtensionAbility under **extensionAbilities** in the **src/main/module.json5** file.

```
"extensionAbilities": [
  {
    "name": "AssetAccelExtAbility", // Name of the asset acceleration ExtensionAbility component.
    "srcEntry": "./ets/extensionability/AssetAccelExtAbility.ets", // Code path of the asset acceleration ExtensionAbility component.
    "type": "assetAcceleration"
  }
]
```
