---
title: "What is the difference between extensionAbilities and requestPermissions in the module.json5 file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-access-control-14
fileName: faqs-access-control-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Application Access Control"
updated: "2026-05-15 01:46:52"
---
# What is the difference between extensionAbilities and requestPermissions in the module.json5 file?

- requestPermissions: a set of permissions that the application needs to request from the system for running correctly. Permissions do not take effect if they are not declared in this method.
- extensionAbilities.permissions: permissions customized by the ExtensionAbility component. These permissions are required when an application needs to access the ExtensionAbility component. This configuration option is used for permission verification only.

**Reference**

[module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file)
