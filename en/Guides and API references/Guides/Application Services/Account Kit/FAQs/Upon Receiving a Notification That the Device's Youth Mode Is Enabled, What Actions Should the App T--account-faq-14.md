---
title: "Upon Receiving a Notification That the Device's Youth Mode Is Enabled, What Actions Should the App Take?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-14
fileName: account-faq-14
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:49:21"
---
# Upon Receiving a Notification That the Device's Youth Mode Is Enabled, What Actions Should the App Take?

If the app is running in the background, it can refresh its content when brought to the foreground. You should consider whether background tasks, such as audio or video playback, should be interrupted to prevent minors from bypassing restrictions to access inappropriate content.

When the app is actively in use (e.g., during content browsing or media playback), it should be designed to automatically return to its main screen and refresh the displayed content to align with the user's age-appropriate settings upon detecting that the device's youth mode is enabled. A timely refresh is crucial to prevent several potential issues: (1) Minors might inadvertently access content that is not suitable for their age group, bypassing the implemented content filters. (2) Adults could remain inadvertently locked in youth mode, unable to switch back to their regular user experience. The following is an example of the design for the refreshed youth-mode main screen of an app.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/BjTKwgqcQDue-XHmHhUKjw/en-us_image_0000002800270206.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=98BBBC170E4CAE7814455689741B2EF55A66DB8BE9CC8056E74B0A00F7A64989)
