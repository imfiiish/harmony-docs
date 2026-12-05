---
title: "How Do I Avoid Full-Screen Incoming Call Notification for My Game Launched by Loading a Memory Snapshot?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-1
fileName: graphics-accelerate-launch-faq-1
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:11"
---
# How Do I Avoid Full-Screen Incoming Call Notification for My Game Launched by Loading a Memory Snapshot?

For games not launched from a memory snapshot, incoming calls during gameplay appear as a floating notification at the top of the screen.

However, for games launched from a memory snapshot, an incoming call during gameplay switches the game to the background and the call notification is displayed in full screen, which negatively impacts the user's gaming experience.

You should call [setWindowSystemBarEnable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowsystembarenable9) in the **onWindowStageCreate** lifetime to hide the status bar and navigation bar, ensuring that the fast-boot game remains on top of the incoming call notification.
