---
title: "How do I configure not to retain mission snapshots in Recents after terminateSelf() is called for a UIAbility?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-4
fileName: faqs-ability-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:48"
---
# How do I configure not to retain mission snapshots in Recents after terminateSelf() is called for a UIAbility?

In HarmonyOS application development, [terminateSelf()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#terminateself-1) of the **UIAbilityContext** class is used to terminate the current UIAbility instance.

If you do not want to retain mission snapshots in Recents after **terminateSelf()** is called, set **removeMissionAfterTerminate** to **true** in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file).

```
{
  "module": {
    // ...
    "abilities": [
      {
        // ...
        "removeMissionAfterTerminate": true,
      }
    ],
    // ...
  }
}
```

- The default value of removeMissionAfterTerminate is false, indicating that mission snapshots are retained in Recents by default.

- When removeMissionAfterTerminate is set to true, the mission snapshots are retained in Recents after terminateSelf() is called.
