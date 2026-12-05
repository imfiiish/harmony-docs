---
title: "Can Emitter register multiple callbacks using on() for multiple times when the eventId is the same?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faq-basics-service-kit-7
fileName: faq-basics-service-kit-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Basic Functions > Basic Services"
updated: "2026-05-15 01:46:48"
---
# Can Emitter register multiple callbacks using on() for multiple times when the eventId is the same?

**Answer**

When callbacks with the same **eventId** are registered for multiple times, if the associated callback objects are the same, only the first registered object is returned; if the associated callback objects are different, multiple registered objects are returned. The callback sequence is determined by **on()**. When use **off()** to unregister the callbacks, the **eventId** must match the callback object, otherwise, the operation fails.

**Reference**

[events.emitter (Emitter)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter)
