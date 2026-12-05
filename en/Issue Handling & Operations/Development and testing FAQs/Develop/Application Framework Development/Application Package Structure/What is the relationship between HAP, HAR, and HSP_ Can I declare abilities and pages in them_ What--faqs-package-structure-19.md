---
title: "What is the relationship between HAP, HAR, and HSP? Can I declare abilities and pages in them? What are the recommended use scenarios for each of them?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-19
fileName: faqs-package-structure-19
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:29"
---
# What is the relationship between HAP, HAR, and HSP? Can I declare abilities and pages in them? What are the recommended use scenarios for each of them?

**Harmony Ability Package (HAP): basic unit for installing and running applications**. It supports declarations of the **abilities** tag, **extensionAbilities** tag, and pages in the configuration file.

Use scenarios:

- Entry HAP: main module of an application, which implements the application's entry screen, entry icon, or headline feature.
- Feature HAP: dynamic feature module of an application, which extends the application functionality.

**Harmony Archive (HAR): static shared package**. For compile-time reuse, it does not support declarations of the **abilities** tag, **extensionAbilities** tag, or pages in the configuration file. It provides navigation through the use of the **Navigation** component.

Use scenarios:

- As a second-party library for internal applications, by being published to an ohpm private repository.
- As a third-party library for external applications, by being published to the OpenHarmony Third-Party Library Repository.

**Harmony Shared Package (HSP): dynamic shared package**. For runtime reuse, it supports declarations of pages in the configuration file, but not declarations of the **abilities** tag or **extensionAbilities** tag.

Use scenarios:

- Storing code and resource files shared by multiple modules
- Preloading sub-packages of atomic services

**Reference**

[Application Package Structure in Stage Model](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/application-package-structure-stage)
