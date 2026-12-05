---
title: "Is there a limit on the number of HSPs that can be referenced in a HAP?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-36
fileName: faqs-package-structure-36
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:35"
---
# Is there a limit on the number of HSPs that can be referenced in a HAP?

Currently, there is no specific limit.

However, because each loaded [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp) consumes system resources, having too many HSPs can impact the performance of your application.

If your application requires a large number of HSPs, you are advised to use a single [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) with multiple [HARs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package), and use HSPs in scenarios where dynamic loading is needed.
