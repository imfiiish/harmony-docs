---
title: "Does a crash of an ExtensionAbility process cause a crash of the main process?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-32
fileName: faqs-ability-32
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:52"
---
# Does a crash of an ExtensionAbility process cause a crash of the main process?

The breakdown of a child process does not directly cause the main process to crash. However, if such a breakdown causes the main process to throw an exception that is not captured by the application when a specific function is used, the main process crashes.
