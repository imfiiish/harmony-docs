---
title: "Cross-Device Notification Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-distributed-overview
fileName: notification-distributed-overview
lang: en
section: "Guides and API references > Guides > Application Services > Notification Kit > Cross-Device Notification"
updated: "2026-12-02 11:48:34"
---
# Cross-Device Notification Overview

[Cross-device collaboration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#cross-device-collaboration) notifications aim to use the phone as the center to implement collaborative interaction of notification messages with other devices such as watches. Typical scenarios are as follows:

- Clearing Repeated Notifications Across Devices: Clear repeated notifications published across devices and by the local device to prevent multiple notifications from disturbing users.

#### Constraints

- Devices supported for cross-device collaboration: Starting from API version 18, notification message collaboration between phones and wearables is supported. Starting from API version 20, notification message collaboration between phones and tablets/PCs/2-in-1 devices is supported.
- Notification slot types supported for cross-device notification:
  - Wearable: social communication notifications with quick reply (SOCIAL_COMMUNICATION) and LIVE_VIEW.
  - Tablet: SOCIAL_COMMUNICATION, SERVICE_INFORMATION, LIVE_VIEW, and CUSTOMER_SERVICE.
  - PC/2-in-1 device: SOCIAL_COMMUNICATION, SERVICE_INFORMATION, and CUSTOMER_SERVICE.

#### Working Principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/AxTqZWefSc67AdQWARGeKw/en-us_image_0000002828550433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=684AAF9B6D050C0253CB1227B4B906FCABE00C9A287BE5BD1ADDDBE48C332855)
