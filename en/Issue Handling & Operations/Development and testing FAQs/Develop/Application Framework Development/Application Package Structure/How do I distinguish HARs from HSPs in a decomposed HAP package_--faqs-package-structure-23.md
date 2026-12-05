---
title: "How do I distinguish HARs from HSPs in a decomposed HAP package?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-23
fileName: faqs-package-structure-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:31"
---
# How do I distinguish HARs from HSPs in a decomposed HAP package?

After a HAP is unpacked, the HSP modules are listed under **dependencies** in the **module.json** file, but HAR modules are not listed, because they are already compiled into the HAP during the build process. During installation, HSPs are deployed as separate packages, parallel to HAPs in the .app file structure.

**Reference**

[HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package), [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package), [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp)
