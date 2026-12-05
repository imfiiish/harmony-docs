---
title: "Common Event Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-overview
fileName: common-event-overview
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit > Process and Thread Communication > Using Common Events for IPC"
updated: "2026-12-02 11:53:24"
---
# Common Event Overview

Common Event Service (CES) is provided for applications to subscribe to, publish, and unsubscribe from common events.

#### Classification

Common events are classified into system common events and custom common events.

- System common events: common events defined within the CES. Currently, only system applications and system services are allowed to publish them, such as common events for HAP installation, update, and uninstallation. For the currently supported system common events, see System-Defined Common Events.
- Custom common events: customized by applications to implement cross-process event communication.

Common events are also classified into unordered, ordered, and sticky common events.

- Unordered common events: common events that CES forwards regardless of whether subscribers receive the events and when they subscribe to the events.
- Ordered common events: common events that CES forwards based on the subscriber priority. CES preferentially forwards an ordered common event to the subscriber with higher priority, waits until the subscriber receives the event, and then forwards the events to the subscriber with lower priority. Subscribers with the same priority receive common events in a random order.
- Sticky common events: common events that can be sent to a subscriber before or after they initiate a subscription. Only system applications and system services can send sticky common events, which remain in the system after being sent. The sends must first request the ohos.permission.COMMONEVENT_STICKY permission. For details, see Declaring Permissions.

#### Working Principles

Each application can subscribe to common events as required. After your application subscribes to a common event, the system sends it to your application every time the event is published. Such an event may be published by the system, other applications, or your own application.

**Figure 1** Common events

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/wP6HOzN2QEOYOJdi7eHN9A/en-us_image_0000002800109884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=6339A1A3F25B089B3074941D31FDB458980712CBF9D89609A92AE4A013311E8B)

#### Safety Precautions

- For public event publishers: Without restrictions, any application can subscribe to common events and read related information. In this case, sensitive information should not be carried in common events. Restrict the receiving scope of common events through the following manners:
  - Use the subscriberPermissions parameter of CommonEventPublishData to specify the permissions required by the subscriber.
  - Use the bundleName parameter of CommonEventPublishData to specify the bundle name of the subscriber.
- For common event subscribers: After subscribing to custom common events, any application can send potential malicious common events to the subscribers. Restrict the publishing scope of common events through the following manners:
  - Use the publisherPermission parameter of CommonEventSubscribeInfo to specify the permissions required by the publisher.
  - Use the publisherBundleName parameter of CommonEventSubscribeInfo to specify the bundle name of the publisher.
- The name of a custom common event must be globally unique. Otherwise, this common event may conflict with other common events.
