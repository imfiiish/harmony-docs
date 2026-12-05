---
title: "Using perfHint for System Performance Optimization (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fast-scheduling-optimization-arkts
fileName: fast-scheduling-optimization-arkts
lang: en
section: "Guides and API references > Guides > System > Basic Functions > FAST Kit > perfHint System Performance Optimization"
updated: "2026-12-02 11:52:59"
---
# Using perfHint for System Performance Optimization (ArkTS)

Starting from API version 26.0.0, the Performance Hint (perfHint) feature is supported for system performance optimization.

perfHint enables apps to provide performance scenario information to the system.

#### Use Cases

Apps can provide performance scenario information to the system. Based on this information, the system optimizes app performance whenever possible within the effective scope of the APIs to improve user experience.

- The following performance scenarios are supported: app startup, page transitions, page loading, network file processing, local file processing, page rendering, animations, audio and video playback, and media encoding and decoding.
- Scenario state control: scenario start and end.
- Duration hints: short duration, medium duration, and long duration. Different interval requirements are defined for each duration type to enable differentiated optimization strategies. The duration types are defined as follows:
  - Short duration (SHORT): maximum duration of 1 second per occurrence, with an interval of more than 3 seconds.
  - Medium duration (MEDIUM): maximum duration of 10 seconds per occurrence, with an interval of more than 30 seconds.
  - Long duration (LONG): maximum duration of 60 seconds per occurrence, with an interval of more than 180 seconds.
- Multiple threads can be reported simultaneously. An array of thread IDs can be provided.

#### Constraints

- perfHint provides only performance optimization hints from the app to the system. After receiving these hints, the system makes decisions based on factors such as overall CPU load and system temperature. Performance improvements are not guaranteed.
- Performance hints take effect only when the app is running in the foreground and will become invalid once the app switches to the background.
- Calling this API will increase the power consumption and device temperature to some extent.
- When using thread IDs to increase the QoS priority, avoid using this feature together with the QoS APIs. The underlying implementation of thread ID-based QoS priority increases relies on QoS APIs. For the same thread, the QoS priority increase takes effect when either approach is initiated and is canceled when either approach ends. Therefore, mixing the two approaches may cause the QoS priority increase to take effect or be canceled unexpectedly.

#### API Description

The perfHint system performance optimization scenario provides the ArkTS APIs listed in the table below. For details about the APIs, see the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-scheduling-optimization).

| API | Description |
| --- | --- |
| [perfHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-scheduling-optimization#perfhint)(config: [PerfHintConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-scheduling-optimization#perfhintconfig)): Promise<void> | System performance optimization API. This API returns the result asynchronously through a promise. |

#### Development Procedure

1. Import the **schedulingOptimization** module and related common modules.
  ```
  import { schedulingOptimization } from '@kit.FASTKit';
  ```
2. Construct the input parameter. It is a **PerfHintConfig** object, which contains the scenario type, scenario state, duration type, and an array of thread IDs.
  ```
  let config: schedulingOptimization.PerfHintConfig = {
      sceneType: schedulingOptimization.SceneType.APP_LAUNCH,
      sceneState: schedulingOptimization.SceneState.BEGIN,
      durationType: schedulingOptimization.DurationType.SHORT,
      tids: [] // Enter the thread ID as required.
  };
  ```
3. Call the [perfHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-scheduling-optimization#perfhint) method to pass the parameter constructed in step 2 to the **perfHint** method in the module.
  ```
  try {
      await schedulingOptimization.perfHint(config);
      console.info('perfHint success');
  } catch (err) {
      console.error(`perfHint error.code is ${error.code}, message is ${error.message}`);
      // Handle the error based on the error code.
  }
  ```
