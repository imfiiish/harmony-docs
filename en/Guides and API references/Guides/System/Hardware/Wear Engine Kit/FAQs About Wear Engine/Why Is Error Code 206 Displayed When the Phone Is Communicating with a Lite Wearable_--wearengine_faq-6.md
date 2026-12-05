---
title: "Why Is Error Code 206 Displayed When the Phone Is Communicating with a Lite Wearable?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wearengine_faq-6
fileName: wearengine_faq-6
lang: en
section: "Guides and API references > Guides > System > Hardware > Wear Engine Kit > FAQs About Wear Engine"
updated: "2026-12-02 11:53:20"
---
# Why Is Error Code 206 Displayed When the Phone Is Communicating with a Lite Wearable?

- The bundle name or certificate fingerprint of the phone app does not match that of the lite wearable app.
  - For the lite wearable app: Add the bundle name and fingerprint information to the trustlist.
  - For the phone app: Ensure that the bundle name and fingerprint information of the lite wearable app have been correctly configured.
- The lite wearable app is not running in the foreground.
- No message receiver has been registered for the lite wearable app or the phone app.
- The message sent is empty.
- Bluetooth is not connected.
