---
title: "What Can I Do to Avoid Game Freezing upon Next Fast Launch if the Game Freezes Previously?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-6
fileName: graphics-accelerate-launch-faq-6
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:21"
---
# What Can I Do to Avoid Game Freezing upon Next Fast Launch if the Game Freezes Previously?

If the scene switching fails or times out (timeout interval: 5 seconds) when a user swipes up to exit a game, you can disable the function of caching for fast game launch.

The following uses a Tuanjie project as an example.

```
import { launchAcceleration } from '@kit.GraphicsAccelerateKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { preferences } from '@kit.ArkData';
import Tuanjie from 'libtuanjie.so';
import sleepNapi from 'libentry.so'; // std::this_thread::sleep_for wrapped via NAPI.

let dataPreferences: preferences.Preferences | null = null;

onWindowStageWillDestroy(): void {
  let enable = launchAcceleration.isLaunchMirrorEnabled();
  if (enable) {
    this.onResume(); // Method for resuming the engine in the Tuanjie project.
    Tuanjie.TuanjieSendMessage("GlobalObjectForArkTSCall", "OnMessageCall", "SwitchToLoginPage");
    let waitTime = 0; // Wait duration, in milliseconds.
    while(true) {
      let sceneChangeResult: preferences.ValueType | undefined = undefined;
      try {
        sceneChangeResult = dataPreferences?.getSync('sceneChangeResult', undefined);
      } catch (error) {
        console.error(`getSync failed: ${(error as BusinessError).message}`);
      }
      if (sceneChangeResult != undefined) {
        if (sceneChangeResult) {
          break; // If the scene switching is successful, break the while loop.
        }
        this.setSupportedProcessCache(false); // If the scene switching fails, disable caching for fast game launch.
        break;
      }
      if (waitTime >= 5000) {
        this.setSupportedProcessCache(false); // If the scene switching times out, disable caching for fast game launch.
        break;
      }
      sleepNapi.sleep(500);
      waitTime += 500;
    }
    sleepNapi.sleep(500);
    this.onPause(); // Method for pausing the engine in the Tuanjie project.
  }
}

setSupportedProcessCache(isSupported : boolean): void {
  try {
    this.context.getApplicationContext().setSupportedProcessCache(isSupported);
  } catch (error) {
    let code = (error as BusinessError).code;
    let message = (error as BusinessError).message;
    console.error(`setSupportedProcessCache fail, code: ${code}, msg: ${message}`);
  }
}
```
