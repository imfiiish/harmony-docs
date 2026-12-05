---
title: "What Can I Do If Vibration Occurs During Scene Switching After a User Swipes Up to Exit the Game?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-2
fileName: graphics-accelerate-launch-faq-2
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:15"
---
# What Can I Do If Vibration Occurs During Scene Switching After a User Swipes Up to Exit the Game?

Perform the following steps:

1. Define the global variable **isCacheStatus** using **globalThis**. In the **onCreate** function, set **isCacheStatus** to **false**. If the [isLaunchMirrorEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-launchacceleration#islaunchmirrorenabled) API returns **true**, update the value to **true**.
2. Add the **isCacheStatus** check before the [startVibration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vibrator#vibratorstartvibration9) function. If the current state is cache, the vibration operation is not performed.

The following uses a Tuanjie project as an example.

```
// TuanjiePlayerAbilityBase.ets
import { launchAcceleration } from '@kit.GraphicsAccelerateKit';
onCreate(): void {
  globalThis.isCacheStatus = false;
  // ......
}
onWindowStageWillDestroy(): void {
  if (launchAcceleration.isLaunchMirrorEnabled()) {
    globalThis.isCacheStatus = true;
    // ......
  }
}

// TuanjieVibrate.ets
static vibrate(vibrateMs: number) {
  if (globalThis.isCacheStatus) {
    console.info('globalThis.isCacheStatus true, vibration returned.');
    return;
  }
  // ......
}
```
