---
title: "How do I redirect to a specific page by tapping a service widget?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-form-1
fileName: faqs-form-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Form"
updated: "2026-05-15 01:46:47"
---
# How do I redirect to a specific page by tapping a service widget?

Configure a widget event and specify the target UIAbility for redirection.

- If the application is not in the background, call loadContent in the onWindowStageCreate() callback of the target UIAbility to load the specified page.
- Otherwise, call loadContent in the onNewWant() callback of the target UIAbility to load the specified page.

**Reference**

[Starting a Specified Page of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-intra-device-interaction#starting-a-specified-page-of-uiability)
