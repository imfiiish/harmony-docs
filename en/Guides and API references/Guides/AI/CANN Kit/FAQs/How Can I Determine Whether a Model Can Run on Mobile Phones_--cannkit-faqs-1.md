---
title: "How Can I Determine Whether a Model Can Run on Mobile Phones?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-faqs-1
fileName: cannkit-faqs-1
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > FAQs"
updated: "2026-12-02 11:46:39"
---
# How Can I Determine Whether a Model Can Run on Mobile Phones?

Call [HMS_HiAICompatibility_CheckFromFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaicompatibility_checkfromfile) or [HMS_HiAICompatibility_CheckFromBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaicompatibility_checkfrombuffer) and pass the compiled model file or model buffer. If **HIAI_COMPATIBILITY_COMPATIBLE** is returned, the model is compatible with the phone.
