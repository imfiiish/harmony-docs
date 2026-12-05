---
title: "Does the HAR support cyclic dependency?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-16
fileName: faqs-package-structure-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:27"
---
# Does the HAR support cyclic dependency?

No. Cyclic dependency is not supported. You can place common parts in a shared package, or [use dynamic imports to decouple dependencies](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dynamic-import#decoupling-dynamic-imports-between-har-modules).
