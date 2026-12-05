---
title: "After emitter.off is called to unsubscribe from an event, will all pages that have subscribed to the event no longer receive it?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-notification-kit-9
fileName: faqs-notification-kit-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Service Development > Notification Kit"
updated: "2026-05-15 01:46:23"
---
# After **emitter.off** is called to unsubscribe from an event, will all pages that have subscribed to the event no longer receive it?

Yes. After **emitter.off** is called to unsubscribe from an event, all pages that have subscribed to the event will no longer receive the event.

The code snippet is as follows:

```
emitter.off(1);
```

**Reference**

[emitter.off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter#emitteroff)
