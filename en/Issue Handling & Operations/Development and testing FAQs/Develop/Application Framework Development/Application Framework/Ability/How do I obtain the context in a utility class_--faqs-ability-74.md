---
title: "How do I obtain the context in a utility class?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-74
fileName: faqs-ability-74
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:58"
---
# How do I obtain the context in a utility class?

The context cannot be directly obtained from a utility class. You can obtain the context from an EntryAbility, save it to an AppStorage, and then use the AppStorage to obtain the context from the utility class.

**Reference**

[AppStorage: Storing Application-wide UI State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage)
