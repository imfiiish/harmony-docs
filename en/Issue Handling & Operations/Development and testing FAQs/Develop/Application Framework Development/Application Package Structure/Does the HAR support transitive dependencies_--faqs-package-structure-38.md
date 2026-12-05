---
title: "Does the HAR support transitive dependencies?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-38
fileName: faqs-package-structure-38
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:35"
---
# Does the HAR support transitive dependencies?

**Question**

Assume that there are three HARs: A, B, and C. A depends on B, and B depends on C. Can A directly access or reference resources from C?

**Answer**

Transitive dependencies are not supported in HARs. Therefore, A cannot directly reference resources from C. To access or reference any of resources from C, A must explicitly declare a dependency on C.
