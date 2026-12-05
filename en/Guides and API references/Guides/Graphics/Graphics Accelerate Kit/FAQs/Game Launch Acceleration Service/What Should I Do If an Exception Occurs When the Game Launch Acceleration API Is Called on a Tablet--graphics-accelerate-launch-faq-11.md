---
title: "What Should I Do If an Exception Occurs When the Game Launch Acceleration API Is Called on a Tablet Running Tuanjie Engine 1.8.1 to 1.9.0?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-11
fileName: graphics-accelerate-launch-faq-11
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:22"
---
# What Should I Do If an Exception Occurs When the Game Launch Acceleration API Is Called on a Tablet Running Tuanjie Engine 1.8.1 to 1.9.0?

**Symptom**

On a tablet, when an app developed using Tuanjie Engine 1.8.1 to 1.9.0 calls **this.tuanjiePlayer.onWindowStageWillDestroy** in the [onWindowStageWillDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onwindowstagewilldestroy12) lifecycle, the app crashes due to an uncaught exception in the API.

**Cause Analysis**

Tuanjie Engine of versions 1.8.1 to 1.9.0 has integrated the game launch acceleration capability. On tablets, there are uncaught exceptions within the **this.tuanjiePlayer.onWindowStageWillDestroy** API, which is a defect on specific devices.

**Solution**

You can add try-catch for exception protection during API calls.

```
onWindowStageWillDestroy(): void {
  try {
    this.tuanjiePlayer.onWindowStageWillDestroy();
  } catch (error) {
    console.error(`tuanjiePlayer onWindowStageWillDestroy error: ${error}`);
  }
}
```

This issue is caused by a defect of the engine on tablets. You are advised to upgrade the engine to version 1.9.1 or later to resolve the issue. If the upgrade cannot be performed temporarily, add the preceding exception protection.
