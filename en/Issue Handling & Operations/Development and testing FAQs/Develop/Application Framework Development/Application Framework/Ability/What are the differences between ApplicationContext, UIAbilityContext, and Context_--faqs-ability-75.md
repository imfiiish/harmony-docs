---
title: "What are the differences between ApplicationContext, UIAbilityContext, and Context?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-75
fileName: faqs-ability-75
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:58"
---
# What are the differences between ApplicationContext, UIAbilityContext, and Context?

- Both ApplicationContext and UIAbilityContext inherit from the base class Context.They differ in properties and methods.
  ApplicationContext: application-level context, which provides APIs for subscribing to changes of the application component lifecycle, system memory, and system environment. It can be obtained from the UIAbility, ExtensionAbility, and AbilityStage.
- UIAbilityContext: Each UIAbility contains the Context property, which is used to operate application components and obtain their configuration.

**Reference**

[Context (Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage)
