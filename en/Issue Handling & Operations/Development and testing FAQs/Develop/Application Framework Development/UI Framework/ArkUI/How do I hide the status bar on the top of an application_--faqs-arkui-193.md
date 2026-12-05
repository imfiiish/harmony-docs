---
title: "How do I hide the status bar on the top of an application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-193
fileName: faqs-arkui-193
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-11-11 07:46:01"
---
# How do I hide the status bar on the top of an application?

Use **setWindowSystemBarEnable** in the **onWindowStageCreate** lifecycle callback of UIAbility.

```
onWindowStageCreate(windowStage: window.WindowStage): void {
  windowStage.getMainWindowSync().setWindowSystemBarEnable([])
  // ...
}
```

**Reference**

[Experiencing the Immersive Window Feature](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/immersive-window-feature)
