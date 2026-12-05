---
title: "Unsupported Shared Data Type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-faq-2
fileName: share-faq-2
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > FAQs"
updated: "2026-12-02 11:48:48"
---
# Unsupported Shared Data Type

**Symptom:**

1. Data is discarded during sharing, or a message is displayed indicating invalid data type.
2. The file is of an unknown type and cannot be shared to other apps.

**Possible causes:**

1. Mixed file and plain text sharing is not supported; multiple plain text records cannot be shared at the same time.
2. The file type is not preset and does not match any target apps.

**Solution:**

1. Modify the shared content to meet the requirements.
2. For a common data type, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/) to add it to the preset data types. For a user-defined data type, [customize the UTD](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uniform-data-type-descriptors#custom-utds) to register the data type.
