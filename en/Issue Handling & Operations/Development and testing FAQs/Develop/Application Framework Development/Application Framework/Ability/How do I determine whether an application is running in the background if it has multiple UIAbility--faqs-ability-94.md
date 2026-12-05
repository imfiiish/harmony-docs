---
title: "How do I determine whether an application is running in the background if it has multiple UIAbility components?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-94
fileName: faqs-ability-94
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:47:01"
---
# How do I determine whether an application is running in the background if it has multiple UIAbility components?

For an application that has multiple UIAbility components, the application is in the background only when all of its UIAbility components are in the background.

You can use the [ApplicationContext.on('abilityLifecycle')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextonabilitylifecycle) API. The first parameter of this API is of the **abilityLifecycle** type, which indicates the lifecycle of UIAbility components in the application. The second parameter is a callback function, which can be used to listen for the switchover between the foreground and background.
