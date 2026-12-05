---
title: "What should I do if the subscriber cannot receive subscribed events when the number of events published by the Common Event Service (CES) reaches the specified value?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faq-basics-service-kit-15
fileName: faq-basics-service-kit-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Basic Functions > Basic Services"
updated: "2026-05-15 01:46:51"
---
# What should I do if the subscriber cannot receive subscribed events when the number of events published by the Common Event Service (CES) reaches the specified value?

When you use **commonEventManager.createSubscriber()** to create a subscriber, save the returned **subscriber** object. After the application transitions to the background, unsaved subscribers are deleted by [full GC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gc-introduction#types-of-hpp-gc) that is triggered if the predicted reclaimable object size exceeds 2 MB. As a result, the subscription is canceled and data cannot be received.

**Reference**

[Subscribing to Common Events in Dynamic Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-subscription)
