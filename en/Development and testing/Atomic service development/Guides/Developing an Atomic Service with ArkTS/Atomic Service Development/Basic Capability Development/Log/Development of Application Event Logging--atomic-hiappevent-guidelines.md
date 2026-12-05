---
title: "Development of Application Event Logging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-hiappevent-guidelines
fileName: atomic-hiappevent-guidelines
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Log"
updated: "2026-11-19 02:50:17"
---
# Development of Application Event Logging

The development of application event logging for atomic services is the same as that for applications. For details, see [HiAppEvent Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent).

Among system events, the following events cannot be subscribed to in atomic services: [address sanitizer event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events), [time-consuming launch event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-launch-event), [scrolling frame loss event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-scroll-jank-event), [high CPU load event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-cpu-usage-high-event), and [battery usage statistics event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-battery-usage-event).
