---
title: "How do I implement transition animations for the dialog or background mask in NavDestinationMode.DIALOG mode?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-417
fileName: faqs-arkui-417
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I implement transition animations for the dialog or background mask in NavDestinationMode.DIALOG mode?

**Question**

Developers are not satisfied with the default dialog animation or need to customize transition animations.

**Solution**

- You can set the systemTransition property of the NavDestination page to SLIDE_RIGHT or SLIDE_BOTTOM.
- Also, you can set the customTransition property for the NavDestination page to customize the animation.

**Reference**

[Example 2: Setting a Custom Transitions for the NavDestination Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#example-2-setting-a-custom-transitions-for-the-navdestination-component)

[Example 3: Setting System Transition Animations for the NavDestination Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#example-3-setting-system-transition-animations-for-the-navdestination-component)
