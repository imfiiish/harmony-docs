---
title: "How Does My App Client Receive and Display Messages While Running in the Background?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-faq-9
fileName: push-faq-9
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > FAQs"
updated: "2026-12-02 11:49:20"
---
# How Does My App Client Receive and Display Messages While Running in the Background?

An app client can receive and display messages only in the following scenario when it is running in the background:

- Your app server requests to push text-to-speech messages (with push-type set to 2) to implement capabilities such as voice broadcast. For details about how in-app messages are received on the client side in this scenario, please refer to the API call example of RemoteNotificationExtensionAbility.

If your app content updates are not frequent, your app server can push **background messages** (with **push-type** set to **6**). These messages operate discreetly, without the usual notifications, ringtones, or app badge number changes. If [proxyData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#backgroundpayload-background-message) is set to **ENABLE** when you push such messages, Push Kit will write them to the database and your app process will not be started.
