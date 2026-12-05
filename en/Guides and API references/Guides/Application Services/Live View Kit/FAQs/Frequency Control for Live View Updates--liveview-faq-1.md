---
title: "Frequency Control for Live View Updates"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-faq-1
fileName: liveview-faq-1
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > FAQs"
updated: "2026-12-02 11:48:28"
---
# Frequency Control for Live View Updates

For live view updates through Push Kit, a single live view message can be updated for up to 30 times every 5 minutes and 180 times every hour per device in the ride-hailing and live score scenarios. In other scenarios, a single live view message can be updated for up to 10 times every 5 minutes and 60 times every hour on each device. The excess messages will be discarded. For details, please refer to [Message Frequency Control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-msg-freq-control) of Push Kit.

Rate limiting applies to live view creation and updates as follows:

- System-level rate limiting (for all apps): Up to 15 live view creation requests per second and 30 live view update requests per second are allowed. Any excess requests are discarded.
- App-level rate limiting (for a single app): Up to 10 live view creation requests per second and 20 live view update requests per second are allowed. Any excess requests are discarded.
