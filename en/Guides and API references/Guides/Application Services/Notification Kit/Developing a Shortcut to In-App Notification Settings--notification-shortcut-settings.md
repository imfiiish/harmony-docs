---
title: "Developing a Shortcut to In-App Notification Settings"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-shortcut-settings
fileName: notification-shortcut-settings
lang: en
section: "Guides and API references > Guides > Application Services > Notification Kit"
updated: "2026-12-02 11:48:26"
---
# Developing a Shortcut to In-App Notification Settings

#### When to Use

The notification settings page of an app is a third-level page, making it difficult for users to find and resulting in a higher rate of users disabling notifications for the app.

To improve this situation, shortcuts to the in-app notification settings page are provided in the swipe-left menu of notifications and on the system notification settings page for the app. These shortcuts take users directly to the notification category management page in the app, improving the notification management experience and reducing the rate of users disabling app notifications.

**Settings** > **Notifications & status bar** > XX app page

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/TaNlNVGhT8-0RgxJ3Ym7Gg/en-us_image_0000002828550439.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=B96DC9D91775DFE0A23D2520DA8E3876E4A19B596C279473F9D30C2D723724BF)

Notification center page

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/8TqTZxqgRJqtha7YdJdObw/en-us_image_0000002828670371.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=662ABCED23114792F7B1372FD0F7F6607A9CD6C249D4C5D1D1B33BF1EEDA176F)

#### Development Preparations

For details, see [Application Link Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-uri-config). Set [linkFeature](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-uri-config#description-of-linkfeature) to Use **AppNotificationMgmt**.

#### Function Verification

- 1
  1. On your phone, go to Settings > Notifications & status bar, select the current app, and go to the app details page.
  2. Tap Go to XX app to go to the corresponding notification settings page in the app.
- 2
  1. On the notification center page of your phone, swipe left on a notification published by the app.
  2. Tap Go to XX app to go to the corresponding notification settings page in the app.
