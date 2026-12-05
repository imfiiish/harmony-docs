---
title: "How Do I Determine Whether Scanning is Canceled on the Default Scanning UI?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-12
fileName: scan-faq-12
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:48"
---
# How Do I Determine Whether Scanning is Canceled on the Default Scanning UI?

**Problem**

How do I implement the logic to determine whether scanning has been canceled on the default scanning UI?

**Solution**

If the default scanning UI is opened but scanning is directly canceled, you can determine whether scanning is canceled based on the [1000500002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scan#section1000500002-scanning-canceled-by-user) error returned in the callback and then implement relevant logic.
