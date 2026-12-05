---
title: "How do I distinguish between the two scenarios of onPageHide: when the application is switched to the background and when a new page is opened?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-429
fileName: faqs-arkui-429
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I distinguish between the two scenarios of onPageHide: when the application is switched to the background and when a new page is opened?

**Question**

How do I determine whether the **onPageHide** of the current page is caused by the user manually hiding the application process to the home screen, or by the user opening a new page that covers the current entry page?

**Solution**

The [onBackground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onbackground) lifecycle callback of the UIAbility component is triggered when the application is switched to the background, but not triggered when a new page is opened. You can call the **getAbilityState()** method of **UIAbilityContext** in the **onPageHide** callback of the **Page** component and combine it with the **onBackground** triggering status to determine the scenario.
