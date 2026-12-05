---
title: "How do I convert an HSP into a HAR?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-49
fileName: faqs-package-structure-49
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:36"
---
# How do I convert an HSP into a HAR?

**Solution**

1. In the **module.json5** file of the HSP, change **"type": "shared"** to **"type": "har"** and delete the **deliveryWithInstall** and **pages** fields.

2. In the **oh-package.json5** file of the HSP, delete the **packageType** field.

3. Remove the pages from the HSP. If you want to use them as pages, change them to use named routing.

4. Find the **hvigorfile.ts** file in the HSP directory and change **hspTasks** to **harTasks**.

5. Compile the module.

If any other errors occur during compilation, follow the error messages to locate and fix the corresponding issues.
