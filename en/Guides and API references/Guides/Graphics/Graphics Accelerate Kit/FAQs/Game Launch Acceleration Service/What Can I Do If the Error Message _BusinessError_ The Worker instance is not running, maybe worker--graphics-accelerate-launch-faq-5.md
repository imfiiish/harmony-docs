---
title: "What Can I Do If the Error Message 'BusinessError: The Worker instance is not running, maybe worker is terminated when PostMessage' Is Frequently Recorded in Logs?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-faq-5
fileName: graphics-accelerate-launch-faq-5
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Launch Acceleration Service"
updated: "2026-12-02 11:47:20"
---
# What Can I Do If the Error Message "BusinessError: The Worker instance is not running, maybe worker is terminated when PostMessage" Is Frequently Recorded in Logs?

This error is usually caused by the crash or termination of the worker thread.

You can further search for **worker.onerror** logs in the log file to confirm the specific exception information when the worker thread crashes.

```
TuanjieMainWorker Error TypeError: undefined is not callable entry|entry|1.0.0|src/main/ets/workers/TuanjieMainWorkerHandler.ts
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/-mmpxyN9ROG-dKhfJm4WrQ/en-us_image_0000002800110244.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=11D6DFAE6011CC6AD6B150C89DE4174EF510E69A8B9EBBDF9AED5D23C5717DC5)

Check whether all of the following conditions exist based on the **worker.onerror** log information:

- A third-party SDK is destroyed in the **onDestroy** lifecycle method.
- After the third-party SDK is destroyed, messages are still sent to the worker thread.
- The worker thread still calls the destroyed third-party SDK during message processing, and the exception is not handled.

In the scenario where the game is launched within seconds, if the user restarts the game and then swipes up to close the game app, the game process does not proactively destroy the worker thread and Tuanjie engine. When the preceding conditions are met at the same time, the worker thread may crash and the following error information is frequently recorded in logs:

```
BusinessError: The Worker instance is not running, maybe worker is terminated when PostMessage
```
