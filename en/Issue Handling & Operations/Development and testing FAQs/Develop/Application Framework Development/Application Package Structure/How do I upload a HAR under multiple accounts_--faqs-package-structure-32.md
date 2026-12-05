---
title: "How do I upload a HAR under multiple accounts?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-32
fileName: faqs-package-structure-32
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:34"
---
# How do I upload a HAR under multiple accounts?

It is recommended that a HAR be uploaded by its original author. If you want to allow multiple accounts to upload a newly created package, configure the **name** field in the module-level **oh-package.json5** file with a value of the <@group>/<package> type, such as **"@hw-one/hhshs"**. Then, create an organization in the repository and add users to that organization for upload access.
