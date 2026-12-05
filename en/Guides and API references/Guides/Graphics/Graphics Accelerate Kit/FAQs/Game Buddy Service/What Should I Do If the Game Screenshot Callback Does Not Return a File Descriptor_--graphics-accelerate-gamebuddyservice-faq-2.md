---
title: "What Should I Do If the Game Screenshot Callback Does Not Return a File Descriptor?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-gamebuddyservice-faq-2
fileName: graphics-accelerate-gamebuddyservice-faq-2
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Buddy Service"
updated: "2026-12-02 11:47:11"
---
# What Should I Do If the Game Screenshot Callback Does Not Return a File Descriptor?

Possible causes and solutions:

1. **Game running in the background**: The game screenshot function does not trigger the [onGameSnapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongamesnapshot) callback when the game is running in the background. Ensure that the game is running in the foreground before obtaining a screenshot.
2. **Service not ready**: The game buddy service may not have been initialized. Wait for 1 second and try again.
