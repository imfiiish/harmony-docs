---
title: "Why do the isStatusBarLightIcon and isNavigationBarLightIcon attributes set by calling setWindowSystemBarProperties not take effect?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-195
fileName: faqs-arkui-195
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# Why do the isStatusBarLightIcon and isNavigationBarLightIcon attributes set by calling setWindowSystemBarProperties not take effect?

**Symptom**

The **isStatusBarLightIcon** and **isNavigationBarLightIcon** attributes do not take effect when **setWindowSystemBarProperties** is called.

**Solution**

The **isStatusBarLightIcon** and **isNavigationBarLightIcon** attributes turn the font white when set to **true**. If **statusBarContentColor** is also set in **setWindowSystemBarProperties**, the **isStatusBarLightIcon** attribute does not take effect. Similarly, if **navigationBarContentColor** is set, the **isNavigationBarLightIcon** attribute does not take effect.

**Reference**

[window.setWindowSystemBarProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowsystembarproperties9)
