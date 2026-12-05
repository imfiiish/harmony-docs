---
title: "What Can I Do If the Splash Screen and the Resumed Game Audio Are Out of Sync During Second-Level Game Launch?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-9
fileName: graphics-accelerate-launch-faq-9
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:22"
---
# What Can I Do If the Splash Screen and the Resumed Game Audio Are Out of Sync During Second-Level Game Launch?

Once a game enters the foreground during second-level game launch, the system immediately resumes the game engine and the in-game audio. If the ArkTS layer is still playing the splash screen animation at that moment, an audio and video desynchronization issue occurs: the splash screen remains visible while the audio starts playing prematurely.

To solve the preceding problem, you can use either of the following solutions:

- **Solution 1**: Control the engine resumption based on the splash screen finish flag.
  At the beginning of game launch, set **splashScreenFinishFlag** to **false**, indicating that the splash screen has not finished and the engine should not be resumed.
  ```
  // TuanjiePlayerAbility.ets
  onCreate(): void {
      globalThis.splashScreenFinishFlag = false;
  }
  private onResume(): void {
      if (globalThis.splashScreenFinishFlag) {
          unity.nativeOnResume();
      }
  }
  ```
  After the splash screen animation finishes:
  1. Set splashScreenFinishFlag to true.
  2. Proactively call the resume() method of the engine.
  ```
  // Splash.ets
  private splashScreenFinish() {
      globalThis.splashScreenFinishFlag = true;
      unity.nativeOnResume();
  }
  ```
- **Solution 2**: Support audio muting and unmuting for the engine.
  When entering the resumption process during second-level game launch, you can proactively call the engine's mute API at the ArkTS layer to block all in-game audio output during the splash screen phase.
  After the splash screen animation finishes, call the unmute API to restore the engine's audio.
