---
title: "How do I generate a UUID string?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-20
fileName: faqs-arkts-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:51"
---
# How do I generate a UUID string?

You can use **generateRandomUUID** in the **util** class to generate a UUID of the string type.

```
let uuid = util.generateRandomUUID(true);
console.info("RFC 4122 Version 4 UUID:" + uuid); // Output randomly generated UUID
```

**Reference**

[util.generateRandomUUID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-util#utilgeneraterandomuuid9)
