---
title: "Can I instrument ArkUI components such as pages?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-378
fileName: faqs-arkui-378
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# Can I instrument ArkUI components such as pages?

ArkUI-related APIs are converted during compilation. The objects or methods used in the developing state may not exist at runtime. Since ArkUI components are converted into different forms during compilation, the original declaration cannot be located during running. Therefore, the instrumentation and replacement APIs provided by the **Aspect** class are not applicable to ArkUI components.
