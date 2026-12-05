---
title: "How do I decouple the animation logic from the Navigation component when using customNavContentTransition to customize transition animations?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-432
fileName: faqs-arkui-432
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I decouple the animation logic from the **Navigation** component when using **customNavContentTransition** to customize transition animations?

**Question**

After using Navigation as the routing framework, the redirection between components comes with a slide-in from the right and slide-out to the right animation by default. However, there is no animation for redirection between dialogs and redirection to other pages from within a dialog.

1. If **customNavContentTransition** is used, the default page animation becomes invalid.

2. In the Navigation example, the animations for customNavContentTransition must be associated with parameters in the layout of the target component, which is troublesome and cannot be encapsulated in a unified manner.

Are there any solutions to these two questions?

**Solution**

1. The animation of **customNavContentTransition** is a customized transition effect. If it returns **undefined**, the default transition effect is executed. If the animation needs to be returned based on different conditions, you can use conditions to determine whether to return **undefined** or customized animation.

2. The Navigation transition animation is designed as such. If you think the implementation is too complex, you can consider using **HMRouter**. This framework encapsulates **Navigation**-related capabilities at the bottom layer, helping developers reduce their attention to **Navigation**-related details and improve development efficiency. The global animation method is also encapsulated.

**Reference**

[HMRouter-based Page Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-ui-dev/bpta-hmrouter)

[HMRouter Gitee Repository URL](https://gitcode.com/openharmony-sig/ohrouter)
