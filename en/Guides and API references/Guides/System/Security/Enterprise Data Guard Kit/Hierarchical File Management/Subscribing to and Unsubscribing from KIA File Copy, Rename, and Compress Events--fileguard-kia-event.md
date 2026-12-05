---
title: "Subscribing to and Unsubscribing from KIA File Copy, Rename, and Compress Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-kia-event
fileName: fileguard-kia-event
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:21"
---
# Subscribing to and Unsubscribing from KIA File Copy, Rename, and Compress Events

#### Use Cases

Enterprise Data Guard Kit allows apps to subscribe to and unsubscribe from KIA file copy, rename, and compress events. When a KIA file is copied, renamed, or compressed, a callback function returns the KIA event information.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#onkiacopy)(type: 'kiaCopy', callback: Callback<string>): void | Subscribes to KIA file copy events. This needs to be completed during service initialization. The callback is triggered when a user copies a KIA file. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#offkiacopy)(type: 'kiaCopy', callback?: Callback<string>): void | Unsubscribes from KIA file copy events. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#onkiarename)(type: 'kiaRename', callback: Callback<string>): void | Subscribes to KIA file rename events. This needs to be completed during service initialization. The callback is triggered when a user renames a KIA file. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#offkiarename)(type: 'kiaRename', callback?: Callback<string>): void | Unsubscribes from KIA file rename events. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#onkiacompress)(type: 'kiaCompress', callback: Callback<string>): void | Subscribes to KIA file compress events. This needs to be completed during service initialization. The callback is triggered when a user compresses a KIA file. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#offkiacompress)(type: 'kiaCompress', callback?: Callback<string>): void | Unsubscribes from KIA file compress events. |

#### Development Procedure

1. Import required modules.
  ```
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the **on** API to subscribe to KIA file copy, rename, and compress events.
  ```
  const TAG: string = 'FileGuard_KIAVariantEvent';
  const DOMAIN: number = 0x0000;
  
  /**
   * KIA file copy callback event
   */
  function onKiaCopyCallback(eventData: string) {
    hilog.info(DOMAIN, TAG, `Succeeded in receiving kia copy eventData: ${eventData}.`);
  }
  
  /**
   * KIA file rename callback event
   */
  function onKiaRenameCallback(eventData: string) {
    hilog.info(DOMAIN, TAG, `Succeeded in receiving kia rename eventData: ${eventData}.`);
  }
  
  /**
   * KIA file compress callback event
   */
  function onKiaCompressCallback(eventData: string) {
    hilog.info(DOMAIN, TAG, `Succeeded in receiving kia compress eventData: ${eventData}.`);
  }
  
  /**
   * Subscribe to KIA file copy, rename, and compress events.
   */
  function listenKIAEvent() {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    try {
      guard.on('kiaCopy', onKiaCopyCallback);
      guard.on('kiaRename', onKiaRenameCallback);
      guard.on('kiaCompress', onKiaCompressCallback);
      hilog.info(DOMAIN, TAG, `Succeeded in monitoring the KIA event.`);
    } catch (e) {
      hilog.error(DOMAIN, TAG, `Failed to monitor the KIA event. Code: ${e.code}, message: ${e.message}.`);
    }
  }
  ```
3. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the **off** API to unsubscribe from KIA file copy, rename, and compress events.
  ```
  const TAG: string = 'FileGuard_KIAVariantEvent';
  const DOMAIN: number = 0x0000;
  
  // ...
  /**
   * Unsubscribe from KIA file copy, rename, and compress events.
   */
  function unListenKIAEvent() {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    try {
      guard.off('kiaCopy');
      guard.off('kiaRename');
      guard.off('kiaCompress');
      hilog.info(DOMAIN, TAG, `Succeeded in cancelling monitoring the KIA event.`);
    } catch (e) {
      hilog.error(DOMAIN, TAG, `Failed to cancel monitoring the KIA event. Code: ${e.code}, message: ${e.message}.`);
    }
  }
  ```
