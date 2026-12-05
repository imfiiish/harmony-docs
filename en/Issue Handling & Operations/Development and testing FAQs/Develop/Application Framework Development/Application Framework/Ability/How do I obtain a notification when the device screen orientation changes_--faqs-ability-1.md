---
title: "How do I obtain a notification when the device screen orientation changes?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-1
fileName: faqs-ability-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:47"
---
# How do I obtain a notification when the device screen orientation changes?

You can subscribe to changes of system environment variables in the following ways:

- Using ApplicationContext for subscription
- Using AbilityStage for subscription
- Using UIAbility for subscription
- Using ExtensionAbility for subscription

Use the **onConfigurationUpdate** callback to subscribe to or listen to system environment variable changes (including the language, color mode, and screen orientation).

For details, see [Obtaining/Setting Environment Variables](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/subscribe-system-environment-variable-changes).
