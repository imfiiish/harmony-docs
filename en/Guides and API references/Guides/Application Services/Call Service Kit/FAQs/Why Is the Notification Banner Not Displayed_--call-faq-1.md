---
title: "Why Is the Notification Banner Not Displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/call-faq-1
fileName: call-faq-1
lang: en
section: "Guides and API references > Guides > Application Services > Call Service Kit > FAQs"
updated: "2026-12-02 11:48:27"
---
# Why Is the Notification Banner Not Displayed?

**Problem**

The [voipCall.reportIncomingCall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall#voipcallreportincomingcall) API is called to report an incoming call, but the notification banner is not displayed.

**Solution**

1. Check whether the app has been granted the [notification permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-enable).
2. Check whether **UIAbility** is inherited. If so, call [pushService.receiveMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-pushservice#pushservicereceivemessage) to receive the incoming call notification message, and after this message is received, call the reporting API.
3. Check whether **callId** obtained from the incoming call information is the same as that reported to Call Service Kit.
4. Check whether the constructed **callInfo** contains any incorrect parameter. For details, please refer to [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/incoming-calls#development-procedure).
5. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.
