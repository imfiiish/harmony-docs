---
title: "How do I implement automatic screen rotation for applications?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-374
fileName: faqs-arkui-374
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I implement automatic screen rotation for applications?

1. Add "orientation": "auto_rotation" to the module.json5 file.
  Refer to the code snippet below.
  ```
  "abilities": [
    {
      "name": "EntryAbility",
      "srcEntry": "./ets/entryability/EntryAbility.ets",
      "description": "$string:EntryAbility_desc",
      "icon": "$media:icon",
      "label": "$string:EntryAbility_label",
      "startWindowIcon": "$media:startIcon",
      "startWindowBackground": "$color:start_window_background",
      "exported": true,
      "skills": [
        // ...
      ],
      "orientation": "auto_rotation", // Rotate with the sensor
    }
  ],
  ```
2. Enable the automatic rotation feature of the phone. The procedure is as follows: Swipe down from top to access Control Panel, and disable Orientation lock.

**Reference**

[abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities)
