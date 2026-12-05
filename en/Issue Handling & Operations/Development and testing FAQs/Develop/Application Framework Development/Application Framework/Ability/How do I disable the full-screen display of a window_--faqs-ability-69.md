---
title: "How do I disable the full-screen display of a window?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-69
fileName: faqs-ability-69
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:57"
---
# How do I disable the full-screen display of a window?

Set the **supportWindowMode** field under **abilities** in the **module.json5** file to specify the display mode of the window.

**fullscreen** means full-screen display, **split** means split-screen display, and **floating** means window-based display.

Refer to the code snippet below.

```
"abilities": [
  {
    "name": "EntryAbility",
    "srcEntry": "./ets/entryability/EntryAbility.ets",
    "description": "$string:EntryAbility_desc",
    "icon": "$media:icon",
    "label": "$string:EntryAbility_label",
    "startWindowIcon": "$media:icon",
    "startWindowBackground": "$color:start_window_background",
    "exported": true,
    "supportWindowMode": ["split", "floating"],
    "skills": [
      {
        "entities": [
          "entity.system.home"
        ],
        "actions": [
          "ohos.want.action.home"
        ]
      }
    ]
  }
],
```

**Reference**

[abilities](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#abilities)
