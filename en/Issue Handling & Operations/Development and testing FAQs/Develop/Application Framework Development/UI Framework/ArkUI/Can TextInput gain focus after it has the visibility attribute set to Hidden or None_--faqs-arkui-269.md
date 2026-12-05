---
title: "Can TextInput gain focus after it has the visibility attribute set to Hidden or None?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-269
fileName: faqs-arkui-269
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# Can TextInput gain focus after it has the visibility attribute set to Hidden or None?

No. With the **visibility** attribute set to **Hidden**, the component still occupies the layout space but disappears from the page, so it cannot gain focus. To allow the component to gain focus without changing the layout, set the **opacity** attribute to **0**.
