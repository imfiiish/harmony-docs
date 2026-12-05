---
title: "How do I resolve the 'File 'string.json' is missing the required property 'string'.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-147
fileName: faqs-compiling-and-building-147
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "File 'string.json' is missing the required property 'string'." error?

**Symptom**

The "File 'string.json' is missing the required property 'string'." error is reported during compilation.

**Possible Causes**

The **string.json** file of the HSP or HAR on which the HAP module depends does not contain the required **string** property.

**Solution**

Make sure the **string.json** file of the relevant HSP or HAR contains the required **string** property.

**Example**

```
{
  "string": [
    {
      "name": "shared_desc",
      "value": "description"
    }
  ]
}
```
