---
title: "What should I do if an error occurs in the HSP dependency check?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-hsp-dependency-check-error
fileName: faqs-hsp-dependency-check-error
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:15"
---
# What should I do if an error occurs in the HSP dependency check?

**Symptom**

During compilation, an error occurs showing that the HSP dependency check fails because of missing files.

**Possible causes**

Asynchronous package splitting requires ASCF runtime 1.0.8 or later. You should modify dependencies in **module.json5**.

**Solution**

Add the following dependency to the **module.json5** file:

```
 "dependencies": [
  {
    "bundleName": "com.huawei.hms.ascfruntime",
    "moduleName": "ascf",
      "versionCode": 10008300
  }
 ],
```
