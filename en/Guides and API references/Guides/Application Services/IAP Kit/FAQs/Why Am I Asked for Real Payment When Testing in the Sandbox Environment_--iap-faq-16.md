---
title: "Why Am I Asked for Real Payment When Testing in the Sandbox Environment?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-faq-16
fileName: iap-faq-16
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > FAQs"
updated: "2026-12-02 11:49:21"
---
# Why Am I Asked for Real Payment When Testing in the Sandbox Environment?

This could be due to the process cache not being cleared after your app switches from a debug version to a release version. To ensure that the process cache can be cleared after your app switches from a debug version to a release version, try locking the device's screen for 5 minutes or restarting the device.
