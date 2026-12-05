---
title: "How do I obtain the UIAbility name of the current application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-100
fileName: faqs-ability-100
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:47:01"
---
# How do I obtain the UIAbility name of the current application?

You can use **getBundleInfoForSelf()**, with **bundleFlags** set to at least **GET_BUNDLE_INFO_WITH_HAP_MODULE** and **GET_BUNDLE_INFO_WITH_ABILITY**, of [bundleManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager) to obtain [AbilityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-abilityinfo) of the application. **AbilityInfo** contains information such as the ability name and bundle name of the application.
