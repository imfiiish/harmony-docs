---
title: "Push Updates for ArkTS Widgets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-update-by-push
fileName: arkts-ui-widget-update-by-push
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development > ArkTS Widget Update"
updated: "2026-12-02 11:51:53"
---
# Push Updates for ArkTS Widgets

Push updates for widgets provide a mechanism for remotely refreshing service widget data through Push Kit. With this mechanism, an app server can send messages to user devices through Push Kit to directly update widget content, without requiring users to open the app or relying on periodic updates. For details about the push update process for widgets, see [Pushing a Widget Update Message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-form-update)

#### Constraints

Push Kit imposes a daily limit on the number of push messages based on the app category, as shown in the following table. If the number of push requests exceeds the limit for the corresponding category, the system automatically blocks and rejects the requests.

| Category | Scope | Typical Use Cases | Daily Push Limit |
| --- | --- | --- | --- |
| Social & communication | Widgets for social features | 1. New messages or notifications from social platforms (interactive features) 2. New email notifications | 50 |
| Video & live streaming | Widgets for video and live streaming features | 1. Platform notifications 2. Notifications when a followed streamer starts a live stream | 30 |
| Lifestyle | Widgets for healthcare, fitness & health, lifestyle services, and food-related features | 1. Step count updates 2. Queue status updates 3. Express delivery and food delivery updates: 1) Notifications when a delivery is about to arrive 2) Updates to pending tasks or item sales for Xianyu sellers 3) Food delivery status updates | 50 |
| Automotive | Widgets for automotive features | Charging or power consumption updates: 1. Status updates when charging starts or ends 2. Status updates when the battery level reaches specified percentages | 150 |
| Utilities | Widgets for utility and productivity features | Time-sensitive reminders that are updated over time: 1. Calendar event reminders 2. Updates to time-sensitive pending tasks | 50 |
| Finance | Widgets for travel-related financial services | Real-time market fluctuation updates | 150 |
| Travel & navigation | Widgets for travel and navigation features | 1. Timely updates on bus arrival information 2. Updates on information related to the journey home | 200 |
| Other | Widgets that do not fall into any of the preceding categories | - | 5 |
