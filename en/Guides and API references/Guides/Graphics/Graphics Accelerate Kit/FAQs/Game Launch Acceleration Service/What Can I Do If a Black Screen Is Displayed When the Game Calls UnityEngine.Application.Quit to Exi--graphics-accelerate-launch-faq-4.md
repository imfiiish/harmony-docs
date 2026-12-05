---
title: "What Can I Do If a Black Screen Is Displayed When the Game Calls UnityEngine.Application.Quit to Exit Through a Side Swipe?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-4
fileName: graphics-accelerate-launch-faq-4
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:18"
---
# What Can I Do If a Black Screen Is Displayed When the Game Calls UnityEngine.Application.Quit to Exit Through a Side Swipe?

Choose different exit strategies in the side-swipe exit scenario based on whether you want to retain the **second-level game launch** capability for subsequent use.

1. **If you want to retain the capability for subsequent use:**
  Call [terminateSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#terminateself) to exit the game. This ensures that the process state is correctly retained by the system, preventing black screen issues.
2. **If you do not want to retain the capability for subsequent use:**
  Call [killAllProcesses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextkillallprocesses) to forcibly exit the game. This thoroughly clears all process data to prevent residual states from causing exceptions.
